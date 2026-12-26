"""C4, C5, C12 and every listed case: real CLI runs on disposable bundles.

argv: <directory of the console scripts> <scratch directory>
"""

import os
import shutil
import subprocess
import sys
from pathlib import Path

BIN, ROOT = Path(sys.argv[1]), Path(sys.argv[2]) / "bundles"
shutil.rmtree(ROOT, ignore_errors=True)
ROOT.mkdir(parents=True)

GEN = 'generated: { by: "human:a", at: "2026-01-01T00:00:00Z" }\n'


def concept(extra: str = "", body: str = "Text.\n", type_: str = "Note", head: str = "") -> str:
    return (f"---\ntype: {type_}\ntitle: T\ndescription: D\n{GEN}{extra}---\n\n# H\n\n{body}{head}")


INDEX = '---\nokf_version: "0.3"\n---\n\n# Notes\n\n* [T](note.md) - D\n'


def bundle(name: str, files: dict) -> Path:
    path = ROOT / name
    base = {"index.md": INDEX, "note.md": concept()}
    base.update(files)
    for rel, text in base.items():
        if text is None:
            continue
        target = path / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8", newline="\n")
    return path


def run(*args: str, exe: str = "okf-schema"):
    result = subprocess.run(
        [str(BIN / f"{exe}.exe"), *args], capture_output=True, cwd=ROOT,
        env={**os.environ, "PYTHONUTF8": "1", "NO_COLOR": "1", "COLUMNS": "300"},
    )
    text = (result.stdout + result.stderr).decode("utf-8", "replace")
    return result.returncode, text


def show(text: str) -> str:
    lines = [l.strip() for l in text.replace(str(ROOT), "<bundles>").split("\n") if l.strip()]
    return " | ".join(lines)[:600]


def both(name: str, files: dict, label: str = ""):
    path = bundle(name, files)
    for flags in ((), ("--strict",)):
        code, text = run("validate", "--path", path.name, *flags)
        print(f"[{name}] validate {' '.join(flags) or '(plain)'} -> exit {code}: {show(text)}")
    if label:
        print(f"    ({label})")


print("== control")
both("control", {})

print("== C4 and the stricter rows")
both("w12", {"note.md": concept(body="Text.[^1]\n\n[^1]: an ordinary footnote\n")})
both("w5", {"log.md": "# Log\n\n## Notes\n\n* a\n"})
SCHEMA = "type: object\nproperties:\n  type: {type: string}\n"
both("w6", {"_schema/Note.schema.yaml": SCHEMA, "other.md": concept(type_="Unknown"),
            "index.md": INDEX + "* [T](other.md) - D\n"}, "type with no schema beside _schema/")
both("w6-none", {"other.md": concept(type_="Unknown"), "index.md": INDEX + "* [T](other.md) - D\n"},
     "same type, no _schema/")
both("w13", {"note.md": concept("resource: missing.md\n")}, "missing resource, 0.3")
for i, value in enumerate(["all queries in project x.y", "team reports/2026", "all queries in project X"]):
    both(f"w13-scope{i}", {"note.md": concept(f'sources: [{{ id: s, resource: "{value}" }}]\n')}, repr(value))
both("w13-computation", {"note.md": concept("computation: missing.sql\n")})
for i, actor in enumerate(["tool x/1", "1tool/1", "tool+x/1", "a b:c", "bot:x", "lang.agents_a-b/1", "tool/1 2", "human:a b"]):
    both(f"w10-{i}", {"note.md": concept(f'verified: [{{ by: "{actor}", at: "2026-02-01T00:00:00Z" }}]\n')},
         f"actor {actor!r}")
ARRAY = "type: object\nproperties:\n  tags: {type: array}\n"
both("e4-tags", {"_schema/Note.schema.yaml": ARRAY, "note.md": concept("tags: one\n")}, "tags: one vs array")
both("e4-extra", {"_schema/Note.schema.yaml": "type: object\nadditionalProperties: false\nproperties:\n  type: {}\n  title: {}\n  description: {}\n  generated: {}\n",
                  "note.md": concept("x-a-b: 1\n")}, "additionalProperties false")
both("e8", {"note.md": concept('sources: [{ id: s, resource: "https://a.example" }, { id: s, resource: "https://b.example" }]\n')})
both("w1", {"note.md": f"---\ntype: Note\n{GEN}---\n\nText.\n"})
both("w2", {"note.md": concept(body="[x](gone.md)\n")})
both("w3", {"note.md": "---\ntype: Note\ntitle: T\ndescription: D\n---\n\nText.\n"})
both("w4-concept", {"sub/c.md": concept()}, "sub folder with a concept")
both("w4-log", {"sub/log.md": "# Log\n\n## 2026-01-01\n\n* a\n"}, "sub folder with only log.md")
both("w4-root", {"index.md": None}, "bundle root without index.md")
both("w4-assets", {"sub/a.png": "x", "deep/er/c.md": concept(), "deep/er/index.md": "# S\n\n* [T](c.md) - D\n"},
     "folders with only assets or subfolders")
