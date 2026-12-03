"""Verifier probe: what each cycle leaves, for the PR's before/after table. No assertion."""

from writer_rig import Rig
from chantier.writer.git_ops import Git

MARKED = "projects/demo/changes/notes.md"


def test_probe(rig, monkeypatch):
    from conftest import sh

    for way in ("merge_ff", "rebase"):
        break
    r: Rig = rig()
    r.seat()
    r.repo.store.ensure_gitignore()
    r.write(MARKED, "base\n")
    r.until("synced")
    real, done = Git.merge_ff, []

    def wrapped(self, *args):
        if not done:
            done.append(True)
            r.write(MARKED, "mine\n")
        real(self, *args)

    monkeypatch.setattr(Git, "merge_ff", wrapped)
    sh("git", "pull", "-q", cwd=r.other)
    r.write(MARKED, "theirs\n", where=r.other)
    sh("git", "commit", "-qam", "theirs", cwd=r.other)
    sh("git", "push", "-q", "origin", "main", cwd=r.other)
    n = 0
    for i in range(1, 12):
        e = r.tick()
        if not done:
            continue
        n += 1
        origin = r.git("show", f"main:{MARKED}", cwd=r.origin)
        lines = [(x["type"].split("@")[0], x.get("reason", "")) for x in r.lines() if x.get("source") == "writer"]
        print(f"cycle {n}: state={e['state']} reason={e['reason']!r} markers_on_origin={'<<<<<<<' in origin} journal={lines}")
        if n == 4:
            break
