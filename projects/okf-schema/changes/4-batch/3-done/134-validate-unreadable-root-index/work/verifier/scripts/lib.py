"""Verifier's own helpers: write bundles, run base and head commands, sanitize output."""

import hashlib
import os
import re
import shutil
import subprocess
from pathlib import Path

V = Path(__file__).resolve().parent
EVIDENCE = V.parents[1] / "verifier" / "evidence"
EVIDENCE.mkdir(parents=True, exist_ok=True)
BIN = {"base": V / "vb" / "Scripts", "head": V / "w" / ".venv" / "Scripts"}

CONCEPT = """---
type: Concept
title: {t}
description: A concept.
generated: {{by: "human:v", at: "2026-12-01T00:00:00Z"}}
---

# {t}

Text.
"""
ROOT = '---\nokf_version: "0.3"\n---\n\n# Contents\n\n- [A](a.md)\n'
SCHEMA = "type: object\nrequired: [type]\n"


def concept(title="A"):
    return CONCEPT.format(t=title)


def bundle(**extra):
    files = {
        "index.md": ROOT,
        "a.md": concept(),
        "_schema/Concept.schema.yaml": SCHEMA,
    }
    for key, value in extra.items():
        files[key] = value
    return files


def make(side, case, files, name="kb"):
    root = V / "b" / side / case
    if root.exists():
        shutil.rmtree(root)
    root.mkdir(parents=True)
    write(root / name, files)
    return root


def write(root, files):
    root.mkdir(parents=True, exist_ok=True)
    for rel, text in files.items():
        if text is None:
            continue
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(text.encode("utf-8") if isinstance(text, str) else text)


def clean(text, root=None):
    subs = []
    if root is not None:
        subs.append((str(root) + "\\", ""))
        subs.append((root.as_posix() + "/", ""))
        subs.append((str(root), "."))
    subs.append((str(V), "<scratch>"))
    subs.append((V.as_posix(), "<scratch>"))
    for old, new in subs:
        text = text.replace(old, new)
    home = Path.home()
    for form in (str(home), home.as_posix(), str(home).replace("\\", "\\\\")):
        text = re.sub(re.escape(form), "<home>", text, flags=re.IGNORECASE)
    text = re.sub(re.escape(home.name), "<user>", text, flags=re.IGNORECASE)
    return text


def run(side, root, *args, raw=False):
    exe = BIN[side] / f"{args[0]}.exe"
    env = dict(os.environ, PYTHONUTF8="1", PYTHONIOENCODING="utf-8", PYTHONUNBUFFERED="1", NO_COLOR="1")
    env.pop("VIRTUAL_ENV", None)
    done = subprocess.run(
        [str(exe), *args[1:]],
        cwd=root,
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=300,
    )
    out = done.stdout
    return done.returncode, (out if raw else clean(out, root))


def short(out):
    """Keep a traceback's first line and last two lines only."""
    if "Traceback (most recent call last)" in out:
        lines = out.rstrip().split("\n")
        head = out.split("Traceback (most recent call last)")[0]
        return head + "Traceback (most recent call last): [frames cut]\n" + "\n".join(lines[-2:]) + "\n"
    return out


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()[:16]


def codes(out):
    # okf-schema prints "[W25]", okfreq starts the line with "W25 <path>:"
    return [a or b for a, b in re.findall(r"\[([EW]\d+)\]|^([EW]\d+) ", out, re.M)]


class Log:
    def __init__(self, name):
        self.path = EVIDENCE / name
        self.lines = []
        self.failures = []

    def __call__(self, text=""):
        self.lines.append(clean(str(text)))

    def cmd(self, side, root, *args):
        code, out = run(side, root, *args)
        self.lines.append(f"[{side}] $ {' '.join(args)}\n{short(out).rstrip()}\nexit {code}\n")
        return code, out

    def check(self, ok, label):
        self.lines.append(f"  {'ok  ' if ok else 'FAIL'} {label}")
        if not ok:
            self.failures.append(label)

    def close(self):
        summary = f"\nchecks failed: {len(self.failures)}\n" + "".join(f"- {f}\n" for f in self.failures)
        self.path.write_text(clean("\n".join(self.lines) + summary), encoding="utf-8")
        total = sum(1 for line in self.lines if line.startswith("  ok  ") or line.startswith("  FAIL"))
        print(f"{self.path.name}: {total} checks, {len(self.failures)} failed")
        for failure in self.failures:
            print("  FAIL", failure)
