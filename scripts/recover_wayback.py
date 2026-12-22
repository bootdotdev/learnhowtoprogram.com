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


def parse(archive, path, ts):
    page = open(raw_file(archive, path), encoding="utf-8", errors="replace").read()
    title = html.unescape(re.sub(r"\s+", " ", (re.search(r"<title>(.*?)</title>", page, re.S) or [None, ""])[1])).strip()
    title = re.sub(r"\s*\|\s*Epicodus.*$|\s*-\s*Epicodus.*$", "", title)
    crumbs = re.findall(r'href="([^"]*)"[^>]*>([^<>]+)</a>', grab(page, lambda t, a: t == "ul" and has_class(a, "breadcrumb")))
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
    md = re.sub(r"https?://web\.archive\.org/web/\d+(?:[a-z]{2}_)?/", "", md)
    md = re.sub(r"\(/web/\d+(?:[a-z]{2}_)?/", "(", md)
    md = re.sub(r"\A#\s+[^\n]*\n+", "", md)
    md = SECRET.sub("YOUR_ACCOUNT_SID", md)
    md = TOKEN.sub("YOUR_AUTH_TOKEN", md)
    if not title:
        title = path.rsplit("/", 1)[-1].replace("-", " ").capitalize()
    return {
        "path": path,
        "wayback": ts,
        "kind": kind,
        "title": title,
        "breadcrumbs": [[site_path(h), html.unescape(c).strip()] for h, c in crumbs],
        "md": md,
        "words": len(md.split()),
    }


def site_path(href):
    href = re.sub(r"^https?://(www\.)?learnhowtoprogram\.com", "", href.split("#")[0].split("?")[0])
    return href.rstrip("/") if href.startswith("/") else None


def canonical(path):
    return "/".join(UUID.sub("", seg) for seg in path.split("/"))


# Old lessons printed real API credentials in their examples.
SECRET = re.compile(r"AC[0-9a-f]{32}")
TOKEN = re.compile(r"\b[0-9a-f]{32}\b")
GENERIC = {"pre-work", "career-services", "diversity-equity-and-inclusion", "journaling-curriculum"}


def same_lesson(path, mapped):
    """A recovered page is only redirected when the live lesson teaches the same thing."""
    if path not in mapped or path.count("/") < 2:
        return False
    target, rule = mapped[path]
    if rule.endswith("fallback-index"):
        return False
    if rule.endswith("slug-match"):
        return path.split("/")[1] == "javascript" or target.split("/")[1] in GENERIC
    return True


LINK = re.compile(r"(!?)\[((?:[^\]\\]|\\.)*)\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
DEAD_IMAGE = re.compile(r"dropbox(usercontent)?\.com|images\.learnhowtoprogram\.com|lorempixel\.com|epicodus\.com")


def extract(archive, best):
    import csv

    live, mapped = set(), {}
    with open(os.path.join(ROOT, "data", "live-urls.tsv")) as f:
        for r in csv.DictReader(f, delimiter="\t"):
            if r["host"] == "full-time":
                live.add(r["path"])
    with open(os.path.join(ROOT, "data", "url-map.tsv")) as f:
        for r in csv.DictReader(f, delimiter="\t"):
            if r["source_host"] == "www-legacy" and r["target_path"]:
                mapped[r["source_path"]] = (r["target_path"], r["rule"])

    pages = [parse(archive, p, ts) for p, (ts, _) in sorted(best.items()) if os.path.exists(raw_file(archive, p))]
    groups = {}
    for pg in pages:
        groups.setdefault(canonical(pg["path"]), []).append(pg)

    decisions, built = [], {}
    for canon, variants in sorted(groups.items()):
        pick = max(variants, key=lambda v: (v["words"], v["wayback"]))
        lesson_match = next((mapped[v["path"]][0] for v in variants if same_lesson(v["path"], mapped)), None)
        if lesson_match:
            action, target = "redirect", lesson_match
        elif pick["words"] >= 50:
            action, target = "build", canon
            built[canon] = pick
        else:
            action, target = "thin", ""
        for v in variants:
            decisions.append([v["path"], canon, action, target, v["words"], pick["title"]])

    for d in decisions:
        if d[2] == "thin":
            parent = d[1]
            while parent.count("/") > 1:
                parent = parent.rsplit("/", 1)[0]
                if parent in built:
                    d[3] = parent
                    break

    known = {d[0]: d[3] for d in decisions if d[3]}
    known.update({d[1]: d[3] for d in decisions if d[3]})

    def relink(m):
        bang, text, target = m.groups()
        if bang:
            return "" if DEAD_IMAGE.search(target) or not target.startswith("http") else m.group(0)
        p = site_path(target)
        if p is None:
            return m.group(0)
        anchor = "#" + target.split("#", 1)[1] if "#" in target else ""
        if p in known:
            return f"[{text}]({known[p]}{anchor})"
        if p in live or p == "":
            return f"[{text}]({p or '/'}{anchor})"
        if p in mapped:
            return f"[{text}]({mapped[p][0]})"
        return text

    out_dir = os.path.join(ROOT, "content", "legacy")
    if os.path.isdir(out_dir):
        import shutil

        shutil.rmtree(out_dir)
    manifest = []
    for canon, pg in sorted(built.items()):
        md = LINK.sub(relink, pg["md"])
        md = re.sub(r"\n{3,}", "\n\n", md).strip()
        rel = canon.strip("/") + ".md"
        out = os.path.join(out_dir, rel)
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w") as f:
            f.write(md + "\n")
        crumbs = [[known.get(h, h), c] for h, c in pg["breadcrumbs"] if h and (known.get(h) or h in live)]
        manifest.append({
            "path": canon.strip("/"),
            "title": pg["title"],
            "file": "legacy/" + rel,
            "captured": pg["wayback"][:4],
            "index": pg["kind"] == "index",
            "breadcrumbs": [{"href": h, "text": c} for h, c in crumbs if h != canon],
        })
    with open(os.path.join(out_dir, "manifest.json"), "w") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=1)
        f.write("\n")
    with open(os.path.join(ROOT, "data", "legacy-recovered.tsv"), "w") as f:
        f.write("legacy_path\tcanonical_path\taction\ttarget\twords\ttitle\n")
        for d in decisions:
            f.write("\t".join(map(str, d)) + "\n")
    counts = {}
    for d in decisions:
        counts[d[2]] = counts.get(d[2], 0) + 1
    print(len(pages), "captures,", len(groups), "distinct pages,", len(built), "built;", counts)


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
        extract(archive, best)

main()
