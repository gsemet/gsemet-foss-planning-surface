"""Phases of the made-up surface `v`: `python vphase.py <1|2|3>` edits its two batch records.
1: the sources the first read did not have. 2: the read ask of a finished CR beside a live one.
3: asks read while their CR is still blocked."""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent / "v" / "projects"
T = "2026-12-31T11:00:00Z"


def load(project):
    path = ROOT / project / "changes" / "4-batch" / "batch.json"
    return path, json.loads(path.read_text(encoding="utf-8"))


def save(path, data):
    path.write_text(json.dumps(data, indent=2), encoding="utf-8", newline="\n")


def cr(n, status, title, **more):
    return {"id": f"CR-{n}", "status": status, "order": n, "title": title, "branch": f"b/cr-{n}", **more}


def ask(n, text, **more):
    return {"id": f"A-{n}", "text": text, "sent": T, **more}


def wait(kind, note):
    return [{"id": "w1", "type": kind, "ref": "", "note": note, "since": T}]


phase = sys.argv[1]
if phase == "1":
    path, d = load("orchard")
    d["crs"] += [
        cr(5, "working", "Export the report", waits=wait("answer", "CSV or Excel?"), state_at=T),
        cr(6, "working", "Rotate the signing key", waits=wait("approval", "approve the plan"), state_at=T),
        cr(7, "working", "Publish the plugin", kind="release", cost_usd=6.0,
           grant={"autonomous": 0, "fixes": False, "published": 0, "budget_usd": 5.0}),
    ]
    d["asks"] += [
        ask(4, "CR-3: push of b/cr-3 refused, your word is needed"),
        ask(5, "question CR-5 CSV or Excel?"),
    ]
    save(path, d)
elif phase == "4":
    path, d = load("orchard")
    d["asks"] += [ask(6, "qa found 2 problems, your word is needed")]
    save(path, d)
elif phase == "2":
    path, d = load("harbor")
    d["asks"] = [ask(1, "ready-to-merge CR-4 https://example.com/harbor/pull/31", read=T)]
    save(path, d)
else:
    path, d = load("orchard")
    for a in d["asks"]:
        a["read"] = T
    save(path, d)
