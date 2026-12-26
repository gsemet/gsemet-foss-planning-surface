"""C10, a watcher with no Board: its own lock class, held by this process. Then the fixture again."""

from fixtures import dry, refused
from h import ROOT

from chantier.board.projects import project_name
from chantier.forge import lock
from chantier.lifecycle.plan_survey import in_project

t = ROOT / "t"
dry("after the watcher and its Board ended", "t")
for kind in (lock.WatcherLock, lock.SeatlessLock):
    held = kind(t / ".git", project_name(in_project(t)), "00000000-0000-4000-8000-000000000002")
    held.acquire()
    try:
        refused(f"C10: a watcher's lock held ({kind.__name__}, no Board)", "t")
    finally:
        held.release()
dry("released", "t")
