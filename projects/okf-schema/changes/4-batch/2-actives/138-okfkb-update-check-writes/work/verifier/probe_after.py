"""Verifier: every file the real run changed is one that ``--check`` announced, and extra probes.

Reads the case folders left by probe_okfkb.py: ``d/<case>/t/kb`` is the input,
``c/<case>/kb`` the same knowledge base after the real run.
"""

from __future__ import annotations

import json
import sys

from probe_okfkb import CR, SCRATCH, delta, snap


def main() -> None:
    report = json.loads((CR / "work/verifier/evidence/okfkb-probe.json").read_text(encoding="utf-8"))
    for name, r in report.items():
        before = snap(SCRATCH / "d" / name / "t" / "kb", times=False)
        after = snap(SCRATCH / "c" / name / "kb", times=False)
        changed = [d for d in delta(before, after) if (before.get(d[1:]) or after.get(d[1:])) is not None]
        announced = set(r["would_index"])
        announced |= {x.replace("\\", "/").removeprefix("<kb>/") for x in r["would_lint"]}
        announced |= {
            line.strip().split(":")[0]
            for line in r["check_stdout"].splitlines()
            if line.startswith("  ") and "\u2192" in line
        }
        extra = [d for d in changed if d[1:] not in announced]
        code = r["exit"]["okfkb update --check"]
        print(
            f"{name}: check-exit={code} real-changed={len(changed)} "
            f"not-announced={extra} exit-consistent={bool(changed) == (code == 1)}"
        )


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
