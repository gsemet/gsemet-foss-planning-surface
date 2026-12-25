"""Run c11_session.py (unchanged) for several sessions, three at a time.

usage: c11_r2_run.py <skill>:<name>[:surface] ...   (each session also gets `brief`)
"""

import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent


def one(job):
    skill, name, *rest = job.split(":")
    cmd = [sys.executable, "-I", str(HERE / "c11_r3_both.py"), skill, name, "brief", *rest]
    p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    return name, p.returncode, p.stderr[-400:]


with ThreadPoolExecutor(3) as pool:
    for name, code, err in pool.map(one, sys.argv[1:]):
        print(name, "exit", code, err if code else "")
