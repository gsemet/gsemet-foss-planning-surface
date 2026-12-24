"""The byte test's delta, without a checkout of 181a0fa.

Args: the worktree. Sums the blob sizes of `references/` and `references/topics/` at both heads, then
calls the head's test with 181a0fa's figure (722_800) and with the head's. Read-only.
"""

import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
worktree = Path(sys.argv[1])
for sha in ("181a0fa", "50db1c3"):
    for folder in ("references", "references/topics"):
        out = subprocess.run(
            ["git", "-C", str(worktree), "ls-tree", "-r", "-l", sha, f"skills/chantier/{folder}/"],
            check=True, capture_output=True, encoding="utf-8",
        ).stdout
        print(sha, folder, sum(int(line.split()[3]) for line in out.splitlines()))

tests = worktree / "skills/chantier/scripts/cli/tests"
sys.path.insert(0, str(tests))
import test_help_topics as t  # noqa: E402

head_figure = t.REFERENCES_TOTAL
for figure in (722_800, head_figure):
    t.REFERENCES_TOTAL = figure
    try:
        t.test_the_cards_stay_within_their_totals()
        print(f"REFERENCES_TOTAL={figure}: passed")
    except AssertionError as error:
        print(f"REFERENCES_TOTAL={figure}: FAILED: {str(error).splitlines()[0]}")
