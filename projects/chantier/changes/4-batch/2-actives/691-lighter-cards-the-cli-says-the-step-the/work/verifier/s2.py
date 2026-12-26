"""Round 4: each case in which `stack --out-of-draft` refuses a CR, on the real command, to hold
against the line `stack --draft` prints. Each case starts from the same prepared state."""

import shutil
import sys
from pathlib import Path

from h import ch, cr, git, open_batch, prepared, record, wipe
from st import PR, build, edit, ready

sys.stdout.reconfigure(encoding="utf-8")
repo, ids, n = build("r")
a, b, c = ids
ready(repo, ids)
state, keep = repo / ".agents", repo.parent / "r.state"
wipe(keep)
shutil.copytree(state, keep)


def reset() -> None:
    wipe(state)
    shutil.copytree(keep, state)


def case(title: str, *names: str) -> None:
    reset()
    print(f"--- {title}")


def out(*names: str) -> None:
    ch(repo, "stack", "--out-of-draft", *names, "--lease", n)


case("accepted: all three, ready, chain holds")
out(a, b, c)
case("not handed back ready")
edit(repo, b, status="blocked", blocked_reason="x")
out(a, b)
case("ready with no PR recorded")
edit(repo, b, pr=None)
out(a, b)
case("another draft under it")
out(b)
case("head not based on the CR below (restack)")
edit(repo, b, head=git(repo, "rev-parse", "main"))
out(a, b)
case("held")
ch(repo, "order", "hold", b, "--note", "wait")
out(a, b)
case("parked, and a CR waiting on the parked one")
edit(repo, c, after=[b])
ch(repo, "park", b, "--wait", "a user answer", "--epoch", 1)
out(b)
out(a, c)
case("carries a dropped or abandoned CR's changes")
edit(repo, c, carries=[{"release": "CR-900", "head": record(repo)["crs"][0]["head"]}])
out(a, b, c)
case("a running release does not wait for it")
ch(repo, "order", "add", "--note", prepared(repo, "Rel x"), "--release")
rel = record(repo)["crs"][-1]["id"]
edit(repo, rel, status="working", after=[a])
out(a, b)
case("a release PR held for its grant")
ch(repo, "order", "add", "--note", prepared(repo, "Rel y"), "--release")
rel = record(repo)["crs"][-1]["id"]
edit(repo, rel, status="ready", pr=PR.format(9), pr_draft=True, after=[a, b, c], stacked=True, order=4)
ch(repo, "order", "grant", rel, "--note", "releases=1")
out(a, b, c, rel)
case("handed back with no PR (findings ready), a PR recorded or not")
edit(repo, c, no_pr={"verdict": "VERIFIED", "head": None, "commits": []})
out(c)
edit(repo, c, pr=None)
out(c)
case("--draft of a held CR still accepted, its line")
ch(repo, "order", "hold", b, "--note", "wait", show=False)
ch(repo, "stack", "--draft", b, "--lease", n)
reset()
wipe(keep)
