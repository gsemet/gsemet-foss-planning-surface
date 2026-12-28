"""Description pass: facts of the PR body that verify.md does not settle.

usage: python desc.py <worktree> <base tar of a1b286d src> <new empty folder>
"""

import hashlib
import os
import shutil
import subprocess
import sys
import tarfile
from pathlib import Path

WT, TAR, OUT = (Path(a).resolve() for a in sys.argv[1:4])
if OUT.exists():
    shutil.rmtree(OUT)
OUT.mkdir(parents=True)
with tarfile.open(TAR) as tar:
    tar.extractall(OUT / "base", filter="data")


def env_of(side):
    env = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONDONTWRITEBYTECODE="1")
    env.pop("PYTHONPATH", None)
    if side == "base":
        env["PYTHONPATH"] = str(OUT / "base" / "src")
    return env


def run(side, cwd, *argv):
    p = subprocess.run(
        [str(WT / ".venv" / "Scripts" / f"{argv[0]}.exe"), *argv[1:]],
        cwd=cwd, env=env_of(side), capture_output=True, stdin=subprocess.DEVNULL,
    )
    text = (p.stdout + p.stderr).decode("utf-8", "replace").replace("\r\n", "\n")
    return p.returncode, text.replace(str(OUT), "<out>")


def snap(root):
    return {p.relative_to(root).as_posix(): hashlib.sha1(p.read_bytes()).hexdigest()
            for p in Path(root).rglob("*") if p.is_file()}


def show(label, side, cwd, *argv):
    before = snap(cwd)
    code, text = run(side, cwd, *argv)
    after = snap(cwd)
    written = sorted(k for k in set(before) | set(after) if before.get(k) != after.get(k))
    tb = "Traceback (most recent call last)" in text
    lines = [ln for ln in text.splitlines() if ln.strip()]
    codes = [ln.strip()[:150] for ln in lines if "[W17]" in ln or "[E" in ln or ln.startswith("Error")]
    print(f"{label:28} {side} x{code} tb={tb} written={len(written)}")
    for ln in (lines[-1:] if tb else codes[:3]):
        print(f"      {ln[:220]}")


for side in ("head", "base"):
    where = subprocess.run(
        [str(WT / ".venv" / "Scripts" / "python.exe"), "-c",
         "import okf_schema,sys;print(okf_schema.__file__)"],
        cwd=OUT, env=env_of(side), capture_output=True, text=True,
    ).stdout.strip().replace(str(OUT), "<out>").replace(str(WT), "<wt>")
    print(side, "imports", where)

print("\n## Base.schema.yaml with a plain syntax error (no unreadable file)")
kb = OUT / "kb-seed"
kb.mkdir()
code, text = run("head", kb, "okfkb", "init", "kb")
assert code == 0, text
schema = kb / "kb" / "_schema" / "Base.schema.yaml"
assert schema.is_file()
schema.write_bytes(schema.read_bytes() + b"\nzzz: [\n")
for name, argv in (("okfkb validate", ["validate", "kb"]), ("okfkb update", ["update", "kb"])):
    for side in ("head", "base"):
        work = OUT / f"kb-{argv[0]}-{side}"
        shutil.copytree(kb, work)
        show(name, side, work, "okfkb", *argv)

print("\n## okfreq: log.md that cannot be read")
req = OUT / "req-seed"
(req / "proj").mkdir(parents=True)
assert run("head", req, "okfreq", "init", "proj")[0] == 0
root = req / "proj" / ".agents" / "requirements"
new = ["okfreq", "new", "strs", "Alpha need", "--description", "The tool SHALL print alpha.",
       "--project", "probe", "--user-need", "A user needs alpha.", "--path", "proj"]
code, text = run("head", req, *new)
assert code == 0, text
ident = next((root / "tiers").rglob("*-001.md")).stem
config = root / "config.yml"
cfg = config.read_text(encoding="utf-8")
config.write_text(cfg.replace("scopes:\n", "scopes:\n  other:\n    source_dirs: [src]\n    test_dirs: [tests]\n", 1),
                  encoding="utf-8")
run("head", req, "okfreq", "lint", "proj")
log = root / "tiers" / "log.md"
clean = log.read_bytes() if log.exists() else b"# Update Log\n"
for fault, data in (("latin1", clean + b"\ncaf\xe9\n"),
                    ("date", b"---\nwhen: 2026-13-45\n---\n" + clean)):
    for name, argv in (("validate", ["validate", "proj"]),
                       ("move --yes", ["move", ident, "--scope", "other", "--path", "proj", "--yes"])):
        for side in ("head", "base"):
            work = OUT / f"req-{fault}-{argv[0]}-{side}"
            shutil.copytree(req, work)
            (work / log.relative_to(req)).write_bytes(data)
            show(f"log {fault}: {name}", side, work, "okfreq", *argv)
