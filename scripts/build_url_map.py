#!/usr/bin/env python3
"""Build data/live-urls.tsv and data/url-map.tsv.

Reads the sitemap snapshots in data/sitemaps/ and the built HTML of each
deployed GitHub Pages repo (a local clone of github.com/epicodus/lhtp-*) and
proposes, for every URL that exists today and every legacy www URL seen by the
Wayback Machine, the path it should resolve to on the consolidated site.

usage: python3 scripts/build_url_map.py internal/archive/epicodus
"""
import collections
import csv
import hashlib
import html
import os
import re
import sys

ARCHIVE = os.path.expanduser(sys.argv[1])
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CANON = "full-time"
HOSTS = {
    "www": "lhtp-root",
    "full-time": "lhtp-full-time",
    "part-time": "lhtp-part-time",
    "part-time-evening": "lhtp-part-time-evening",
    "full-time-pre-october": "lhtp-full-time-pre-october",
    "workshops": "lhtp-workshops",
    "pre-work": "lhtp-pre-work",
    "career-services": "lhtp-career-services",
    "dei": "lhtp-dei",
}
LEGACY_COURSE = {
    "intro-to-programming": "introduction-to-programming",
    "intro-to-programming-evening": "introduction-to-programming",
    "introduction-to-programming-part-time": "introduction-to-programming",
    "introduction-to-programming-part-time-c-and-react-track": "introduction-to-programming",
    "introduction-to-programming-part-time-react-track": "introduction-to-programming",
    "fidgetech-1-intro-to-programming": "introduction-to-programming",
    "intermediate-javascript-part-time": "intermediate-javascript",
    "intermediate-javascript-part-time-c-and-react-track": "intermediate-javascript",
    "javascript-part-time-react-track": "intermediate-javascript",
    "fidgetech-2-intermediate-javascript": "intermediate-javascript",
    "javascript": "intermediate-javascript",
    "c-and-net-part-time": "c-and-net",
    "fidgetech-3-c-and-net": "c-and-net",
    "c": "c-and-net",
    "net": "c-and-net",
    "react-part-time": "react",
    "react-part-time-react-track": "react",
    "fidgetech-4-react": "react",
    "internship-and-job-search": "career-services",
    "computer-science": "capstone",
}


def sitemap_paths(host):
    text = open(os.path.join(ROOT, "data", "sitemaps", host + ".xml")).read()
    locs = re.findall(r"<loc>([^<]+)</loc>", text)
    return sorted({html.unescape(re.sub(r"^https?://[^/]+", "", u)) or "/" for u in locs})


def body(host, path):
    base = os.path.join(ARCHIVE, HOSTS[host])
    candidates = [base + path + ".html", base + path + "/index.html"]
    if path == "/":
        candidates = [base + "/index.html"]
    for f in candidates:
        if os.path.exists(f):
            t = open(f, encoding="utf-8", errors="replace").read()
            m = re.search(r"<article.*?</article>", t, re.S)
            t = m.group(0) if m else t
            t = re.sub(r"<(script|style|nav)[^>]*>.*?</\1>", " ", t, flags=re.S)
            t = html.unescape(re.sub(r"<[^>]+>", " ", t))
            return re.sub(r"\s+", " ", t).strip()
    return None


def normalize(path):
    parts = path.split("/")
    if len(parts) > 2:
        parts[2] = re.sub(r"-part-\d+$", "", parts[2])
    if len(parts) > 3:
        parts[3] = re.sub(r"-{2,3}part-\d+(-day-\d+)?$", "", parts[3])
        parts[3] = re.sub(r"-day-\d+$", "", parts[3])
        parts[3] = re.sub(r"-[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$", "", parts[3])
    return "/".join(parts)


live = {}
for host in HOSTS:
    for p in sitemap_paths(host):
        b = body(host, p)
        live[(host, p)] = (len(b.split()) if b else -1, hashlib.md5(b.encode()).hexdigest()[:10] if b else "")

