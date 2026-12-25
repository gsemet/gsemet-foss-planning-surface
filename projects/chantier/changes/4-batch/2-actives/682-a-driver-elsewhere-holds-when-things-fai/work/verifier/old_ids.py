"""A pytest plugin: run the tests against the parent commit's `gate_step` (e2d61645).

`old_gate_step.py`, beside this file, is `git show e2d61645:.../clients/gate_step.py`; it is run
into the imported module, so no file of the worktree changes.
"""

from pathlib import Path

from chantier.clients import gate_step

_SRC = Path(__file__).with_name("old_gate_step.py")
exec(compile(_SRC.read_text(encoding="utf-8"), str(_SRC), "exec"), gate_step.__dict__)
