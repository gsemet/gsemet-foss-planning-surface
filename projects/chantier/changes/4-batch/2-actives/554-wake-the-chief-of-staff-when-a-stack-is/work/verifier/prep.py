"""Verifier's prep of the scratch stack batch: python prep.py <planning 4-batch dir> <minutes ago> <steering> [<foreman key>]
Rewrites batch.json (two CRs ready with a PR, no stack driver) and events.jsonl's ready hand-backs."""
import json, sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
b = Path(sys.argv[1]); mins = float(sys.argv[2]); steering = sys.argv[3]
fm = sys.argv[4] if len(sys.argv) > 4 else None
d = json.loads((b / "batch.json").read_text(encoding="utf-8"))
d.update(status="running", steering=steering, foreman_transcript=fm, stack_agent=None,
         chief_transcript="sess-cos", chief_transcripts=["sess-cos"])
for c, n in zip(d["crs"], (950, 951)):
    c.update(status="ready", pr=f"https://github.com/acme/demo/pull/{n}", pr_draft=False)
(b / "batch.json").write_text(json.dumps(d, indent=2), encoding="utf-8")
then = (datetime.now(timezone.utc) - timedelta(minutes=mins)).strftime("%Y-%m-%dT%H:%M:%SZ")
ev = [x for x in (b / "events.jsonl").read_text(encoding="utf-8").splitlines() if '"handback"' not in x]
ev += [json.dumps({"t": then, "actor": "driver", "kind": "handback", "cr": c["id"], "result": "ready"}) for c in d["crs"]]
(b / "events.jsonl").write_text("\n".join(ev) + "\n", encoding="utf-8")
print("handbacks at", then)
