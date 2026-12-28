"""Verifier, second pass of CR-138: the error handler after ``reconfigure``, and ``okf-schema lint``."""

from __future__ import annotations

import io
import shutil
import subprocess
import sys
import tarfile

from probe_delta import EVIDENCE, REVS, crash, env, fresh, run
from probe_okfkb import HEAD, SCRATCH, SCRIPTS, concept, put, snap, updated_template

shutil.rmtree(SCRATCH, ignore_errors=True)
SCRATCH.mkdir(parents=True)
for rev, sha in REVS.items():
    blob = subprocess.run(["git", "-C", str(HEAD), "archive", sha, "src"], capture_output=True, check=True).stdout
    with tarfile.open(fileobj=io.BytesIO(blob)) as tar:
        tar.extractall(SCRATCH / rev, filter="data")

lines = []
for rev in ("prev", "head"):
    code = "import sys, okf_schema.okfkb.cli; print(sys.stdout.errors, sys.stderr.errors)"
    p = subprocess.run([str(SCRIPTS / "python.exe"), "-B", "-c", code], env=env(rev), capture_output=True, text=True, cwd=str(SCRATCH))
    lines.append(f"{rev} stdout/stderr error handler after importing okfkb.cli: {p.stdout.strip()}")

template = SCRATCH / "t" / "surrogate" / "kb"
template.parent.mkdir(parents=True)
updated_template(template)
put(template, "concepts/bad\udc80.md", "---\ntype: Concept\ntitle: [x\n---\n")
for command in (("update",), ("validate",)):
    for rev in ("base", "prev", "head"):
        work = fresh(template, "surrogate")
        code, out, err = run(rev, "okfkb", *command, str(work))
        lines.append(f"lone-surrogate file name, {rev} okfkb {command[0]}: exit={code} {crash(err)}")

mixed = SCRATCH / "t" / "lint" / "kb"
mixed.parent.mkdir(parents=True)
updated_template(mixed)
put(mixed, "concepts/\u65b0.md", concept("Cache \u2192 \u7f13\u5b58"))
for command in (("lint", "--check"), ("lint", "--diff"), ("validate",)):
    results = {}
    for rev in ("prev", "head"):
        work = fresh(mixed, "lint")
        results[rev] = (*run(rev, "okf-schema", *command, "--path", str(work), cwd=work), snap(work, times=False))
    code, out, err, _ = results["head"]
    lines.append(f"okf-schema {' '.join(command)} --path: identical={results['prev'] == results['head']} exit={code} {crash(err)} {err.decode('utf-8', 'replace')[:80]!r}")

text = "\n".join(lines) + "\n"
(EVIDENCE / "delta-edges-58d483c.txt").write_text(text, encoding="utf-8")
shutil.rmtree(SCRATCH, ignore_errors=True)
sys.stdout.reconfigure(encoding="utf-8")
print(text)
