"""Follow-ups: W8, and whether a W code fails a run without --strict.

argv: <directory of the console scripts> <scratch directory>
"""

import os
import shutil
import subprocess
import sys
from pathlib import Path

BIN, ROOT = Path(sys.argv[1]), Path(sys.argv[2]) / "bundles2"
shutil.rmtree(ROOT, ignore_errors=True)
ROOT.mkdir(parents=True)

GEN = 'generated: { by: "human:a", at: "2026-01-01T00:00:00Z" }\n'
NOTE = f"---\ntype: Note\ntitle: T\ndescription: D\n{GEN}---\n\n# H\n\nText.\n"
INDEX = '---\nokf_version: "0.3"\n---\n\n# Notes\n\n* [T](note.md) - D\n'


def bundle(name, files):
    path = ROOT / name
    for rel, text in {"index.md": INDEX, "note.md": NOTE, **files}.items():
        target = path / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8", newline="\n")
    return path


def run(*args):
    result = subprocess.run(
        [str(BIN / "okf-schema.exe"), *args], capture_output=True, cwd=ROOT,
        env={**os.environ, "PYTHONUTF8": "1", "NO_COLOR": "1", "COLUMNS": "300"},
    )
    text = (result.stdout + result.stderr).decode("utf-8", "replace").replace(str(ROOT), "<b>")
    return result.returncode, " | ".join(l.strip() for l in text.split("\n") if l.strip())[:500]


p = bundle("w8", {"note.md": NOTE.replace(GEN, 'timestamp: "2026-01-01T00:00:00Z"\n')})
for flags in ((), ("--strict",)):
    print("[w8 timestamp only] validate", flags, run("validate", "--path", p.name, *flags))

for name, files in {
    "stable-clean": {},
    "stable-w5": {"log.md": "# Log\n\n## Notes\n\n* a\n"},
    "stable-w1": {"note.md": NOTE.replace("title: T\n", "")},
    "stable-w19": {"annex.md": "annex\n"},
}.items():
    p = bundle(name, files)
    run("lint", "--path", p.name)
    print(f"[{name}] lint --check", run("lint", "--path", p.name, "--check"))
    print(f"[{name}] validate", run("validate", "--path", p.name))
    print(f"[{name}] kb validate", run("kb", "validate", p.name))
