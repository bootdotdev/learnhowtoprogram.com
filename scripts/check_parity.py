#!/usr/bin/env python3
"""Compare the URLs Hugo built with the live full-time URLs in data/live-urls.tsv.

usage: (cd site && hugo) && python3 scripts/check_parity.py
"""
import csv
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUBLIC = os.path.join(ROOT, "site", "public")

built = set()
for d, _, files in os.walk(PUBLIC):
    for name in files:
        if not name.endswith(".html") or name == "404.html":
            continue
        rel = os.path.relpath(os.path.join(d, name), PUBLIC).replace(os.sep, "/")
        built.add("/" + rel[: -len(".html")])
built = {"/" if p == "/index" else p for p in built}

live = set()
with open(os.path.join(ROOT, "data", "live-urls.tsv")) as f:
    for r in csv.DictReader(f, delimiter="\t"):
        if r["host"] == "full-time":
            live.add(r["path"])

missing, extra = sorted(live - built), sorted(built - live)
print(f"live {len(live)}  built {len(built)}  matching {len(live & built)}")
print(f"missing from build: {len(missing)}")
for p in missing:
    print("  -", p)
print(f"built but not live: {len(extra)}")
for p in extra:
    print("  +", p)
sys.exit(1 if missing else 0)
