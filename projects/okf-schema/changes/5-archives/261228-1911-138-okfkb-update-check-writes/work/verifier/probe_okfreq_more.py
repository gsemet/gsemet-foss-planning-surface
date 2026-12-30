"""Verifier: base.schema.yaml that is there but is no schema (beyond the spec's three faults)."""

from __future__ import annotations

import shutil
import sys

from probe_okfkb import CR, HEAD, SCRATCH, run

FAULTS = {"empty": b"", "comment_only": b"# nothing here\n", "list": b"- a\n- b\n"}

lines = []
for name, content in FAULTS.items():
    project = SCRATCH / "r" / name
    shutil.rmtree(project, ignore_errors=True)
    shutil.copytree(HEAD / "examples/okfreq-examples", project, ignore=shutil.ignore_patterns("__pycache__"))
    (project / "requirements/tiers/_schema/base.schema.yaml").write_bytes(content)
    for rev in ("base", "head"):
        code, out, err = run(rev, "okfreq", "validate", str(project / "requirements"))
        text = (out + err).replace(str(project.resolve()), "<project>")
        lines.append(f"{name} {rev} exit={code} " + " | ".join(x for x in text.splitlines() if "base.schema" in x))
report = "\n".join(lines) + "\n"
(CR / "work/verifier/evidence/okfreq-base-schema-not-a-schema.txt").write_text(report, encoding="utf-8")
sys.stdout.reconfigure(encoding="utf-8")
print(report)
