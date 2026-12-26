"""Round 4: each case in which `stack --out-of-draft` refuses a CR, on the real command, to hold
against the line `stack --draft` prints. Each case starts from the same prepared state."""

import shutil
import sys
from pathlib import Path

from h import ch, cr, git, open_batch, prepared, record, wipe
from st import PR, build, edit, ready

sys.stdout.reconfigure(encoding="utf-8")
repo, ids, n = build("q")
a, b, c = ids
ready(repo, ids)
state, keep = repo / ".agents", repo.parent / "q.state"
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


case("parked, and a CR waiting on the parked one")
edit(repo, b, status="working")
edit(repo, c, after=[b])
ch(repo, "park", b, "--wait", "answer=which way?", "--epoch", 1)
out(b)
out(a, c)
case("handed back with no PR (findings ready), a PR recorded")
edit(repo, c, no_pr={"verdict": "VERIFIED", "head": cr(repo, c)["head"], "commits": []})
out(a, b, c)
reset()
wipe(keep)
