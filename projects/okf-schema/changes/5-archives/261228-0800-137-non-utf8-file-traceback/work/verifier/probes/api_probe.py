"""C12, C6, C11 (BOM), C13 and the okfreq file arguments, with the head Python."""

import re
import shutil
import sys
import tempfile  # noqa: F401  (not used: every folder stays under scratch)
from pathlib import Path

from lib import HERE, WT, changed, fresh, put, run, snap, tb

sys.stdout.reconfigure(encoding="utf-8")
sys.dont_write_bytecode = True
import okf_schema
from okf_schema import api

print("imported from", okf_schema.__file__)
seed = HERE / "seed"
good = (seed / "kb/concepts/broken.md").read_bytes()
FAULTS = {
    "latin1": good.replace(b"title: Broken", b"title: caf\xe9"),
    "utf16": good.decode().encode("utf-16"),
    "date": good.replace(b"tags: [probe]\n", b"tags: [probe]\nwhen: 2026-13-45\n"),
    "time": good.replace(b"tags: [probe]\n", b"tags: [probe]\nwhen: 2026-01-01T25:00:00\n"),
}

print("\n=== C12")
for fault, data in FAULTS.items():
    work = fresh(f"a-{fault}", seed) / "kb"
    put(work / "concepts/broken.md", data)
    put(work / "concepts/pending.md",
        "---\ntype: Concept\ntitle: Pending\ndescription: p\ntags:\n  - x\n---\n\n[good](good.md)\n")
    if fault in ("latin1", "utf16"):
        put(work / "log.md", b"# Log\n\ncaf\xe9\n")
        put(work / "concepts/sub/index.md", b"caf\xe9\n")
    calls = {
        "validate_bundle": lambda: api.validate_bundle(work),
        "validate_markdown_files": lambda: api.validate_markdown_files(
            [work / "concepts/broken.md", work / "concepts/good.md"], work / "_schema"),
        "list_bundle": lambda: api.list_bundle(work),
        "search_bundle": lambda: api.search_bundle(work, "About"),
        "stats_bundle": lambda: api.stats_bundle(work),
        "graph_bundle": lambda: api.graph_bundle(work),
        "backlinks_bundle": lambda: api.backlinks_bundle(work, ["concepts/target"]),
        "format_bundle": lambda: api.format_bundle(work),
        "lint_bundle": lambda: api.lint_bundle(work),
        "index_bundle": lambda: api.index_bundle(work),
        "rewrite_superseded_links": lambda: api.rewrite_superseded_links(work),
        "update_bundle": lambda: api.update_bundle(work),
        "show_bundle": lambda: api.show_bundle(work, "concepts/broken"),
    }
    print(f"-- {fault}")
    for name, call in calls.items():
        before = snap(work)
        try:
            out = call()
            text = str(out).replace(str(work), "kb")
            note = f"ok ({len(text)} chars)"
            if name == "validate_bundle":
                note = "ok errors=" + str([f.code for f in out.errors])
            if name in ("format_bundle", "lint_bundle"):
                entry = [x for x in out if x.path.name == "broken.md"]
                note = f"ok broken changed={entry[0].changed}" if entry else "ok (broken absent)"
        except Exception as exc:  # the point is to see which exception
            note = f"RAISED {type(exc).__name__}: {str(exc)[:70]}"
        diff = changed(before, snap(work))
        kept = (work / "concepts/broken.md").read_bytes() == data
        print(f"  {name:26} {note}; wrote {len(diff)}; broken bytes kept={kept}")

print("\n=== C6")
work = fresh("c6", seed)
kb = work / "kb"
idx = kb / "concepts/index.md"
target = kb / "concepts/target.md"
entry = lambda: [l for l in idx.read_text(encoding="utf-8").splitlines() if "broken.md" in l]
back = lambda: [l for l in target.read_text(encoding="utf-8").splitlines() if "backlinks" in l]
print("start   ", entry(), back())
put(kb / "concepts/broken.md", good.replace(b"About broken", b"About broken caf\xe9"))
for cmd in (("okf-schema", "index", "--path", "kb"), ("okf-schema", "lint", "--path", "kb")):
    code, out, err = run("head", work, *cmd)
    print(cmd[1], code, "tb" if tb(out, err) else "", re.findall(r"E1.*", out + err))
print("latin-1 ", entry(), back())
data = (kb / "concepts/broken.md").read_bytes().replace(b"\xe9", "\u00e9".encode())
put(kb / "concepts/broken.md", data)
for cmd in (("okf-schema", "index", "--path", "kb"), ("okf-schema", "lint", "--path", "kb")):
    code, out, err = run("head", work, *cmd)
    print(cmd[1], code)
print("restored", entry(), back())

print("\n=== C11 byte order mark")
for name, argv in {
    "validate": ["okf-schema", "validate", "--path", "kb"],
    "lint": ["okf-schema", "lint", "--path", "kb"],
    "index": ["okf-schema", "index", "--path", "kb"],
    "list": ["okf-schema", "list", "--path", "kb"],
    "kb update": ["okfkb", "update", "kb"],
    "kb get": ["okfkb", "get", "broken", "kb"],
}.items():
    for where in ("concepts/broken.md", "index.md", "log.md", "concepts/sub/index.md",
                  "_schema/Concept.schema.yaml"):
        res = []
        for side in ("head", "base"):
            work = fresh(f"bom-{side}", seed)
            put(work / "kb" / where, b"\xef\xbb\xbf" + (seed / "kb" / where).read_bytes())
            before = snap(work)
            code, out, err = run(side, work, *argv)
            res.append((code, out.replace(f"bom-{side}", "bom"), err.replace(f"bom-{side}", "bom"),
                        changed(before, snap(work)), tb(out, err)))
        print(f"  {name:10} BOM in {where:30} head x{res[0][0]} base x{res[1][0]} "
              f"{'SAME' if res[0] == res[1] else 'DIFF'}")

print("\n=== C11 same stem in two folders, readable: okfkb get")
for side in ("head", "base"):
    work = fresh(f"stem-{side}", seed)
    put(work / "kb/concepts/sub/target.md",
        (seed / "kb/concepts/target.md").read_bytes().replace(b"A stable idea.", b"Sub copy."))
    for wanted in ("target", "target.md", "concepts/target", "concepts/sub/target.md", "sub/index"):
        code, out, err = run(side, work, "okfkb", "get", wanted, "kb")
        print(f"  {side} get {wanted:24} x{code} "
              f"{'sub' if 'Sub copy.' in out else 'top' if 'A stable idea.' in out else err.strip()[:60]}")

print("\n=== C13")
targets = [WT / "requirements" / "tiers"] + sorted(
    {p.parent for p in (WT / "examples").rglob("index.md")})
roots = [t for t in targets if not any(o != t and o in t.parents for o in targets)]
total = 0
for root in roots:
    report = api.validate_bundle(root)
    bad = [f for f in report.errors if f.code == "E1"]
    total += len(bad)
    print(f"  {root.relative_to(WT).as_posix():60} E1={len(bad)} errors={len(report.errors)}"
          + "".join(f"\n      {f.message.replace(str(WT), '.')}" for f in bad))
from okf_schema._internal.reading import unreadable_file

files = list((WT / "examples").rglob("*.md")) + list((WT / "requirements" / "tiers").rglob("*.md"))
hits = [str(p.relative_to(WT)) for p in files if unreadable_file(p) is not None]
print(f"  every .md under examples/ and requirements/tiers: {len(files)} files, unreadable: {hits}")
