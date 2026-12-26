"""C9: fresh live leases (repo d: change, pruning, release) for the CR Drivers, then measure."""

import re
import sys
from pathlib import Path

from h import MAIN, V, WT, ch, cr, mk_repo, open_batch, prepared, record

sys.stdout.reconfigure(encoding="utf-8")
repo = mk_repo("d")
change = prepared(repo, "Alpha change")
prune = prepared(repo, "Beta prune", "# Beta prune\n\nkind: pruning\n\nPrune it.\n")
one, two = open_batch(repo, change, prune, args=("--budget", 20, "--slots", 4))
rel = prepared(repo, "Gamma release")
ch(repo, "order", "add", "--note", rel, "--release", "--epoch", 1, show=False)
ch(repo, "order", "add", "--note", rel, "--release", show=False)
rel_id = record(repo)["crs"][-1]["id"]
for cr_id in (one, two):
    ch(repo, "take", cr_id, "--epoch", 1, show=False)
    ch(repo, "agents", "set", cr_id, "a-" + cr_id, "--epoch", 1, show=False)


def measure(text: str, root: Path) -> int:
    for p in sorted((str(p) for p in (V, root, WT, MAIN)), key=len, reverse=True):
        text = text.replace(Path(p).as_posix(), ".").replace(p, ".")
    return len(text.encode("utf-8"))


def sizes(root: Path, role: str, *unit: str) -> None:
    got = []
    for base in (True, False):
        code, out, err = ch(root, "brief", role, *unit, base=base, show=False)
        if code:
            print(role, "base" if base else "head", "exit", code, err.strip().replace(str(V), "<v>"))
            return
        line = next(x for x in out if f"{role}.md" in x)
        path = Path(re.search(r"([A-Za-z]:[^\"`]*?" + re.escape(f"{role}.md") + ")", line)[1])
        got.append(measure(path.read_text(encoding="utf-8"), root))
    print(f"{role} base={got[0]} head={got[1]} delta={got[1] - got[0]:+}")


sizes(repo, "cr-driver", one, "--lease", "1")
sizes(repo, "pruning-driver", two, "--lease", "1")
for c in record(repo)["crs"]:
    print(c["id"], c.get("kind"), c["status"])
sizes(V / "s", "stack-driver", "stack", "--lease", "1")
sizes(V / "b", "qa-driver", "O-3", "--lease", "1")
# the release CR: its two other CRs out of its way first
for cr_id in (one, two):
    ch(repo, "handback", cr_id, "blocked", "context: c9", "--lease", "1", show=False)
ch(repo, "take", rel_id, "--epoch", 1)
if cr(repo, rel_id)["status"] == "working":
    sizes(repo, "release-driver", rel_id, "--lease", str(cr(repo, rel_id)["lease"]["n"]))
