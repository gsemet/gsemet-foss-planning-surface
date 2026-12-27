"""Run `just test -k default_port_held` several times, one log per run, one summary line per run.

usage: python runs.py <worktree> <label> <first> <last> [<budget seconds>]
Stops before a new run when the budget is spent, so a foreground call never times out.
"""

from __future__ import annotations

import re
import subprocess
import sys
import time
from pathlib import Path


def main() -> None:
    tree, label, first, last = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    budget = float(sys.argv[5]) if len(sys.argv) > 5 else 420.0
    logs = Path(__file__).resolve().parent / "logs"
    logs.mkdir(exist_ok=True)
    start = time.monotonic()
    longest = 0.0
    for number in range(first, last + 1):
        if time.monotonic() - start + longest * 1.3 > budget:
            print(f"budget spent: next run is {number}")
            return
        began = time.monotonic()
        done = subprocess.run(
            ["just", "test", "-k", "default_port_held"],
            cwd=tree,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            check=False,
        )
        took = time.monotonic() - began
        longest = max(longest, took)
        text = done.stdout + done.stderr
        head = subprocess.run(
            ["git", "-C", tree, "rev-parse", "HEAD"], capture_output=True, text=True, check=True
        ).stdout.strip()
        (logs / f"{label}-{number:02d}.log").write_text(
            f"HEAD {head}\n$ just test -k default_port_held\n{text}\nexit {done.returncode}\n",
            encoding="utf-8",
        )
        summary = [s for s in text.splitlines() if re.search(r"\d+ (passed|failed)", s)]
        print(
            f"{label} run {number:02d} {time.strftime('%H:%M:%S')} exit {done.returncode}"
            f" {took:.0f}s: {summary[-1] if summary else 'no summary'}",
            flush=True,
        )
        plain = re.sub(r"\x1b\[[0-9;]*m", "", text)
        wrong = re.findall(
            r"E\s+AssertionError: assert '[^']*port (\d+)' == '[^']*port (\d+)'", plain
        )
        for got, wanted in wrong:
            print(f"    got port {got}, expected {wanted} ({int(got) - int(wanted):+d})")
        failed = re.findall(r"^FAILED \S+?\[(case\d)\]", plain, re.M)
        if failed:
            print(f"    failed: {', '.join(sorted(failed))}")
        if done.returncode and not wrong:
            print("    (no port line matched; see the log)")


if __name__ == "__main__":
    main()
