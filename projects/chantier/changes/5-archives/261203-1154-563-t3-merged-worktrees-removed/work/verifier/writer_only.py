"""Runs the scenario's `surface_writer` function alone, from the checkout named; writes nothing in
it. usage: python writer_only.py <checkout>"""

import argparse
import os
import shutil
import sys
import tempfile
import traceback
from pathlib import Path

sys.path.insert(0, str(Path(sys.argv[1]) / "scenario"))
import run_scenario as s  # noqa: E402

for k in list(os.environ):  # the session's own: nothing of it reaches the scratch world
    if k.startswith(("CHANTIER_", "CLAUDE_CODE", "T3CODE_THREAD", "AI_AGENT", "COPILOT_")):
        del os.environ[k]
s.ARGS = argparse.Namespace(verbose=False, keep=False, forge="github")
tmp = Path(tempfile.mkdtemp(prefix="cr563-w-"))
config = tmp / "gitconfig"  # as `run_unit`: the identity only
with config.open("w", encoding="utf-8") as f:
    print("[user]", "name = scenario", "email = scenario@example.com", sep=chr(10), file=f)
os.environ["GIT_CONFIG_GLOBAL"] = str(config)
results = []
real = s.check


def check(label, ok, detail=""):
    results.append((label, bool(ok)))
    real(label, ok, detail)


s.check = check
s.count_commands()
try:
    s.surface_writer(tmp / "writer")
except BaseException as e:  # noqa: BLE001 - reported, as the unit does
    print(f"RAISED {type(e).__name__}: {str(e)[:200]}")
finally:
    shutil.rmtree(tmp, ignore_errors=True)
bad = [label for label, ok in results if not ok]
print(f"SUMMARY: {len(results) - len(bad)}/{len(results)} checks passed")
for label in bad:
    print(f"SUMMARY failed: {label}")
for label, ok in results:
    print(f"SUMMARY check {chr(111)+chr(107) if ok else chr(70)}: {label}")
