"""For each DOC_CHECKS entry of the kit in <clone>, print the launch texts missing from the file."""
import sys
from pathlib import Path

clone = Path(sys.argv[1])
sys.path.insert(0, str(clone / "evals/kit"))
import dry_run  # noqa: E402

for name, holds, _ in dry_run.DOC_CHECKS:
    text = (clone / "evals" / name).read_text(encoding="utf-8")
    print(f"{name}: missing {[t for t in holds if t not in text]}")
