"""Append one `board@1` journal line to a scratch project's journal, with no server running, through
the one append function. Run with the head's environment: argv = the scratch project, a slug."""

import sys
from pathlib import Path

from chantier.core.repo import Repo
from chantier.hub import journal

repo = Repo.find(Path(sys.argv[1]).parent.parent, sys.argv[1])
written = journal.append(
    repo,
    [{"type": "board@1", "action": "new", "items": [sys.argv[2]], "text": f"new {sys.argv[2]}", "wakes": False}],
    "board",
)
print(f"appended while no server: seq {written[0]['seq']} {sys.argv[2]}")
