"""Description pass 2: the posted sentences on index.md, log.md and okfreq (D1, D2).

usage: python desc2.py <worktree> <base src folder of a1b286d> <new empty folder>
"""

import hashlib
import os
import shutil
import subprocess
import sys
from pathlib import Path

WT, BASE, OUT = (Path(a).resolve() for a in sys.argv[1:4])
if OUT.exists():
    shutil.rmtree(OUT)
OUT.mkdir(parents=True)


def run(side, cwd, *argv):
    env = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONDONTWRITEBYTECODE="1")
    env.pop("PYTHONPATH", None)
    if side == "base":
        env["PYTHONPATH"] = str(BASE)
    p = subprocess.run(
        [str(WT / ".venv" / "Scripts" / f"{argv[0]}.exe"), *argv[1:]],
        cwd=cwd, env=env, capture_output=True, stdin=subprocess.DEVNULL,
    )
    return p.returncode, (p.stdout + p.stderr).decode("utf-8", "replace").replace("\r\n", "\n")


def snap(root):
    return {p.relative_to(root).as_posix(): hashlib.sha1(p.read_bytes()).hexdigest()
            for p in Path(root).rglob("*") if p.is_file()}


def probe(side, seed, rel, data, argv):
    """Copy seed, write data to rel (None: leave), run; return code, text, written, work."""
    work = OUT / "w"
    if work.exists():
        shutil.rmtree(work)
    shutil.copytree(seed, work)
    if rel is not None:
        (work / rel).parent.mkdir(parents=True, exist_ok=True)
        (work / rel).write_bytes(data)
    before = snap(work)
    code, text = run(side, work, *argv)
    after = snap(work)
    written = sorted(k for k in set(before) | set(after) if before.get(k) != after.get(k))
    return code, text, written, work


def cell(code, text, written, name):
    if "Traceback (most recent call last)" in text:
        return f"x{code} TB"
    found = sorted({c for c in ("E1", "E3", "W25") for ln in text.splitlines()
                    if f"[{c}]" in ln and name in ln.replace("\\", "/")})
    return f"x{code} {','.join(found) or '-'}"


print("## D1: index.md and log.md of a knowledge base")
kb = OUT / "kb-seed"
kb.mkdir()
assert run("head", kb, "okfkb", "init", "kb")[0] == 0
(kb / "kb" / "sub").mkdir()
(kb / "kb" / "sub" / "a.md").write_bytes(
    b"---\ntype: Concept\ntitle: A\ndescription: A\n---\n\n# A\n")
run("head", kb, "okfkb", "update", "kb")
targets = ("kb/index.md", "kb/sub/index.md", "kb/log.md")
commands = (("okf-schema", "validate", "--path", "kb"), ("okf-schema", "lint", "--path", "kb"),
            ("okfkb", "validate", "kb"), ("okfkb", "update", "kb"))
for rel in targets:
    clean = (kb / rel).read_bytes() if (kb / rel).exists() else b"# Log\n"
    body = clean.split(b"\n---\n", 1)[1] if clean.startswith(b"---\n") else clean
    faults = {"latin1": clean + b"\ncaf\xe9\n",
              "date": b"---\nokf_version: \"0.3\"\nwhen: 2026-13-45\n---\n" + body}
    for fault, data in faults.items():
        for argv in commands:
            row = []
            for side in ("head", "base"):
                code, text, written, work = probe(side, kb, rel, data, argv)
                kept = (work / rel).read_bytes() == data
                row.append(f"{side} {cell(code, text, written, rel)} kept={kept}")
            print(f"{rel:16} {fault:6} {argv[0]} {argv[1]:8} | " + " | ".join(row))

print("\n## D2: okfreq")
req = OUT / "req-seed"
(req / "proj").mkdir(parents=True)
assert run("head", req, "okfreq", "init", "proj")[0] == 0
root = Path("proj/.agents/requirements")


def must(*argv):
    code, text = run("head", req, *argv)
    assert code == 0, (argv, text)


