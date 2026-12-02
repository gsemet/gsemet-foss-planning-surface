"""CR-553 verifier probe: prepared stack-batch records in a scratch git repository, the real CLI
run at the base (022626fa) and at the head, outputs written to evidence/<case>.txt."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from datetime import UTC, datetime, timedelta
from pathlib import Path

CR = Path(__file__).resolve().parents[2]
SCRATCH = CR / "work" / "scratch"
PROJ = SCRATCH / "p"
EVID = CR / "work" / "verifier" / "evidence"
PY = r"C:\Users\gaeta\Projets\chantier.worktrees\batch-33-CR-553\.venv\Scripts\python.exe"
TREES = {
    "base 022626fa": SCRATCH / "b",
    "head 8a74b971": Path(r"C:\Users\gaeta\Projets\chantier.worktrees\batch-33-CR-553"),
}
PR = "https://github.com/o/r/pull/"
NOW = datetime.now(UTC)


def ago(minutes: float) -> str:
    return (NOW - timedelta(minutes=minutes)).strftime("%Y-%m-%dT%H:%M:%SZ")


def cr(n: int, **kw: object) -> dict[str, object]:
    base = {
        "id": f"CR-{n}",
        "order": n,
        "status": "ready",
        "pr": f"{PR}{n}",
        "pr_draft": True,
        "head": "abc1234def",
        "path": f"4-batch/2-actives/{n}-slug-{n}",
    }
    return {**base, **kw}


def back(n: int, t: str) -> dict[str, object]:
    return {"t": t, "actor": "driver", "kind": "handback", "cr": f"CR-{n}", "result": "ready"}


def put(crs: list[dict[str, object]], events: list[dict[str, object]], **kw: object) -> None:
    folder = PROJ / ".agents" / "changes" / "4-batch"
    folder.mkdir(parents=True, exist_ok=True)
    for c in crs:
        (PROJ / ".agents" / "changes" / str(c["path"])).mkdir(parents=True, exist_ok=True)
    data = {"id": "batch-01", "mode": "stack", "status": "running", "slots": 0,
            "foreman_epoch": 1, "steering": "foreman", "crs": crs, **kw}
    (folder / "batch.json").write_text(json.dumps(data, indent=1), encoding="utf-8")
    (folder / "events.jsonl").write_text(
        "".join(json.dumps(e) + "\n" for e in events), encoding="utf-8"
    )


def run(tree: Path, *args: str) -> str:
    env = {k: v for k, v in os.environ.items() if not k.startswith("CHANTIER")}
    env["PYTHONPATH"] = str(tree / "skills" / "chantier" / "scripts" / "cli" / "src")
    env["PYTHONIOENCODING"] = "utf-8"
    p = subprocess.run([PY, "-m", "chantier", *args], cwd=PROJ, env=env, capture_output=True,
                       text=True, encoding="utf-8", check=False)
    return f"$ chantier {' '.join(args)}   (exit {p.returncode})\n{p.stdout}{p.stderr}"


def case(name: str, title: str, setup: object, commands: list[list[str]]) -> None:
    out = [f"# {name}: {title}", f"now (UTC) {NOW:%Y-%m-%dT%H:%M:%SZ}; local {NOW.astimezone():%H:%M %z}", ""]
    crs, events, kw = setup  # type: ignore[misc]
    put(crs, events, **kw)
    out += ["batch.json crs: " + json.dumps([{k: c[k] for k in c if k != "path"} for c in crs]),
            "batch fields: " + json.dumps(kw), "events.jsonl:"]
    out += ["  " + json.dumps(e) for e in events]
    for label, tree in TREES.items():
        out += ["", f"===== {label} ====="]
        for args in commands:
            put(crs, events, **kw)  # each command reads the same prepared record
            out.append(run(tree, *args))
    EVID.mkdir(parents=True, exist_ok=True)
    (EVID / f"{name}.txt").write_text("\n".join(out), encoding="utf-8")


S = {"stacked": True}
OUT = {"stacked": True, "pr_draft": False}
STATUS, NEXT = ["status"], ["next", "--epoch", "1"]

CASES = {
    "c1-beside-standing": (
        "one ready CR with a PR beside a standing stack (CR-1, CR-2 stacked), no driver",
        ([cr(1, **S), cr(2, **S), cr(3)], [back(1, ago(60)), back(2, ago(55)), back(3, ago(5))], {}),
        [STATUS, NEXT, ["judge", "CR-3", "--epoch", "1"]],
    ),
    "c2-note-driver": (
        "driver agent-s recorded; CR-3 ready before its take, CR-4 ready after, CR-1/2 stacked",
        ([cr(1, **S), cr(2, **S), cr(3), cr(4)],
         [back(1, ago(60)), back(2, ago(55)), back(3, ago(20)),
          {"t": ago(15), "actor": "foreman", "kind": "take", "cr": None, "lease": 1},
          back(4, ago(5))],
         {"stack_agent": "agent-s"}),
        [STATUS, NEXT, ["judge", "CR-4", "--epoch", "1"]],
    ),
    "c2b-driver-all-held": (
        "driver agent-s recorded; CR-3 ready before its take only (held by the driver)",
        ([cr(1, **S), cr(2, **S), cr(3)],
         [back(1, ago(60)), back(2, ago(55)), back(3, ago(20)),
          {"t": ago(15), "actor": "foreman", "kind": "take", "cr": None, "lease": 1}],
         {"stack_agent": "agent-s"}),
        [STATUS, NEXT],
    ),
    "c3-overdue-31": (
        "no stack, CR-1 and CR-2 handed back ready 40 and 31 minutes ago, no driver",
        ([cr(1), cr(2)], [back(1, ago(40)), back(2, ago(31))], {}),
        [STATUS],
    ),
    "c3-overdue-29": (
        "no stack, CR-1 and CR-2 handed back ready 40 and 29 minutes ago, no driver",
        ([cr(1), cr(2)], [back(1, ago(40)), back(2, ago(29))], {}),
        [STATUS],
    ),
    "c3-overdue-cleared": (
        "beside a standing stack, CR-3 ready 50 min ago, previous driver cleared 20 min ago",
        ([cr(1, **S), cr(2, **S), cr(3)],
         [back(3, ago(50)),
          {"t": ago(20), "actor": "foreman", "kind": "agent", "cr": "stack", "agent": None}],
         {}),
        [STATUS],
    ),
    "c4-grown-no-ask": (
        "stack CR-1, CR-2 out of draft and ready, CR-3 working stacked draft; no stack ask yet",
        ([cr(1, **OUT), cr(2, **OUT), cr(3, status="working", **S)],
         [back(1, ago(60)), back(2, ago(55))], {}),
        [STATUS, NEXT],
    ),
    "c4-asked-both": (
        "same stack; the last stack-ready-to-merge ask named CR-1 and CR-2",
        ([cr(1, **OUT), cr(2, **OUT), cr(3, status="working", **S)],
         [back(1, ago(60)), back(2, ago(55))],
         {"asks": [{"id": "A-1", "sent": ago(50),
                    "text": f"stack-ready-to-merge merge CR-2 {PR}2 CR-1={PR}1 CR-2={PR}2"}]}),
        [NEXT],
    ),
    "c4-asked-one": (
        "same stack; the last stack-ready-to-merge ask named CR-1 only",
        ([cr(1, **OUT), cr(2, **OUT), cr(3, status="working", **S)],
         [back(1, ago(60)), back(2, ago(55))],
         {"asks": [{"id": "A-1", "sent": ago(50),
                    "text": f"stack-ready-to-merge merge CR-1 {PR}1 CR-1={PR}1"}]}),
        [NEXT],
    ),
    "c4-lone": (
        "no stack stands: a lone CR-1 ready out of draft (CR-2 working, no PR)",
        ([cr(1, pr_draft=False), cr(2, status="working", pr=None, pr_draft=None)],
         [back(1, ago(10))], {}),
        [STATUS, NEXT],
    ),
    "c5-judge-alone": (
        "a stack batch with CR-1 alone (CR-2 working, no PR); judge CR-1",
        ([cr(1, pr_draft=False), cr(2, status="working", pr=None, pr_draft=None)],
         [back(1, ago(10))], {}),
        [["judge", "CR-1", "--epoch", "1"]],
    ),
}

if __name__ == "__main__":
    only = sys.argv[1:]
    for name, (title, setup, commands) in CASES.items():
        if not only or name in only:
            case(name, title, setup, commands)
            print("done", name)
