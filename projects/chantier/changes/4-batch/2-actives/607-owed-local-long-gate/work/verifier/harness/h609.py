"""CR-607 on CR-609's base: the owed due item with a stack driver and its lease, real CLI.

usage: <worktree>/.venv/python h609.py <worktree> <world dir>
Throwaway project (see h.py). The stack driver's commands on a CR run with no `--lease`.
"""

import json
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import h  # noqa: E402

rs = h.rs
root = Path(sys.argv[2])
if root.exists():
    shutil.rmtree(root, onerror=lambda f, p, _: (Path(p).chmod(0o700), f(p)))
w = h.world(root)
a, x, m, t = h.start(w, ["A base", "X inserted", "M middle", "T top"], "--mode", "stack")
w.chantier("take", "stack", "--epoch", 1)
w.chantier("agents", "set", "stack", "-", "--epoch", 1)
h.build_cr(w, a, "a.py")
h.build_cr(w, m, "m.py", w.cr(a)["branch"])
h.build_cr(w, t, "t.py", w.cr(m)["branch"])
old_m, old_t = h.head(w, m), h.head(w, t)
w.chantier("stack", a, m, t)
for cr in (a, m, t):
    w.chantier("handback", cr, "ready", w.cr(cr)["pr"], expect=None)
h.build_cr(w, x, "x.py", w.cr(a)["branch"])
w.chantier("handback", x, "ready", w.cr(x)["pr"], expect=None)

h.say("a stack driver is recorded; it restacks M onto X and T onto M")
w.chantier("stack", a, x, m, t, expect=None)
w.chantier("take", "stack", "--epoch", 1, expect=None)
w.chantier("agents", "set", "stack", "agent-9", "--epoch", 1)
n = w.batch()["stack_lease"]["n"]
print("stack lease:", n, "| CR leases:", {c["id"]: c.get("lease", {}).get("n") for c in w.batch()["crs"]})
h.restack(w, m, x, w.sh("git", "rev-parse", f"origin/{w.cr(a)['branch']}", cwd=h.wtree(w, m)))
h.restack(w, t, m, old_m)

h.say("ship with the stack's number: CR-609's refusal, nothing recorded")
before = len(h.events(w, m, "carry"))
w.chantier("ship", m, w.cr(m)["pr"], "--lease", n, expect=None, lease=False)
print("carry events of M added:", len(h.events(w, m, "carry")) - before)
h.say("ship with no --lease, as the refusal says")
w.chantier("ship", m, w.cr(m)["pr"], expect=None, lease=False)
w.chantier("ship", t, w.cr(t)["pr"], expect=None, lease=False)
for cr in (m, t):
    print(cr, "carry:", json.dumps(h.events(w, cr, "carry")[-1]))
w.chantier("stack", a, x, m, t, "--lease", n, expect=None, lease=False)

h.say("next --epoch with a live stack lease")
w.chantier("next", "--epoch", 1)
h.say("next <top> --lease <stack n> (no claim of the CR's)")
w.chantier("next", t, "--lease", n, expect=None, lease=False)

h.say("the stack lease not confirmed (prepared state: its expiry set in the scratch record)")
record = w.folder() / "batch.json"
data = json.loads(record.read_text("utf-8"))
data["stack_lease"]["expires"] = "2026-01-01T00:00:00+00:00"
record.write_text(json.dumps(data), "utf-8")
w.chantier("next", "--epoch", 1)
w.chantier("status", "--refresh", "--epoch", 1)
h.batch_status(w, t, m)

h.say("gate with the stack's number: refused with what to run; with none: the run")
w.chantier("gate", t, h.GATE, "--lease", n, expect=None, lease=False)
w.chantier("gate", t, h.GATE, expect=None, lease=False)
w.chantier("handoff", t)
h.say("next --epoch after the run")
w.chantier("next", "--epoch", 1)
w.chantier("judge", t, "--local-gate", "--epoch", 1, expect=None, lease=False)
h.say("the stack's restart route as the due item words it")
w.chantier("agents", "set", "stack", "-", "--epoch", 1)
w.chantier("next", "--epoch", 1)
