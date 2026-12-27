"""Run the real `okfreq` command and write how often each file of the project is opened."""

from __future__ import annotations

import json
import os
import sys
from collections import Counter

out, project, args = sys.argv[1], os.path.normcase(os.path.realpath(sys.argv[2])), sys.argv[3:]
counts: Counter[str] = Counter()


def hook(event, values):
    if event == "open" and isinstance(values[0], (str, bytes, os.PathLike)):
        path = os.path.normcase(os.path.abspath(os.fsdecode(values[0])))
        if path.startswith(project + os.sep):
            counts[path[len(project) + 1:].replace(os.sep, "/")] += 1


from okf_schema.okfreq.cli import okfreq  # noqa: E402

sys.addaudithook(hook)
try:
    okfreq(args, prog_name="okfreq")
finally:
    with open(out, "w", encoding="utf-8") as stream:
        json.dump(counts, stream)