for title in ("Alpha need", "Beta need"):
    must("okfreq", "new", "strs", title, "--description", "The tool SHALL print alpha.",
         "--project", "probe", "--user-need", "A user needs alpha.", "--path", "proj")
ids = sorted(p.stem for p in (req / root / "tiers").rglob("*-00*.md"))
cfg = req / root / "config.yml"
cfg.write_text(cfg.read_text(encoding="utf-8").replace(
    "scopes:\n", "scopes:\n  other:\n    source_dirs: [src]\n    test_dirs: [tests]\n", 1),
    encoding="utf-8")
must("okfreq", "lint", "proj")
reqdoc = next((req / root / "tiers").rglob(f"{ids[0]}.md")).relative_to(req)
indexes = sorted(p.relative_to(req) for p in (req / root / "tiers").rglob("index.md"))
log = root / "tiers" / "log.md"
if not (req / log).exists():
    (req / log).write_bytes(b"# Update Log\n")
readers = (("okfreq", "validate", "proj"), ("okfreq", "lint", "proj"), ("okfreq", "status", "proj"),
           ("okfreq", "generate-report", "proj", "--output-json", "r.json"))


def summary(code, text, written):
    lines = [ln for ln in text.splitlines() if ln.strip()]
    err = [ln for ln in lines if ln.startswith("Error")]
    tb = "Traceback (most recent call last)" in text
    return f"x{code} tb={tb} lines={len(lines)} Error={len(err)} written={len(written)}"


print("requirement document", reqdoc.name)
for fault, data in (("latin1", (req / reqdoc).read_bytes() + b"\ncaf\xe9\n"),
                    ("date", (req / reqdoc).read_bytes().replace(
                        b"---\n", b"---\nwhen: 2026-13-45\n", 1))):
    for argv in readers:
        code, text, written, _ = probe("head", req, reqdoc, data, argv)
        print(f"  {fault:6} {argv[1]:16} {summary(code, text, written)}")
for rel in [log, indexes[0], indexes[-1]]:
    data = (req / rel).read_bytes() + b"\ncaf\xe9\n"
    for argv in readers:
        code, text, written, _ = probe("head", req, rel, data, argv)
        named = rel.name in text
        print(f"  {rel.relative_to(root).as_posix():22} latin1 {argv[1]:16}"
              f" {summary(code, text, written)} names-file={named}")

data = (req / log).read_bytes() + b"\ncaf\xe9\n"
move = ("okfreq", "move", ids[1], "--scope", "other", "--path", "proj", "--yes")
code, text, written, work = probe("head", req, log, data, move)
after = (work / log).read_bytes()
print(f"  log latin1 move   {summary(code, text, written)} log-changed={after != data}"
      f" old-lines-kept={all(l in after.split(b'\n') for l in data.split(b'\n'))}"
      f" bad-byte-kept={b'caf\xe9' in after}")
sup = OUT / "req-sup"
shutil.copytree(req, sup)
assert run("head", sup, "okfreq", "supersede", ids[0], ids[1], "--path", "proj", "--yes")[0] == 0
data = (sup / log).read_bytes() + b"\ncaf\xe9\n"
code, text, written, work = probe("head", sup, log, data, ("okfreq", "purge", "--path", "proj", "--yes"))
after = (work / log).read_bytes()
print(f"  log latin1 purge  {summary(code, text, written)} log-changed={after != data}"
      f" old-lines-kept={all(l in after.split(b'\n') for l in data.split(b'\n'))}"
      f" bad-byte-kept={b'caf\xe9' in after}")

(req / "one.md").write_bytes((req / reqdoc).read_bytes())
code, text, written, _ = probe("head", req, Path("one.md"), (req / reqdoc).read_bytes() + b"\ncaf\xe9\n",
                               ("okfreq", "in-file", "one.md"))
print(f"  in-file latin1     {summary(code, text, written)}")
guide = root / "guidelines" / "requirements.guidelines.md"
code, text, written, _ = probe("head", req, guide, (req / guide).read_bytes() + b"\ncaf\xe9\n",
                               ("okfreq", "init", "proj", "--force"))
print(f"  init --force latin1 {summary(code, text, written)} names-file={guide.name in text}")
