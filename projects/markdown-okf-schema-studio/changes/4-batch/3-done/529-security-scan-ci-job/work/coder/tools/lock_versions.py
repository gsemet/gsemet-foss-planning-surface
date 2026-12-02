"""List the packages a uv.lock holds in more than one version, and compare two locks.

Usage: python -I lock_versions.py <uv.lock.before> <uv.lock.after>
"""

import sys
import tomllib
from collections import defaultdict


def versions(path):
    with open(path, "rb") as handle:
        lock = tomllib.load(handle)
    found = defaultdict(list)
    for package in lock["package"]:
        found[package["name"]].append(
            (package.get("version", "?"), tuple(package.get("resolution-markers", [])))
        )
    return found


before = versions(sys.argv[1])
after = versions(sys.argv[2])
print(f"packages before: {len(before)}, after: {len(after)}")
print("\n== packages with more than one entry, after")
for name, entries in sorted(after.items()):
    if len(entries) > 1:
        print(name, [v for v, _ in entries], "(before: %s)" % [v for v, _ in before.get(name, [])])
        for version, markers in entries:
            print("   ", version, *markers, sep=" | ")
print("\n== packages of the old lock whose version set changed")
for name, entries in sorted(before.items()):
    old = sorted(v for v, _ in entries)
    new = sorted(v for v, _ in after.get(name, []))
    if old != new:
        print(name, old, "->", new)
print("\n== new packages:", len(set(after) - set(before)))
print("== removed packages:", sorted(set(before) - set(after)))
for name in ("urllib3", "soupsieve"):
    print(name, [v for v, _ in after[name]])
