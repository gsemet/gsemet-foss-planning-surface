"""Verifier probe of CR-578: the head's CLI, as subprocesses, on a scratch repository.

Run from the head worktree's environment; the argument is the scratch folder (must not exist).
"""

import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

WT = "C:/Users/gaeta/Projets/chantier.worktrees/batch-33-CR-578"
ROOT = Path(sys.argv[1])
REPO, REMOTE = ROOT / "p", ROOT / "r.git"
FOLDER = REPO / ".agents" / "changes" / "4-batch"
PR = "https://example.invalid/acme/demo/pull/7"

ENV = {
    k: v
    for k, v in os.environ.items()
    if not k.startswith(("CHANTIER_", "CLAUDE", "T3CODE", "COPILOT", "AI_AGENT", "VIRTUAL_ENV"))
}
ENV.update(
    CHANTIER_HOST="claude",
    CLAUDE_CODE_ENTRYPOINT="claude-desktop",
    CHANTIER_CONFIG_HOME=str(ROOT / "cfg"),
    CHANTIER_SKILL_DIR=WT + "/skills/chantier",
    CHANTIER_PLUGIN_ROOT=WT,
    PYTHONUTF8="1",
)
CLI = ["uv", "run", "--no-sync", "--project", WT, "chantier"]


def short(text):
    return text.replace(str(ROOT), "<scratch>").replace(ROOT.as_posix(), "<scratch>")


def sh(*args, cwd=REPO):
    p = subprocess.run(args, cwd=cwd, env=ENV, capture_output=True, text=True, check=True)
    return p.stdout.strip()


def run(*args, show=True, keep=3):
    p = subprocess.run(
        [*CLI, *map(str, args)], cwd=REPO, env=ENV, capture_output=True, text=True, encoding="utf-8"
    )
    out, err = p.stdout.strip().splitlines(), p.stderr.strip().splitlines()
    if show:
        print(short(f"$ chantier {' '.join(map(str, args))}\n  exit {p.returncode}"))
        for line in out[:keep] + err[:4]:
            print(short("  | " + line))
    return p.returncode, out, err


def record():
    return json.loads((FOLDER / "batch.json").read_text("utf-8"))


def events():
    return [json.loads(x) for x in (FOLDER / "events.jsonl").read_text("utf-8").splitlines()]


def cr(i):
    return record()["crs"][i]


def facts(i):
    c = cr(i)
    out = {k: c.get(k) for k in ("status", "phase", "phase_detail", "phase_at", "notes")}
    out["lease_n_renewed_expires"] = [
        (c.get("lease") or {}).get(k) for k in ("n", "renewed", "expires", "ended")
    ]
    return out


def new(since):
    return [{k: v for k, v in e.items() if k != "t"} for e in events()[since:]]


def step(i, *args, keep=3):
    seen = len(events())
    got = run(*args, keep=keep)
    print("  record:", json.dumps(facts(i)))
    for e in new(seen):
        print(short("  event: " + json.dumps(e)))
    return got


def unchanged(*args):
    before = (FOLDER / "batch.json").read_bytes(), (FOLDER / "events.jsonl").read_bytes()
    run(*args)
    after = (FOLDER / "batch.json").read_bytes(), (FOLDER / "events.jsonl").read_bytes()
    print("  batch.json and events.jsonl byte-identical:", before == after)


ENV["CHANTIER_BATCH"] = record()["id"]
one, two = cr(0)["id"], cr(1)["id"]
n = cr(0)["lease"]["n"]
def ph():
    return [(c.get("status"), c.get("phase"), c.get("phase_detail"), c.get("phase_at")) for c in record()["crs"]]
before = ph()
print("before", [x[:3] for x in before])
run("gate", one, "--first", "--epoch", 1)
print("  phases unchanged:", ph() == before)
run("gate", one, "--stop", "--lease", n)
print("  phases unchanged:", ph() == before)
run("handback", one, "blocked", "why", "--lease", n)
before = ph()
print("after handback", [x[:3] for x in before], "lease ended:", cr(0)["lease"].get("ended"))
step(0, "ship", one, PR, keep=5)
print("  phases unchanged:", ph() == before)
unchanged("ship", one, PR, "--hold", "--lease", n)
unchanged("ship", one, PR, "--hold")
unchanged("phase", one, "verifier", "--note", "x", "--lease", n)
run("take", "--help", keep=0)
