#!/usr/bin/env python3
"""Recover lost legacy courses from the Wayback Machine.

fetch:   download the latest HTTP 200 capture of every legacy www URL that
         belongs to a course which no longer exists, into a raw archive dir.
extract: turn the downloaded HTML into markdown under content/legacy/.

usage:
  python3 scripts/recover_wayback.py fetch   internal/archive/epicodus/_wayback
  python3 scripts/recover_wayback.py extract internal/archive/epicodus/_wayback
"""
import concurrent.futures
import html
import html.parser
import json
import os
import re
import subprocess
import sys
import time
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CDX = os.path.join(ROOT, "data", "wayback-cdx-www.txt")
LOST = re.compile(
    r"^(ruby|rails|java|javascript|php|android|user-interfaces|drupal|advanced-drupal|css|design|ember-js|lessons|sections|chapters)"
    r"(-and-rails|-and-rails-part-time|-june-2017|-[a-z0-9-]*)?$"
)
UUID = re.compile(r"-[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$")
VOID = {"br", "img", "hr", "input", "meta", "link", "source", "wbr", "area", "base", "col", "embed", "param", "track"}


def targets():
    best = {}
    for line in open(CDX):
        parts = line.split()
        if len(parts) < 4 or parts[2] != "200" or not parts[3].startswith("text/html"):
            continue
        ts, url = parts[0], parts[1]
        path = urllib.parse.unquote(urllib.parse.urlsplit(url).path).rstrip("/")
        segs = path.split("/")
        if len(segs) < 2 or not LOST.match(segs[1]) or segs[1].startswith("javascript-part-time"):
            continue
        key = UUID.sub("", path)
        if key not in best or ts > best[key][0]:
            best[key] = (ts, url)
    return best


def raw_file(archive, path):
    return os.path.join(archive, path.strip("/") + ".html")


def fetch_one(archive, path, ts, url):
    out = raw_file(archive, path)
    if os.path.exists(out) and os.path.getsize(out) > 500:
        return "cached"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    src = f"https://web.archive.org/web/{ts}id_/{url}"
    for attempt in range(4):
        try:
            req = urllib.request.Request(src, headers={"User-Agent": "site-archive-recovery/1.0"})
            data = urllib.request.urlopen(req, timeout=60).read()
            with open(out, "wb") as f:
                f.write(data)
            time.sleep(2)
            return "ok"
        except Exception as e:
            err = str(e)
            time.sleep(30 * (attempt + 1))
    return "fail " + err


class Grab(html.parser.HTMLParser):
    """Collect the inner HTML of the first element matching a predicate."""

    def __init__(self, match):
        super().__init__(convert_charrefs=False)
        self.match, self.depth, self.out, self.done = match, 0, [], False

    def handle_starttag(self, tag, attrs):
        if self.done:
            return
        if self.depth:
            self.out.append(self.get_starttag_text())
            if tag not in VOID:
                self.depth += 1
        elif self.match(tag, dict(attrs)):
            self.depth = 1

    def handle_startendtag(self, tag, attrs):
        if self.depth and not self.done:
            self.out.append(self.get_starttag_text())

    def handle_endtag(self, tag):
        if self.done or not self.depth or tag in VOID:
            return
        self.depth -= 1
        if self.depth == 0:
            self.done = True
        else:
            self.out.append(f"</{tag}>")

    def handle_data(self, data):
        if self.depth and not self.done:
            self.out.append(data)

    def handle_entityref(self, name):
        if self.depth and not self.done:
            self.out.append(f"&{name};")

    def handle_charref(self, name):
        if self.depth and not self.done:
            self.out.append(f"&#{name};")


def grab(page, match):
    g = Grab(match)
    g.feed(page)
    return "".join(g.out).strip()


def has_class(attrs, name):
    return name in (attrs.get("class") or "").split()


def extract_one(archive, path, ts):
    page = open(raw_file(archive, path), encoding="utf-8", errors="replace").read()
    title = html.unescape(re.sub(r"\s+", " ", (re.search(r"<title>(.*?)</title>", page, re.S) or [None, ""])[1])).strip()
    title = re.sub(r"\s*\|\s*Epicodus.*$|\s*-\s*Epicodus.*$", "", title)
    crumbs = re.findall(r">([^<>]+)</a>", grab(page, lambda t, a: t == "ul" and has_class(a, "breadcrumb")))
    body = grab(page, lambda t, a: a.get("id") == "text")
    kind = "lesson"
    if not body:
        body = grab(page, lambda t, a: t == "div" and has_class(a, "col-xs-12"))
        kind = "index"
    if not body:
        body = grab(page, lambda t, a: t == "div" and has_class(a, "container") and "navbar" not in (a.get("class") or ""))
        kind = "other"
    cheat = grab(page, lambda t, a: a.get("id") == "cheat-sheet")
    if cheat:
        body += "\n<h2>Cheat sheet</h2>\n" + cheat
    md = subprocess.run(
        ["pandoc", "-f", "html", "-t", "gfm-raw_html", "--wrap=none"], input=body, capture_output=True, text=True
    ).stdout.strip()
    md = re.sub(r"\(/web/\d+(?:id_)?/https?://www\.learnhowtoprogram\.com", "(", md)
    md = re.sub(r"https?://web\.archive\.org/web/\d+(?:[a-z]{2}_)?/", "", md)
    words = len(md.split())
    out = os.path.join(ROOT, "content", "legacy", path.strip("/") + ".md")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    front = {"title": title, "legacy_path": path, "wayback": ts, "kind": kind, "breadcrumbs": [html.unescape(c).strip() for c in crumbs]}
    with open(out, "w") as f:
        f.write("---\n")
        for k, v in front.items():
            f.write(f"{k}: {json.dumps(v, ensure_ascii=False)}\n")
        f.write("---\n\n" + md + "\n")
    return path, ts, kind, words, title


def main():
    mode, archive = sys.argv[1], os.path.expanduser(sys.argv[2])
    best = targets()
    if mode == "fetch":
        counts = {}
        with concurrent.futures.ThreadPoolExecutor(1) as pool:
            futs = {pool.submit(fetch_one, archive, p, ts, url): p for p, (ts, url) in best.items()}
            for fut in concurrent.futures.as_completed(futs):
                r = fut.result()
                counts[r.split()[0]] = counts.get(r.split()[0], 0) + 1
                if r.startswith("fail"):
                    print(futs[fut], r, flush=True)
        print(len(best), "targets", counts)
    else:
        rows = []
        for p, (ts, _) in sorted(best.items()):
            if os.path.exists(raw_file(archive, p)):
                rows.append(extract_one(archive, p, ts))
        with open(os.path.join(ROOT, "data", "legacy-recovered.tsv"), "w") as f:
            f.write("legacy_path\twayback_timestamp\tkind\twords\ttitle\n")
            for r in rows:
                f.write("\t".join(map(str, r)) + "\n")
        print(len(rows), "extracted of", len(best), "targets")


main()
