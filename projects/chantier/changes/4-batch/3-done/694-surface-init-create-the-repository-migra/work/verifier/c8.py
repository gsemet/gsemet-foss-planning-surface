"""C8: the clone's real batch, running then paused, refuses with no byte changed; once closed the
same command passes. The batch is the one `batch.py` opened."""

import sys

from h import ROOT, ch, tree

s, code = ROOT / "s", ROOT / "code"
demo = s / "projects" / "demo"
changes = code / ".agents" / "changes"


def both() -> tuple[dict[str, str], dict[str, str]]:
    return tree(changes), tree(demo, skip=(r"changes/\.lifecycle\.lock",))


def refused(label: str) -> None:
    print(f"### C8: {label}")
    before = both()
    ch("--project", demo, "migrate", cwd=s)
    ch("--project", demo, "migrate", "--yes", cwd=s)
    print("fingerprint of the source and the target unchanged:", both() == before, "\n")


batch = ("--batch", "1", "--epoch", "0")
if sys.argv[1] == "paused":
    ch("order", "drop", "CR-107", "--note", "ready", "--batch", "1", cwd=code)
    ch("cancel", "CR-107", *batch, cwd=code)
    ch("pause", *batch, cwd=code)
    refused("paused batch")
else:
    ch("close", "--batch", "1", "--yes", "--unpriced", cwd=code)
    print(sorted(p for p in tree(changes) if p.count("/") < 2 or p.startswith("4-batch")))
