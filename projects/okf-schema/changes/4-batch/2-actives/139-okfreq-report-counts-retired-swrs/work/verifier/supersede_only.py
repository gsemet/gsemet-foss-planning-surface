"""Supersede one requirement and compare the figures: supersede_only.py SRC BUNDLES OUT."""

from __future__ import annotations

import json
import shutil
import sys
from pathlib import Path

sys.path.insert(0, sys.argv[1])

from okf_schema.okfreq.cli import okfreq  # noqa: E402

bundles, out = Path(sys.argv[2]), Path(sys.argv[3])


def run(*args: object) -> None:
    okfreq.main([str(a) for a in args], standalone_mode=False)


for mode in ("linked", "validation", "acceptance"):
    ids = json.loads((bundles / mode / "ids.json").read_text(encoding="utf-8"))
    name = {v: k for k, v in ids.items()}
    project = out / mode
    shutil.copytree(bundles / mode / "before", project)
    bundle = project / ".agents" / "requirements"
    for moment in ("before", "after"):
        if moment == "after":
            run("supersede", ids["a2"], ids["a1"], "--path", bundle, "--yes")
            run("update-coverage", bundle)
        report = out / f"{mode}-{moment}.json"
        run("generate-report", bundle, "--output-json", report)
        data = json.loads(report.read_text(encoding="utf-8"))
        totals, markers = data["totals"], data["marker_coverage"]
        print(
            "RESULT", mode, moment,
            "totals", [totals["requirements"], totals["coverage_target_requirements"],
                       totals["tested"]], totals["combined_coverage_percent"],
            "scopes", {k: v.get("requirements", v.get("coverage_target_requirements"))
                       for k, v in data["scopes"].items()},
            "missing", sorted(name[i] for i in markers["missing_tests"]),
            "A-linked", sorted(name[c["id"]] for r in data["requirements"] if r["id"] == ids["A"]
                               for c in r["stakeholder_test_coverage"]["linked_swrs"]),
        )
