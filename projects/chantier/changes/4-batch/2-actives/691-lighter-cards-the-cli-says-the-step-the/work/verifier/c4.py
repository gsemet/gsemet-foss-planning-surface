"""C4: the `handback` step of `next`, with a named long gate and with none, on the real flow:
take, worktree, commit, round, ship, gate, verdict, next, then the hand-back as printed."""

import re
import shlex
import sys
from pathlib import Path

from h import ch, cr, git, mk_repo, open_batch, prepared, record

sys.stdout.reconfigure(encoding="utf-8")
PR = "https://gitlab.example.com/acme/demo/-/merge_requests/1"
for name, gate in (("g", True), ("n", False)):
    print(f"=== {'named long gate' if gate else 'no long gate named'}")
    repo = mk_repo(name)
    if gate:
        (repo / "chantier.yaml").write_text(
            "long_gate:\n  commands:\n    tests: git status --short\n", encoding="utf-8"
        )
        git(repo, "add", "chantier.yaml")
        git(repo, "commit", "-qm", "gate")
    git(repo, "update-ref", "refs/remotes/origin/main", "HEAD")
    open_batch(repo, prepared(repo, "Alpha change"))
    one = record(repo)["crs"][0]["id"]
    ch(repo, "take", one, "--epoch", 1, show=False)
    ch(repo, "agents", "set", one, "a-one", "--epoch", 1, show=False)
    c = cr(repo, one)
    wt = Path(c["worktree"])
    git(repo, "worktree", "add", "-q", "-b", c["branch"], str(wt), "HEAD")
    n = c["lease"]["n"]
    ch(repo, "round", one, "--lease", n, show=False)
    (wt / "f.txt").write_text("x\n")
    git(wt, "add", ".")
    git(wt, "commit", "-qm", "c")
    head = git(wt, "rev-parse", "HEAD")
    git(repo, "update-ref", f"refs/remotes/origin/{c['branch']}", head)
    ch(repo, "ship", one, PR, "--lease", n)
    if gate:
        ch(repo, "gate", one, "tests", "--lease", n)
    folder = repo / cr(repo, one)["path"]
    (folder / "work").mkdir(exist_ok=True)
    (folder / "work" / "verify.md").write_text(f"# verify\n\nHead: {head}\n", encoding="utf-8")
    ch(repo, "verdict", one, "VERIFIED", "--lease", n)
    ch(repo, "next", one, "--lease", n, base=True)
    _, out, _ = ch(repo, "next", one, "--lease", n)
