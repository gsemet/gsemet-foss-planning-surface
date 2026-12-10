# gate crashes when the CR folder moves before its last log line

The local Windows long gate went red in `commands/gate.py:_finish` with FileNotFoundError when a cancel moved the CR folder before the gate's last log line (1 red gate and its rerun, CR-554).

Wanted: `_finish` tolerates the moved folder.

From the batch-33 retro (points kept by the retro critic), filed in P1 on the owner's word of 2026-12-04, for later.