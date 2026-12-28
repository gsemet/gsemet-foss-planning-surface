"""Verifier probe of CR-138: okfreq on an unreadable base.schema.yaml, base against head."""

from __future__ import annotations

import shutil
import sys

from probe_okfkb import CR, HEAD, SCRATCH, delta, run, snap

FAULTS = {
    "intact": None,
    "not_utf8": lambda old: b"title: Caf\xe9\n",
    "syntax": lambda old: b"type: object\nproperties: [unclosed\n",
    "value": lambda old: old + b"\nx-when: 2026-13-45\n",
    "empty": lambda old: b"",
    "absent": "absent",
}
COMMANDS = (("validate",), ("lint",), ("report",), ("list",))


def main() -> None:
    lines = []
    for name, fault in FAULTS.items():
        for command in COMMANDS:
            results = {}
            writes = {}
            for rev in ("base", "head"):
                project = SCRATCH / "q" / name / "p"
                shutil.rmtree(project, ignore_errors=True)
                shutil.copytree(
                    HEAD / "examples/okfreq-examples", project, ignore=shutil.ignore_patterns("__pycache__")
                )
                schema = project / "requirements/tiers/_schema/base.schema.yaml"
                if fault == "absent":
                    schema.unlink()
                elif fault is not None:
                    schema.write_bytes(fault(schema.read_bytes()))
                before = snap(project, times=False)
                code, out, err = run(rev, "okfreq", *command, str(project / "requirements"))
                writes[rev] = delta(before, snap(project, times=False))
                root = str(project.resolve())
                text = (out + err).replace(root, "<project>").replace(project.as_posix(), "<project>")
                missing = [x for x in text.splitlines() if "missing requirement schema" in x]
                errors = missing or [x for x in text.splitlines() if x.startswith(("Error", "Traceback"))]
                results[rev] = (code, errors[:2], text)
            same_out = results["base"][2] == results["head"][2]
            lines.append(f"## {name} / okfreq {command[0]} (same output: {same_out}; writes base={writes['base']} head={writes['head']})")
            for rev in ("base", "head"):
                code, errors, text = results[rev]
                tb = " TRACEBACK" if "Traceback" in text else ""
                lines.append(f"  {rev} exit={code}{tb} {errors}")
    report = "\n".join(lines) + "\n"
    (CR / "work/verifier/evidence/okfreq-base-schema.txt").write_text(report, encoding="utf-8")
    print(report)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
