"""Time each case of the eval kit's dry run, in the one process it runs them in.

Usage, from the checkout to measure:
    uv run --locked python <this file> <checkout> <output file>

Reads evals/kit/dry_run.py of that checkout, wraps each case function with a clock and runs its
own `main()`. Writes one `case <tab> seconds` line per case. The dry run itself writes only its
temporary folder, which it removes.
"""

import sys
import time
from pathlib import Path

checkout, out = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
sys.path.insert(0, str(checkout / "evals" / "kit"))

import dry_run  # noqa: E402

times: list[tuple[str, float]] = []


def timed(name, function):
    def run(arg):
        start = time.time()
        try:
            return function(arg)
        finally:
            times.append((name, time.time() - start))
            out.write_text("".join(f"{n}\t{s:.1f}\n" for n, s in times), encoding="utf-8",
                           newline="\n")

    return run


for name, function in list(dry_run.FUNCTIONS.items()):
    dry_run.FUNCTIONS[name] = timed(name, function)

sys.exit(dry_run.main([]))
