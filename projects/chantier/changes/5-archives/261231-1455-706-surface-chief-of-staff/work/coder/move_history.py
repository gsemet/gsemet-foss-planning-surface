"""Move the role's history names from core/records.py (over 400 lines) to core/steering.py."""

import sys
from pathlib import Path

src = Path(sys.argv[1])


def edit(name, old, new):
    path = src / name
    raw = path.read_bytes()
    crlf = b"\r\n" in raw
    text = raw.decode("utf-8").replace("\r\n", "\n")
    assert text.count(old) == 1, (name, old)
    text = text.replace(old, new)
    path.write_bytes(text.replace("\n", "\r\n" if crlf else "\n").encode("utf-8"))


BLOCK = '''# History: a record made before the rename names the steering role by its old id. It is read,
# never rewritten, and shown as the new one.
OLD_STEERING = "chief-of-staff"
STEERING_TYPES = ("site-manager", OLD_STEERING)


def shown_actor(actor: str) -> str:
    """An event's `actor` as shown."""
    return "site-manager" if actor == OLD_STEERING else actor


'''
edit("core/records.py", BLOCK, "")
edit(
    "core/steering.py",
    '"""A batch no session ever steered: its steering cost is none, never $0.00."""',
    '"""The steering role in a record: its old id, and a batch no session ever steered, whose\n'
    'steering cost is none, never $0.00."""',
)
edit(
    "core/steering.py",
    'NO_SESSION = "none: no session steered it"\n',
    'NO_SESSION = "none: no session steered it"\n' + "\n" + BLOCK.rstrip("\n") + "\n",
)
edit("board/state.py", "    shown_actor,\n", "")
edit("commands/facts.py", "round_limit, shown_actor\n", "round_limit\n")
edit(
    "commands/cost/breakdown.py",
    "import STEERING_TYPES, BatchRecord, read_events",
    "import BatchRecord, read_events",
)
edit(
    "commands/cost/breakdown.py",
    "import NO_SESSION, never_steered",
    "import NO_SESSION, STEERING_TYPES, never_steered",
)
edit(
    "commands/cost/command.py",
    "import STEERING_TYPES, BatchRecord\n",
    "import BatchRecord\n",
)
