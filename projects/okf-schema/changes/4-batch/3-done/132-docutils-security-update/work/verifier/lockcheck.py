"""C1 to C3: compare uv.lock and pyproject.toml between base and head, read from git."""

from __future__ import annotations

import subprocess
import tomllib
from pathlib import Path

REPO = str(Path(__file__).resolve().parents[1] / "scratch" / "r")
BASE = "6d01bc2b8d37083a4e4d39cdec66dce023d687cd"
HEAD = "b4d4682c15c6b96b2e1276d31b1a1b7592b4367b"


def show(rev: str, path: str) -> dict:
    out = subprocess.run(
        ["git", "-C", REPO, "show", f"{rev}:{path}"], capture_output=True, check=True
    ).stdout
    return tomllib.loads(out.decode("utf-8"))


base, head = show(BASE, "uv.lock"), show(HEAD, "uv.lock")


def pairs(lock: dict) -> set[tuple[str, str]]:
    return {(p["name"], p.get("version", "")) for p in lock["package"]}


print("C1 docutils in head lock:", sorted(v for n, v in pairs(head) if n == "docutils"))
print("docutils in base lock:", sorted(v for n, v in pairs(base) if n == "docutils"))
print("C2 only in base:", sorted(pairs(base) - pairs(head)))
print("C2 only in head:", sorted(pairs(head) - pairs(base)))
for lock, label in ((base, "base"), (head, "head")):
    for p in lock["package"]:
        if p["name"] == "sphinx":
            print(label, "sphinx", p["version"], p.get("resolution-markers"))
print("lock manifest base:", base.get("manifest"), "| head:", head.get("manifest"))

bp, hp = show(BASE, "pyproject.toml"), show(HEAD, "pyproject.toml")
for key in ("dependencies", "optional-dependencies", "requires-python"):
    print("C3 project", key, "identical:", bp["project"].get(key) == hp["project"].get(key))
print("C3 dependency-groups identical:", bp.get("dependency-groups") == hp.get("dependency-groups"))
print("head [tool.uv]:", hp["tool"]["uv"])


def entry(lock: dict) -> dict:
    return next(p for p in lock["package"] if p["name"] == "okf-schema")


be, he = entry(base), entry(head)
print("C3 okf-schema runtime deps head:", [d["name"] for d in he["dependencies"]])
for key in ("dependencies", "optional-dependencies", "dev-dependencies", "metadata"):
    print("C3 okf-schema", key, "identical:", be.get(key) == he.get(key))

# Which runtime closure reaches docutils?
index: dict[str, list[dict]] = {}
for p in head["package"]:
    index.setdefault(p["name"], []).append(p)
seen: set[str] = set()
stack = [d["name"] for d in he["dependencies"]]
for extra in he.get("optional-dependencies", {}).values():
    stack += [d["name"] for d in extra]
while stack:
    name = stack.pop()
    if name in seen:
        continue
    seen.add(name)
    for p in index[name]:
        stack += [d["name"] for d in p.get("dependencies", [])]
print("runtime and extras closure:", sorted(seen), "| docutils in it:", "docutils" in seen)
