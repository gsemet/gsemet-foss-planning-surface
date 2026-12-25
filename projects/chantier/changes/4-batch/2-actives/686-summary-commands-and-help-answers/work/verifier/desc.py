"""The description's near-match claims, on the head's topics and commands: run with the
worktree's .venv python."""

from __future__ import annotations

import difflib

from chantier.commands.help import NEAR, _commands, load_topics

known = list(dict.fromkeys([*load_topics(), *_commands()]))
for name in ("nope", "leese", "leas", "other", "leses", "lese", "sumary", "stak", "bord"):
    loose = difflib.get_close_matches(name, known)  # difflib's default, the previous cutoff
    strict = difflib.get_close_matches(name, known, cutoff=NEAR)
    print(f"{name}: 0.6 {loose} | {NEAR} {strict}")
