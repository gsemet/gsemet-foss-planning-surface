"""Run a one-case scenario copy N times, J at a time; one line per run, the failures' output kept.

usage: repeat.py <copy.py> <runs> <jobs> <label>
"""

import re
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

copy, runs, jobs, label = Path(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
here = Path(__file__).resolve().parent


def one(i: int) -> tuple[int, int, str, float]:
    start = time.monotonic()
    p = subprocess.run(
        [sys.executable, str(copy), "--unit", "surface-board"],
        capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    out = p.stdout + p.stderr
    found = re.findall(r"surface-board \(github\): (\d+/\d+) checks", out)
    checks = found[-1] if found else "?"
    if p.returncode != 0 or checks != "9/9":
        (here / f"fail-{label}-{i}.log").write_text(out, encoding="utf-8")
    return i, p.returncode, checks, time.monotonic() - start


failed = 0
with ThreadPoolExecutor(jobs) as pool:
    for i, code, checks, seconds in pool.map(one, range(1, runs + 1)):
        failed += code != 0 or checks != "9/9"
        print(f"{label} run {i}: exit {code}, {checks} checks, {seconds:.1f} s", flush=True)
print(f"{label}: {runs} runs, {jobs} at a time, {failed} failed")
