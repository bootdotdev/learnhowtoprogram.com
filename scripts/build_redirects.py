#!/usr/bin/env python3
"""Build data/redirects.csv, the Cloudflare Bulk Redirect list for the site.

Every old subdomain gets one catch-all entry that sends a path to the same
path on www, plus an entry for each path that moved. Legacy www URLs seen by
the Wayback Machine, or linked from public GitHub repositories
(data/linked-legacy-paths.txt), get an entry when the page was not rebuilt at
that URL.

Run after a Hugo build, so targets can be checked against site/public.

usage: python3 scripts/build_redirects.py
"""
import csv
import os
import re
import sys
import urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUBLIC = os.path.join(ROOT, "site", "public")
DOMAIN = "learnhowtoprogram.com"
WWW = f"https://www.{DOMAIN}"
SUBDOMAINS = [
    "full-time",
    "part-time",
    "part-time-evening",
    "full-time-pre-october",
    "workshops",
    "pre-work",
    "career-services",
    "dei",
]
HOST_HOME = {"pre-work": "/pre-work", "career-services": "/career-services", "dei": "/diversity-equity-and-inclusion"}
GENERIC = {"pre-work", "career-services", "diversity-equity-and-inclusion", "journaling-curriculum"}
RETIRED = {
    "android", "css", "design", "drupal", "ember-js", "java", "php", "rails", "ruby",
    "ruby-and-rails", "ruby-and-rails-part-time", "user-interfaces", "lessons", "sections", "chapters",
}  # fmt: skip
UUID = re.compile(r"-[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}")

built = set()
for d, _, files in os.walk(PUBLIC):
    for name in files:
        if name.endswith(".html") and name != "404.html":
            rel = os.path.relpath(os.path.join(d, name), PUBLIC).replace(os.sep, "/")
            built.add("/" + rel[: -len(".html")])
built = {"/" if p == "/index" else p for p in built}
if len(built) < 900:
    sys.exit("site/public looks empty; run hugo first")


def read(name):
    with open(os.path.join(ROOT, "data", name)) as f:
        return list(csv.DictReader(f, delimiter="\t"))


def parent(path):
    """Nearest page above a path that exists on the site."""
    while path.count("/") > 1:
        path = path.rsplit("/", 1)[0]
        for candidate in (path, UUID.sub("", path)):
            if candidate in built:
                return candidate
    return ""


def trustworthy(row):
    """Slug matches across unrelated courses pair lessons that only share a title."""
    if row["rule"] != "legacy-slug-match":
        return True
    source, target = row["source_path"].split("/")[1], row["target_path"].split("/")[1]
    return target in GENERIC or source not in RETIRED


entries = {}  # source url -> (target path, subpath matching, preserve suffix)


def add(host, path, target, subpath=False, suffix=False):
    if target not in built:
        raise SystemExit(f"redirect target is not a built page: {host}{path} -> {target}")
    source = f"{host}.{DOMAIN}{urllib.parse.quote(path, safe='/')}"
    entries[source] = (WWW + urllib.parse.quote(target, safe="/"), subpath, suffix)


url_map = read("url-map.tsv")
for host in SUBDOMAINS:
    add(host, "/", "/", subpath=True, suffix=True)
for r in url_map:
    host, path, target = r["source_host"], r["source_path"], r["target_path"]
    if host not in SUBDOMAINS or path in ("/", ""):
        continue
    if not target or target == "/":
        target = HOST_HOME.get(host, "/")
    if target not in built:
        target = parent(target) or HOST_HOME.get(host, "/")
    if target != path:
        add(host, path, target, subpath=True)

MOVED = {"/java-june-2017": "/java", "/courses": "/tracks", "/table-of-contents": "/tracks"}
by_slug = {}
for page in built:
    if page.count("/") >= 2:
        by_slug.setdefault((page.split("/")[1], page.rsplit("/", 1)[1]), []).append(page)


def same_course_lesson(path):
    """A lesson that kept its name but moved to another section of the same course."""
    if path.count("/") < 2:
        return ""
    course = re.sub(r"-part-time.*$", "", path.split("/")[1])
    hits = by_slug.get((course, UUID.sub("", path.rsplit("/", 1)[1])), [])
    if len(hits) == 1:
        return hits[0]
    return "/" + course if "/" + course in built and course != path.split("/")[1] else ""


with open(os.path.join(ROOT, "data", "linked-legacy-paths.txt")) as f:
    linked = {line.strip() for line in f if line.strip()}

recovered = {r["legacy_path"]: r for r in read("legacy-recovered.tsv")}
legacy = {r["source_path"]: r for r in url_map if r["source_host"] == "www-legacy"}
unresolved = 0
for path in sorted(set(legacy) | set(recovered) | linked | set(MOVED)):
    if path in built or path in ("", "/"):
        continue
    target = ""
    rec, row = recovered.get(path), legacy.get(path)
    if path in MOVED:
        target = MOVED[path]
    elif rec and rec["target"] in built:
        target = rec["target"]
    elif UUID.sub("", path) in built:
        target = UUID.sub("", path)
    elif row and row["target_path"] in built and trustworthy(row) and not row["rule"].endswith("fallback-index"):
        target = row["target_path"]
    else:
        target = same_course_lesson(path) or parent(path)
        if not target and row and row["target_path"] in built:
            target = row["target_path"]
    if target and target != path:
        add("www", path, target)
    else:
        unresolved += 1

out = os.path.join(ROOT, "data", "redirects.csv")
with open(out, "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["source_url", "target_url", "status_code", "subpath_matching", "preserve_path_suffix"])
    for source, (target, subpath, suffix) in sorted(entries.items()):
        w.writerow([source, target, 301, str(subpath).lower(), str(suffix).lower()])
print(len(entries), "redirects written to data/redirects.csv;", unresolved, "legacy URLs have no good target and will 404")
