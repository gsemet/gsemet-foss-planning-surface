"""Set the scratch batch-01's CR states for one evidence case (verifier scratch, CR-534)."""

import json
import sys
from pathlib import Path

RECORD = Path(".agents/changes/4-batch/batch.json")
PR = "https://gitlab.example.com/acme/demo/-/merge_requests/{n}"

# case -> per CR (101..104): (status, pr?, stacked?); and batch fields
CASES = {
    "first": ({101: ("ready", 1, 0), 102: ("ready", 1, 0)}, {}),
    "partial": ({101: ("merged", 1, 1), 102: ("ready", 1, 0), 103: ("ready", 1, 0)}, {}),
    "driver": ({101: ("ready", 1, 0), 102: ("ready", 1, 0)}, {"stack_agent": "agent-s"}),
    "allstacked": ({101: ("ready", 1, 1), 102: ("ready", 1, 1)}, {}),
    "oneleft": ({101: ("ready", 1, 1), 102: ("ready", 1, 1), 103: ("ready", 1, 0)}, {}),
}

case = sys.argv[1]
crs, fields = CASES[case]
data = json.loads(RECORD.read_text("utf-8"))
data["stack_agent"] = None
data.update(fields)
for c in data["crs"]:
    n = int(c["id"].removeprefix("CR-"))
    status, pr, stacked = crs.get(n, ("queued", 0, 0))
    c["status"] = status
    c["pr"] = PR.format(n=n) if pr else None
    c["stacked"] = bool(stacked)
RECORD.write_text(json.dumps(data, indent=1), encoding="utf-8")
print(f"case {case}: " + ", ".join(f"{c['id']} {c['status']} pr={bool(c['pr'])} stacked={c['stacked']}" for c in data["crs"]) + f"; stack_agent={data['stack_agent']}")
