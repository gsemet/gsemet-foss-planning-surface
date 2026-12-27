"""Run the okfreq CLI from a given source tree: run.py <src> <args...>."""

import sys

src = sys.argv.pop(1)
if src != "-":
    sys.path.insert(0, src)

import okf_schema  # noqa: E402
from okf_schema.okfreq.cli import okfreq  # noqa: E402

if sys.argv[1:] == ["--where"]:
    print(okf_schema.__file__)
    raise SystemExit(0)

sys.argv[0] = "okfreq"
okfreq()
