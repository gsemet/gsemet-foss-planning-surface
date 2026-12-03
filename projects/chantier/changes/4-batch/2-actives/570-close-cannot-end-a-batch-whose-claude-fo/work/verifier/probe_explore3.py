from rig import Rig, ended

out: list[str] = []
r = Rig("z", out)
(cr,) = r.open("Held")
r.steer()
r.transcript("uuid-now", ended())
r.run("take", cr, "--epoch", "1", show=False)
r.run("agents", "set", cr, "held-1", "--epoch", "1", show=False)
r.run("order", "merged", cr, tail=8)
r.state()
r.run("order", "merged", cr, "--epoch", "1", tail=8)
r.state()
r.run("pause", "--epoch", "1", tail=12)
r.run("agents", "set", "stack", "stacker", "--epoch", "1", tail=8)
r.state()
r.run("close", tail=12)
print("\n".join(out))
