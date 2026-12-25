"""Run only the `remote_cli` case of the surface-board unit, in a scratch world.

usage: uv run --no-sync --project <checkout> python repro_remote_status.py <checkout> [--cycle] [--fixed]

`--cycle` holds `status --profile local` until one more planning sync cycle has run (45 s at
most), so the 30 s cycle falls between the remote `status` and the local one, as it may on a slow
run. `--fixed` tries the proposed fix without editing the checkout: the planning sync of the
case's world runs its first cycle and no other.
"""

import argparse
import os
import sys
import tempfile
import time
from pathlib import Path

checkout = Path(sys.argv[1]).resolve()
CYCLE, FIXED = "--cycle" in sys.argv[2:], "--fixed" in sys.argv[2:]
sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
sys.path.insert(0, str(checkout / "scenario"))

import run_scenario as s  # noqa: E402

s.ARGS = argparse.Namespace(forge="github", keep=False, verbose=False)
real = s.SurfaceWorld.chantier
last_paths: set[str] = set()
began = time.monotonic()


def entry(world):
    return s.surface_entry(world).get("plansync") or {}


def observed(self, *args, **kw):
    global last_paths
    if args[:1] != ("status",) or kw.get("project") or not entry(self):
        return real(self, *args, **kw)
    local = "local" in args
    if local and CYCLE:
        seen, end = entry(self).get("last_cycle"), time.monotonic() + 45
        while entry(self).get("last_cycle") == seen and time.monotonic() < end:
            time.sleep(0.2)
    before, paths = entry(self), set(self.surface_files())
    code, out = real(self, *args, **kw)
    line = next((x for x in out if x.startswith("planning sync:")), "-")
    print(f"t+{time.monotonic() - began:5.1f}s status{' --profile local' if local else ''}: "
          f"entry pending={before.get('pending')} last_cycle={before.get('last_cycle')}; "
          f"git lists {len(paths)} files, new since the last status: "
          f"{sorted(paths - last_paths) if last_paths else '-'}; printed: {line}")
    last_paths = paths
    return code, out


s.SurfaceWorld.chantier = observed
if FIXED:
    init = s.SurfaceWorld.__init__

    def one_cycle(self, root):
        init(self, root)
        self.env["CHANTIER_PLANSYNC_TEST_TIMES"] = "3600:3600:3600:3600:7200"

    s.SurfaceWorld.__init__ = one_cycle
tmp = Path(tempfile.mkdtemp(prefix="cs-debugger-"))
config = tmp / "gitconfig"
config.write_text("[user]\n\tname = scenario\n\temail = scenario@example.com\n", encoding="utf-8")
os.environ["GIT_CONFIG_GLOBAL"] = str(config)
try:
    s.remote_cli(s.World(tmp))
finally:
    left = s.remove_tree(tmp)
    print(f"{checkout.name} cycle={CYCLE} fixed={FIXED}: {s.CHECKS['pass']} passed, "
          f"{s.CHECKS['fail']} failed, {time.monotonic() - began:.1f} s; scratch {left or 'removed'}")
    for label in s.FAILED:
        print(f"  failed: {label}")
