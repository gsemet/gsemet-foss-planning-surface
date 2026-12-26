"""C9: each Driver brief generated at base (origin/main) and at head on the same scratch state,
measured as test_brief_bytes.py does (the run's paths counted as one byte)."""

import re
import sys
from pathlib import Path

from h import MAIN, V, WT, ch

sys.stdout.reconfigure(encoding="utf-8")
CASES = [
    ("cr-driver", "a", ["CR-101"]),
    ("pruning-driver", "a", ["CR-102"]),
    ("release-driver", "b", ["CR-102"]),
    ("qa-driver", "b", ["O-3"]),
    ("stack-driver", "s", []),
]


def measure(text: str, repo: Path) -> int:
    runs = [p for p in (V, repo, WT, MAIN)]
    for p in sorted((str(p) for p in runs), key=len, reverse=True):
        text = text.replace(Path(p).as_posix(), ".").replace(p, ".")
    return len(text.encode("utf-8"))


for role, name, unit in CASES:
    sizes = []
    for base in (True, False):
        repo = V / name
        code, out, err = ch(repo, "brief", role, *unit, "--lease", 1, base=base, show=False)
        if code:
            print(role, "base" if base else "head", "exit", code, err.strip().replace(str(V), "<v>"))
            continue
        found = re.search(r"\S[^\n\"`]*?" + re.escape(f"-{role}.md"), "\n".join(out))
        line = next(x for x in out if f"{role}.md" in x)
        path = Path(re.search(r"([A-Za-z]:[^\"`]*?" + re.escape(f"{role}.md") + ")", line)[1])
        sizes.append(measure(path.read_text(encoding="utf-8"), repo))
    print(role, "base/head bytes:", sizes)
