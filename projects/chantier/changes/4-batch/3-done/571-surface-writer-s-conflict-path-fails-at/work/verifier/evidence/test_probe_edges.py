"""Verifier probes of the specification's edges, at the pushed head. Prints, asserts nothing."""

import subprocess

from conftest import sh
from writer_rig import QUIET, Rig

from chantier.hub import sync_text
from chantier.writer.git_ops import Failed, Git
from chantier.writer.loop import WriterLoop

D = "projects/demo/changes/"


def _conflicted(r: Rig, names: list[str]) -> None:
    r.seat()
    r.repo.store.ensure_gitignore()
    for n in names:
        r.write(D + n, "base\n")
    r.until("synced")
    for n in names:
        r.write(D + n, "stashed\n")
    r.git("stash", "push", "-q", "--", *[D + n for n in names])
    for n in names:
        r.write(D + n, "by hand\n")
    r.git("commit", "-qam", "by hand")
    r.until("synced")
    subprocess.run(["git", "stash", "pop"], cwd=r.root, capture_output=True, check=False)


def _journal(r: Rig):
    return [(x["type"].split("@")[0], x.get("reason", "")) for x in r.lines() if x.get("source") == "writer"]


def _restart(r: Rig) -> None:
    r.loop.lock.release()
    r.loop = WriterLoop(r.repo)


def test_four_files_non_ascii(rig):
    r = rig()
    _conflicted(r, ["é accent.md", "b.md", "c.md", "d.md"])
    e = r.tick()
    print("\nFOUR", e["state"], e["reason"], ascii(e["text"]))
    print("FOURLINE", ascii(sync_text.sync_blocked_text(r.lines()[-1]))[:420])


def test_restart_still_unmerged(rig):
    r = rig()
    _conflicted(r, ["n.md"])
    r.tick()
    print("\nRESTART-A before", _journal(r))
    _restart(r)
    r.tick()
    print("RESTART-A after", r.entry()["reason"], _journal(r))


def test_restart_after_resolution(rig):
    r = rig()
    _conflicted(r, ["n.md"])
    r.tick()
    r.write(D + "n.md", "resolved\n")
    r.git("add", D + "n.md")
    _restart(r)
    r.until("synced")
    print("\nRESTART-B", r.entry()["state"], _journal(r))


def test_rebase_in_progress_keeps_its_reason(rig):
    r = rig()
    r.seat()
    r.repo.store.ensure_gitignore()
    r.write(D + "n.md", "base\n")
    r.until("synced")
    sh("git", "pull", "-q", cwd=r.other)
    r.write(D + "n.md", "theirs\n", where=r.other)
    sh("git", "commit", "-qam", "theirs", cwd=r.other)
    sh("git", "push", "-q", "origin", "main", cwd=r.other)
    r.write(D + "n.md", "mine\n")
    r.git("commit", "-qam", "mine")
    r.git("fetch", "-q")
    subprocess.run(["git", "rebase", "origin/main"], cwd=r.root, capture_output=True, check=False)
    e = r.tick()
    print("\nBUSY", e["state"], e["reason"], r.git("diff", "--name-only", "--diff-filter=U").splitlines())


def test_failed_read_in_the_preconditions(rig, monkeypatch):
    r = rig()
    _conflicted(r, ["n.md"])
    head = r.head()

    def failing(self):
        raise Failed(("diff",), "cannot read the index")

    monkeypatch.setattr(Git, "unmerged", failing)
    for i in (1, 2):
        e = r.tick(QUIET)
        print(f"\nREADFAIL cycle {i}", e["state"], e["reason"], e["failure"]["cycles"], "HEAD unmoved", r.head() == head, _journal(r))
    print("READFAILLINE", sync_text.sync_blocked_text(r.lines()[-1]))
