"""Explain the two side probes of ev3.py. Usage: python -I ev3_probe.py <w> <head> <base>"""

import os
import subprocess
import sys
from pathlib import Path

W, HEAD, BASE = Path(sys.argv[1]), sys.argv[2], sys.argv[3]
for entry in sorted(W.glob("u/git-v*/checkouts/*/*")):
    print("cache checkouts entry:", entry.relative_to(W).as_posix(),
          "dir" if entry.is_dir() else "file", ".git there:", (entry / ".git").exists())
drop = {"PYTHONPATH", "CHANTIER_SKILL_DIR", "VIRTUAL_ENV", "UV_OFFLINE", "UV_PROJECT_ENVIRONMENT"}
env = {k: v for k, v in os.environ.items()
       if k.upper() not in drop and not k.upper().startswith("GIT_CONFIG")}
env |= {"GIT_CONFIG_COUNT": "1", "GIT_CONFIG_KEY_0": "core.longpaths",
        "GIT_CONFIG_VALUE_0": "true", "UV_CACHE_DIR": str(W / "u"),
        "UV_TOOL_DIR": str(W / "td"), "PYTHONUTF8": "1"}
k = (W / "k").as_uri()
skill = (W / "k" / "skills" / "chantier").as_posix()
for label, sha, extra in (("head, --skill", HEAD, ["--skill", skill]), ("base, no --skill", BASE, [])):
    p = subprocess.run(["uvx", "--from", f"git+{k}@{sha}", "chantier", *extra, "help"], env=env,
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    out = p.stdout.strip().splitlines()[:1] or p.stderr.strip().splitlines()[-1:]
    print(f"git+file://<clone>@{sha[:8]} chantier help ({label}): exit {p.returncode}: {out}")
