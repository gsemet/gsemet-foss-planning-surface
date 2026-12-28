"""Make the folder of copies impossible to remove: keep a file open inside it, then run okfreq.

Windows refuses to delete an open file, so every removal attempt fails for real. With
HOLD_FAIL set, the first write of that step raises, to get a rolled-back failure.
"""

import os
import tempfile
from pathlib import Path

from okf_schema.okfreq import cli, move, purge

real_mkdtemp = tempfile.mkdtemp
held = []


def mkdtemp(*args, **kwargs):
    folder = real_mkdtemp(*args, **kwargs)
    if str(kwargs.get("prefix", "")).startswith(("okfreq-move-", "okfreq-purge-")):
        held.append((Path(folder) / "held").open("w"))
    return folder


tempfile.mkdtemp = mkdtemp

step_to_fail = os.environ.get("HOLD_FAIL")
if step_to_fail:
    for module in (move, purge):
        real = getattr(module, "_write", None)
        if real is None:
            continue

        def failing(step, *args, _real=real, **kwargs):
            if step == step_to_fail:
                raise OSError("disk is full")
            return _real(step, *args, **kwargs)

        module._write = failing

if os.environ.get("DISCARD_RAISES"):

    def refuse(backup):
        raise PermissionError("held")

    move._discard = refuse

cli.okfreq(prog_name="okfreq")
