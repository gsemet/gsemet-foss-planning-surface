"""`_Gate.note` swallows a gone log only: another OSError still raises."""

import sys
from pathlib import Path

from chantier.commands.gate import _Gate

here = Path(sys.argv[1])


def note(log: Path) -> str:
    try:
        _Gate(None, "c", "b", here, log, "r", "s", {}).note("x\n")
    except OSError as e:
        return f"raised {type(e).__name__}"
    return "returned"


print("log whose folder is gone:", note(here / "no-such-folder" / "x.log"))
print("log path that is a folder:", note(here))
