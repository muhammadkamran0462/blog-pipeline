#!/usr/bin/env python3
"""mkmeta.py — build the audit meta json straight from an article data module.

    python3 mkmeta.py uk07 uk          -> writes uk07.meta.json

Removes the hand-written meta file (and the chance of it disagreeing with the
article it is meant to describe) from the publish path.
"""
import importlib
import json
import sys

if len(sys.argv) < 3:
    sys.exit("usage: python3 mkmeta.py <module> <country: uk|ie|ca|ftp> [out.json]")

mod_name, country = sys.argv[1], sys.argv[2]
out = sys.argv[3] if len(sys.argv) > 3 else f"{mod_name}.meta.json"

A = importlib.import_module(mod_name).A

meta = {
    "country": country,
    "slug": A["slug"].strip("/").split("/")[-1],
    "title": A["h1"],
    "rm_title": A["meta_title"],
    "rm_desc": A["meta_desc"],
    "focus": A["focus_kw"],
}

with open(out, "w") as fh:
    json.dump(meta, fh, indent=1)

print(out)
for k, v in meta.items():
    print(f"  {k}: {v}")