both("w7", {"note.md": concept("tags:\n  - a\n")})
both("w8", {"note.md": concept('timestamp: "2026-01-01T00:00:00Z"\n')})

print("== C5 and the known cases of the introduction")
both("july", {"log.md": "# Log\n\n## July 6\n\n* a\n"})
both("root-unreadable", {"index.md": "---\nokf_version: [unclosed\n---\n\n# Notes\n\n* [T](note.md) - D\n"})
both("root-list", {"index.md": "---\n- a\n- b\n---\n\n# Notes\n\n* [T](note.md) - D\n"})
both("root-dupkey", {"index.md": '---\nokf_version: "0.3"\nokf_version: "0.3"\n---\n\n# Notes\n\n* [T](note.md) - D\n'})
both("idx-empty", {"index.md": ""})
both("idx-fm-only", {"index.md": '---\nokf_version: "0.3"\n---\n'})
both("idx-prose", {"index.md": "Just some prose.\n"})
both("idx-nohead", {"index.md": "* [T](note.md) - D\n"})
both("idx-sub-empty", {"sub/c.md": concept(), "sub/index.md": ""})
both("log-prose", {"log.md": "Some prose only.\n"})
both("log-h1", {"log.md": "# Log\n\n# July 6\n\n* a\n"})
both("log-h3", {"log.md": "# Log\n\n### July 6\n\n* a\n"})
both("log-setext", {"log.md": "# Log\n\nJuly 6\n---\n\n* a\n"})
both("log-indented", {"log.md": "# Log\n\n  ## July 6\n\n* a\n"})
FOUR = f"---\ntype: Note\ntitle: T\ndescription: D\n{GEN}----\nbroken: [unclosed\n---\n\nText.\n"
both("four-dashes", {"note.md": FOUR}, "---- line then a YAML error")
both("four-dashes-control", {"note.md": FOUR.replace("----\n", "")}, "same without the ---- line")

print("== the codes that follow or are about the tool: none found stricter by these probes")

print("== 'a W code fails the run only with --strict'")
p = bundle("lintcheck-w5", {"log.md": "# Log\n\n## Notes\n\n* a\n"})
code, text = run("lint", "--path", p.name, "--check")
print(f"[lintcheck-w5] lint --check -> exit {code}: {show(text)}")
p = bundle("lintcheck-clean", {})
code, text = run("lint", "--path", p.name, "--check")
print(f"[lintcheck-clean] lint --check -> exit {code}: {show(text)}")
for args in (("kb", "validate"),):
    code, text = run(*args, "--help")
    print(f"okf-schema {' '.join(args)} --help -> exit {code}: {show(text)}")

print("== C12 lint reads only concepts for links")
links = {
    "annex.md": "No frontmatter. [t](note.md)\n",
    "notype.md": "---\ntitle: X\n---\n\n[t](note.md)\n",
    "index.md": INDEX,
    "log.md": "# Log\n\n## 2026-01-01\n\n* [t](note.md)\n",
    ".hidden.md": concept(body="[t](note.md)\n"),
    ".dir/c.md": concept(body="[t](note.md)\n"),
}
p = bundle("c12", links)
code, text = run("lint", "--path", p.name)
print(f"[c12] lint -> exit {code}: {show(text)}")
print("    note.md:", show((p / "note.md").read_text(encoding="utf-8")))
print("    notype.md unchanged:", (p / "notype.md").read_text(encoding="utf-8") == links["notype.md"])
links["linker.md"] = concept(body="[t](note.md)\n")
p = bundle("c12-positive", links)
code, text = run("lint", "--path", p.name)
print(f"[c12-positive] lint -> exit {code}")
print("    note.md:", show((p / "note.md").read_text(encoding="utf-8")))

print("== link to the outside (junction)")
outside = ROOT / "outside-target"
outside.mkdir()
(outside / "x.md").write_text(concept(), encoding="utf-8")
p = bundle("junction", {})
made = subprocess.run(["cmd", "/c", "mklink", "/J", str(p / "out"), str(outside)], capture_output=True)
print("mklink exit", made.returncode)
before = (outside / "x.md").read_bytes()
for args in (("validate", "--path", p.name), ("validate", "--path", p.name, "--strict"),
             ("list", "--path", p.name), ("index", "--path", p.name), ("lint", "--path", p.name),
             ("lint", "--path", p.name, "--check"), ("stats", "--path", p.name),
             ("backlinks", "--path", p.name, "note.md"), ("kb", "validate", p.name),
             ("kb", "update", p.name)):
    code, text = run(*args)
    print(f"[junction] {' '.join(args)} -> exit {code}: {show(text)[:230]}")
print("outside file unchanged:", (outside / "x.md").read_bytes() == before,
      "| outside dir content:", sorted(os.listdir(outside)))
os.rmdir(p / "out")
print("junction removed; target still there:", (outside / "x.md").exists())
