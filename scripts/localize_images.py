#!/usr/bin/env python3
"""Copy lesson images out of a local mirror of the Epicodus S3 bucket into
site/static/images and point the markdown in content/ at the local copies.

usage: python3 scripts/localize_images.py internal/archive/epicodus/_s3-mirror
"""
import os
import re
import shutil
import sys
import urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MIRROR = os.path.expanduser(sys.argv[1])
URL = re.compile(r"https://learnhowtoprogram\.s3\.us-west-2\.amazonaws\.com/([^\s\"'<>)\]]+)")
OUT = os.path.join(ROOT, "site", "static", "images")

copied, missing, owners = {}, set(), {}


def local_path(key):
    clean = key.replace("&", "and").replace("#", "-sharp")
    clean = re.sub(r"[^A-Za-z0-9._/-]+", "-", clean)
    return re.sub(r"-{2,}", "-", clean)


def swap(match):
    key = urllib.parse.unquote(match.group(1).replace("&amp;", "&"))
    src = os.path.join(MIRROR, key)
    if not os.path.isfile(src):
        missing.add(match.group(0))
        return match.group(0)
    rel = local_path(key)
    if owners.setdefault(rel, key) != key:
        raise SystemExit(f"two images map to {rel}: {owners[rel]} and {key}")
    dst = os.path.join(OUT, rel)
    if rel not in copied:
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copyfile(src, dst)
        copied[rel] = os.path.getsize(dst)
    return "/images/" + rel


files = 0
for d, _, names in os.walk(os.path.join(ROOT, "content")):
    for n in names:
        if not n.endswith(".md"):
            continue
        p = os.path.join(d, n)
        text = open(p, encoding="utf-8").read()
        new = URL.sub(swap, text)
        if new != text:
            open(p, "w", encoding="utf-8").write(new)
            files += 1

print(f"rewrote {files} files, copied {len(copied)} images, {sum(copied.values()) / 1e6:.0f} MB")
for m in sorted(missing):
    print("not in mirror:", m)
