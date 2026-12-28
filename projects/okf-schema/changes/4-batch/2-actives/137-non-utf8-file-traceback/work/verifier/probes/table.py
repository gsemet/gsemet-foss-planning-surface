"""C4/C1/C2/C5: every okf-schema and okfkb command on one broken concept, head and base."""

import json
import re
import shutil
import sys

from lib import HERE, changed, fresh, put, run, snap, tb

PENDING = sys.argv[1] == "pending"  # a file that `lint`, `index` and `update` have work on
seed = HERE / "seed"
good = (seed / "kb/concepts/broken.md").read_bytes()


def with_line(line):
    return good.replace(b"tags: [probe]\n", b"tags: [probe]\n" + line + b"\n")


VARIANTS = {
    "clean": good,
    "yaml": good.replace(b"title: Broken", b"title: [unclosed"),
    "u8-fm": good.replace(b"title: Broken", b"title: caf\xe9"),  # line 3
    "u8-body": good.replace(b"needle.", b"needle caf\xe9."),
    "utf16": good.decode().replace("\n", "\r\n").encode("utf-16"),
    "date": with_line(b"when: 2026-13-45"),
    "time": with_line(b"when: 2026-01-01T25:00:00"),
}

COMMANDS = {
    "validate": ["okf-schema", "validate", "--path", "kb"],
    "validate-md": ["okf-schema", "validate-md", "--input", "kb/concepts/**/*.md",
                    "--schemas-dir", "kb/_schema", "--bundle-root", "kb"],
    "lint": ["okf-schema", "lint", "--path", "kb"],
    "lint --check": ["okf-schema", "lint", "--path", "kb", "--check"],
    "lint --diff": ["okf-schema", "lint", "--path", "kb", "--diff"],
    "list": ["okf-schema", "list", "--path", "kb"],
    "index": ["okf-schema", "index", "--path", "kb"],
    "stats": ["okf-schema", "stats", "--path", "kb"],
    "backlinks": ["okf-schema", "backlinks", "--path", "kb", "concepts/target"],
    "trust": ["okf-schema", "trust", "--path", "kb", "concepts/broken"],
    "show": ["okf-schema", "show", "--path", "kb", "concepts/broken"],
    "kb validate": ["okfkb", "validate", "kb"],
    "kb update": ["okfkb", "update", "kb"],
    "kb update --check": ["okfkb", "update", "--check", "kb"],
    "kb update --diff": ["okfkb", "update", "--diff", "kb"],
    "kb search": ["okfkb", "search", "About", "kb"],
    "kb search json": ["okfkb", "search", "About", "kb", "--format", "json"],
    "kb search paths": ["okfkb", "search", "About", "kb", "--format", "paths"],
    "kb read": ["okfkb", "read", "concepts", "kb"],
    "kb query": ["okfkb", "query", "type:concept", "kb"],
    "kb query json": ["okfkb", "query", "type:concept", "kb", "--format", "json"],
    "kb get path": ["okfkb", "get", "concepts/broken", "kb"],
    "kb get stem": ["okfkb", "get", "broken", "kb"],
    "kb get other": ["okfkb", "get", "target", "kb"],
    "okf-schema kb validate": ["okf-schema", "kb", "validate", "kb"],
    "okf-schema kb search": ["okf-schema", "kb", "search", "About", "kb"],
}

results = {}
for variant, data in VARIANTS.items():
    template = HERE / "b" / f"tpl-{variant}"
    if template.exists():
        shutil.rmtree(template)
    shutil.copytree(seed, template)
    put(template / "kb/concepts/broken.md", data)
    if PENDING:
        put(template / "kb/concepts/pending.md",
            "---\ntype: Concept\ntitle: Pending\ndescription: About pending\nkb_status: active\n"
            "tags:\n  - probe\n---\n\n# Pending\n\n[good](good.md)\n")
    for name, argv in COMMANDS.items():
        for side in ("head", "base"):
            work = fresh(f"w-{sys.argv[1]}", template)
            before = snap(work)
            code, out, err = run(side, work, *argv)
            diff = changed(before, snap(work))
            results[f"{variant}|{name}|{side}"] = dict(
                code=code, out=out, err=err, tb=tb(out, err), changed=diff)

(HERE / f"table-{sys.argv[1]}.json").write_text(json.dumps(results), encoding="utf-8")


def e1(text):
    return len(re.findall(r"\bE1\b", text))


def cell(r, base_dir="kb/"):
    files = [c.removeprefix("kb/") for c in r["changed"]]
    touched = "B!" if "concepts/broken.md" in files else ""
    return (f"{'TB ' if r['tb'] else ''}x{r['code']} E1 o{e1(r['out'])}/e{e1(r['err'])}"
            f" w{len(files)}{touched}")


print("cell: [TB] x<exit> E1 o<in stdout>/e<in stderr> w<files written>[B! = broken file written]")
for name in COMMANDS:
    print(f"\n## {name}")
    for variant in VARIANTS:
        h, b = results[f"{variant}|{name}|head"], results[f"{variant}|{name}|base"]
        extra = ""
        if variant in ("clean", "yaml"):
            same = (h["code"], h["out"], h["err"], h["changed"]) == (
                b["code"], b["out"], b["err"], b["changed"])
            extra = "  SAME-AS-BASE" if same else "  DIFFERS-FROM-BASE"
        print(f"  {variant:8} head {cell(h):34} base {cell(b)}{extra}")
