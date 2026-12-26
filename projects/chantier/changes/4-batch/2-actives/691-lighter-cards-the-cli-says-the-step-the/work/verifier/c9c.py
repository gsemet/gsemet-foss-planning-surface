"""C9, the release Driver: the release CR's two others set merged in the scratch record."""

import json

from h import V, ch, cr, record


import re
from pathlib import Path

from h import MAIN, WT

repo = V / "d"
file = repo / ".agents/changes/4-batch/batch.json"
data = json.loads(file.read_text("utf-8"))
for c in data["crs"]:
    if c["kind"] != "release":
        c["status"] = "merged"
file.write_text(json.dumps(data), encoding="utf-8")
rel = next(c["id"] for c in data["crs"] if c["kind"] == "release")
ch(repo, "take", rel, "--epoch", 1)


def measure(text: str) -> int:
    for p in sorted((str(p) for p in (V, repo, WT, MAIN)), key=len, reverse=True):
        text = text.replace(Path(p).as_posix(), ".").replace(p, ".")
    return len(text.encode("utf-8"))


got = []
for base in (True, False):
    code, out, err = ch(repo, "brief", "release-driver", rel, "--lease", cr(repo, rel)["lease"]["n"],
                        base=base, show=False)
    assert code == 0, err
    line = next(x for x in out if "release-driver.md" in x)
    path = Path(re.search(r"([A-Za-z]:[^\"`]*?release-driver\.md)", line)[1])
    got.append(measure(path.read_text("utf-8")))
print(f"release-driver base={got[0]} head={got[1]} delta={got[1] - got[0]:+}")
