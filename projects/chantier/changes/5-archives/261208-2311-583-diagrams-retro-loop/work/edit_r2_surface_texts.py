"""CR-583 round 2: surface-server-texts.md: the new lines of the board's box and of its arrow."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from replace import apply

TEXTS = "surface-server-texts.md"

apply(
    [
        (
            TEXTS,
            "serves the record, the planning folder's files and the web client's files\n```\n",
            "serves the record, the planning folder's files and the web client's files\n"
            "while a client asks for a batch's PRs, it reads them itself, read-only, with your gh or glab:\n"
            "at most every 10 s, while one is not done; a merge not yet recorded: a journal line\n```\n",
        ),
        (
            TEXTS,
            "```md\nreads\n```\n",
            "```md\nreads\n```\n\n```md\nthe board's read of a batch's PRs,\nwhile a client asks for them\n```\n",
        ),
    ]
)
