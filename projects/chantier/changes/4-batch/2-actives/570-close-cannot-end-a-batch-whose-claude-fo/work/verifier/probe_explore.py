from rig import Rig, ended

out: list[str] = []
r = Rig("x", out)
(cr,) = r.open("Held")
r.steer()
r.transcript("uuid-now", ended())
r.transcript("uuid-chief", ended("h0"))
r.run("take", cr, "--epoch", "1", tail=5)
r.transcript("uuid-now/subagents/agent-held-1", ended("d0"))
r.run("agents", "set", cr, "held-1", "--epoch", "1", tail=5)
r.state()
r.drop(cr)
r.state()
r.run("pause", "--epoch", "1", tail=12)
r.state()
r.run("close", tail=40)
print("\n".join(out))
