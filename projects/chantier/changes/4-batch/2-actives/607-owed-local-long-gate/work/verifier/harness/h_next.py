"""`next <cr> --lease` on a working CR with a round recorded, after a carry across a CR below."""
import sys
from pathlib import Path

sys.argv, argv = [sys.argv[0], sys.argv[1]], sys.argv
sys.path.insert(0, str(Path(__file__).parent))
sys.argv = argv
import h  # noqa: E402

rs = h.rs
w = h.world(Path(sys.argv[2]))
a, x, t = h.start(w, ["A base", "X inserted", "T top"], "--mode", "stack")
w.chantier("take", "stack", "--epoch", 1)
w.chantier("agents", "set", "stack", "-", "--epoch", 1)
h.build_cr(w, a, "a.py")
rs.start_driver(w, t)
rs.commit(w, t, "t.py", "CR = 1\n")
rs.ship(w, t, "feat: t.py", w.cr(a)["branch"])
w.chantier("round", t, "--lease", h.lease(w, t))
w.chantier("gate", t, h.GATE)
w.verified(t)
w.chantier("stack", a, t)
h.say("next before any restack")
h.nxt(w, t)
old = h.head(w, t)
h.build_cr(w, x, "x.py", w.cr(a)["branch"])
h.restack(w, t, x, w.sh("git", "rev-parse", f"origin/{w.cr(a)['branch']}", cwd=h.wtree(w, t)))
w.chantier("stack", a, x, t, expect=None)
w.chantier("ship", t, w.cr(t)["pr"])
h.say(f"next after a carry across X on the top ({old[:7]} -> {h.head(w, t)[:7]})")
h.nxt(w, t)
