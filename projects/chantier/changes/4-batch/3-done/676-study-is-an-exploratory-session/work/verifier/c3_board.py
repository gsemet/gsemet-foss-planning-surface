"""C3: the board's history and times of the closed batch with studies (scratch project c3)."""

import json
import os
import sys

import probe

os.chdir(probe.SCRATCH / "c3")
from chantier.board import batch_times, state  # noqa: E402
from chantier.board.projects import Project  # noqa: E402
from chantier.core.repo import Repo  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
repo = Repo.find()
times = batch_times._build(Project("c3", repo), "batch-01")
print("board batch.times:")
for c in times["crs"]:
    print(" ", c["cr"], c["source"], "runs=%d segments=%d" % (len(c["times"]["runs"]), len(c["times"]["segments"])))
history = state._history(repo.store, repo.changes)
print("board history records:", [(r.get("batch"), r.get("state"), [(x.get("cr"), x.get("result"), x.get("kind")) for x in r.get("crs", [])]) for r in history])
