"""A prepared stack: three CRs, each with a worktree and a commit on the one below."""

import json
from pathlib import Path

from h import V, ch, cr, git, mk_repo, open_batch, prepared, record, transcript

PR = "https://gitlab.example.com/acme/demo/-/merge_requests/{}"


def save(repo: Path, data: dict) -> None:
    (repo / ".agents/changes/4-batch/batch.json").write_text(json.dumps(data), encoding="utf-8")


def edit(repo: Path, cr_id: str, **fields) -> None:
    d = record(repo)
    next(c for c in d["crs"] if c["id"] == cr_id).update(fields)
    save(repo, d)


def build(name: str, extra_args=()) -> tuple[Path, list[str], int]:
    repo = mk_repo(name)
    folders = [prepared(repo, t) for t in ("Cr a", "Cr b", "Cr c")]
    ids = open_batch(repo, *folders, args=("--mode", "stack", "--budget", 20, *extra_args))
    ch(repo, "foreman", "transcript", "uuid-f", "--epoch", 1, show=False)
    assert ch(repo, "take", "stack", "--epoch", 1, show=False)[0] == 0
    assert ch(repo, "agents", "set", "stack", "a-stack", "--epoch", 1, show=False)[0] == 0
    git(repo, "update-ref", "refs/remotes/origin/main", "HEAD")
    for i, cr_id in enumerate(ids, 1):
        assert ch(repo, "take", cr_id, "--epoch", 1, show=False)[0] == 0
        c = cr(repo, cr_id)
        below = "HEAD" if i == 1 else cr(repo, ids[i - 2])["branch"]
        git(repo, "worktree", "add", "-q", "-b", c["branch"], c["worktree"], below)
        wt = Path(c["worktree"])
        (wt / f"f{i}.txt").write_text(f"{i}\n")
        git(wt, "add", ".")
        git(wt, "commit", "-qm", f"c{i}")
        head = git(wt, "rev-parse", "HEAD")
        git(repo, "update-ref", f"refs/remotes/origin/{c['branch']}", head)
    n = record(repo)["stack_lease"]["n"]
    return repo, ids, n


def ready(repo: Path, ids: list[str]) -> None:
    """Each CR handed back ready, with a draft PR (recorded, as the hand-back would)."""
    for i, cr_id in enumerate(ids, 1):
        wt = Path(cr(repo, cr_id)["worktree"])
        d = record(repo)
        c = next(x for x in d["crs"] if x["id"] == cr_id)
        c.update(status="ready", pr=PR.format(i), pr_draft=True, stacked=True, order=i)
        c["head"] = git(wt, "rev-parse", "HEAD")
        if c.get("lease"):
            c["lease"]["ended"] = c["lease"]["renewed"]
        save(repo, d)