canon = {p for (h, p) in live if h == CANON}
canon_hash = {}
for (h, p), (_, hsh) in live.items():
    if h == CANON and hsh:
        canon_hash.setdefault(hsh, p)
by_slug = collections.defaultdict(list)
for p in canon:
    by_slug[p.rsplit("/", 1)[-1]].append(p)
canon_norm = {}
for p in sorted(canon):
    canon_norm.setdefault(normalize(p), p)


def fallback(path):
    parts = path.split("/")
    for depth in (3, 2):
        cand = "/".join(parts[:depth])
        if len(parts) > depth and cand in canon:
            return cand
    return "/tracks"


def resolve(path, words, hsh):
    if path in canon:
        return path, "same-path"
    if hsh and hsh in canon_hash:
        return canon_hash[hsh], "identical-content"
    n = normalize(path)
    if n in canon:
        return n, "normalized"
    if n in canon_norm:
        return canon_norm[n], "normalized"
    slug = n.rsplit("/", 1)[-1]
    course = path.split("/")[1] if path.count("/") else ""
    hits = [c for c in by_slug.get(slug, []) if c.split("/")[1] == course] or by_slug.get(slug, [])
    if len(hits) == 1 and path.count("/") >= 2:
        return hits[0], "slug-match"
    return None, None


with open(os.path.join(ROOT, "data", "live-urls.tsv"), "w", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["host", "path", "words", "content_hash"])
    for (h, p), (words, hsh) in sorted(live.items()):
        w.writerow([h, p, words, hsh])

rows = []
for (h, p), (words, hsh) in sorted(live.items()):
    if h == CANON:
        rows.append((h, p, p, "canonical", words))
        continue
    if h in ("pre-work", "career-services", "dei"):
        prefix = {"pre-work": "/pre-work", "career-services": "/career-services", "dei": "/diversity-equity-and-inclusion"}[h]
        target, rule = resolve(p, words, hsh)
        rows.append((h, p, target or prefix, rule or "fallback-index", words))
        continue
    target, rule = resolve(p, words, hsh)
    if target is None:
        if words >= 300 or h in ("www", "workshops"):
            target, rule = p, "adopt-unique"
        else:
            target, rule = fallback(p), "fallback-index"
    rows.append((h, p, target, rule, words))

legacy = set()
with open(os.path.join(ROOT, "data", "legacy-www-urls.tsv")) as f:
    for r in csv.DictReader(f, delimiter="\t"):
        if r["legacy"] != "yes":
            continue
        p = r["path"].split("?")[0].rstrip("/")
        if p and (("www", p) not in live):
            legacy.add((p, int(r["captures"] or 0)))
for p, caps in sorted(legacy):
    parts = p.split("/")
    mapped = "/".join(["", LEGACY_COURSE.get(parts[1], parts[1])] + parts[2:])
    target, rule = resolve(mapped, 0, "")
    if target:
        rows.append(("www-legacy", p, target, "legacy-" + rule, caps))
    elif mapped.split("/")[1] in {c.split("/")[1] for c in canon}:
        rows.append(("www-legacy", p, fallback(mapped), "legacy-fallback-index", caps))
    else:
        rows.append(("www-legacy", p, "", "legacy-unmapped", caps))

with open(os.path.join(ROOT, "data", "url-map.tsv"), "w", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["source_host", "source_path", "target_path", "rule", "words_or_wayback_captures"])
    w.writerows(rows)

adopted = sorted({(r[0], r[2]) for r in rows if r[3] == "adopt-unique"})
with open(os.path.join(ROOT, "content", "adopted.json"), "w") as f:
    import json

    json.dump([{"track": h, "path": p} for h, p in adopted], f, indent=1)
    f.write("\n")

summary = collections.Counter((r[0] if r[0] == "www-legacy" else "live", r[3]) for r in rows)
for (kind, rule), n in sorted(summary.items()):
    print(f"{kind}\t{rule}\t{n}")
print("targets (unique pages on consolidated site):", len({r[2] for r in rows if r[2] and r[0] != "www-legacy"}))
