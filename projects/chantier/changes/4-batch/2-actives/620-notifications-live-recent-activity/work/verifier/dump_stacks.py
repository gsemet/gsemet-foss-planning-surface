"""Verifier probe helper: ask the probe's own board process (argv[1]) to write its thread stacks."""
import sys
import time
from pathlib import Path

out = Path(__file__).resolve().parent.parent / "scratch" / "stacks.txt"
hook = out.with_name("hook.py")
hook.write_text(
    "import faulthandler\n"
    f"with open({str(out)!r}, 'w') as f: faulthandler.dump_traceback(file=f, all_threads=True)\n",
    encoding="utf-8",
)
sys.remote_exec(int(sys.argv[1]), str(hook))
time.sleep(5)
print(out.read_text() if out.exists() else "no dump yet")
