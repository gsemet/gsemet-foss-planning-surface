"""C1, C2, C10: gates elsewhere wait, are stopped, and are seen, by the real flow.

    python flow_gates.py <head|base>     (its Board running: rig.py <side> serve)"""

from __future__ import annotations

import sys
from pathlib import Path

from rig import Rig

sys.stdout.reconfigure(encoding="utf-8")
r = Rig(sys.argv[1])


def rows() -> list[str]:
    _, out, _ = r.run("main", "status", quiet=True)
    return [x for x in out.splitlines() if x.startswith("CR-")]


def show_rows(label: str) -> None:
    r.say(f"$ [main] chantier status   ({label})")
    for x in rows():
        r.say(f"  out| {x}")


def gate(cr: str, *names: str, who: str = "mac"):
    r.say(f"$ [{who}] chantier gate {cr} {' '.join(names)} --lease {r.lease(cr)}   (left running)")
    return r.popen(who, "gate", cr, *names, "--lease", r.lease(cr))


def queued(cr: str) -> bool:
    return any(x.startswith(f"{cr} ") and "gate queued on Mac" in x for x in rows())


r.say("\n=== setup: login, take CR-101/102/104 --environment Mac, CR-103 on the main machine")
r.login()
for cr in ("CR-101", "CR-102", "CR-104"):
    r.run("main", "take", cr, "--epoch", 1, "--environment", "Mac")
r.run("main", "take", "CR-103", "--epoch", 1)
names = {cr: r.worktree(cr).name for cr in ("CR-101", "CR-102", "CR-104")}
c = r.entry("CR-103")
own = Path(c["worktree"])
r.git(r.main, "worktree", "add", "--quiet", "-b", c["branch"], str(own), "main")
names["CR-103"] = own.name

r.say("\n=== parallel 1: a second and a third gate on the Mac")
for cr in ("CR-101", "CR-104", "CR-102"):
    r.hold(names[cr]).write_text("x")
first = gate("CR-101", "held")
r.say(f"  first started: {r.until(lambda: any('start ' + names['CR-101'] in x for x in r.runlines()))}")
fourth = gate("CR-104", "held")

if r.side == "base":
    r.finish(fourth, "mac gate CR-104 (second gate, base)")
    second = None
    show_rows("one gate running on the Mac")
    r.say("\n=== base: --stop and --first")
    r.run("main", "gate", "CR-101", "--stop")
    r.run("main", "gate", "CR-101", "--first", "--epoch", 1)
    r.run("mac", "gate", "CR-101", "--stop")
    r.hold(names["CR-101"]).unlink()
    r.finish(first, "mac gate CR-101")
    r.show_runs()
    r.gates("CR-101", "CR-104")
    raise SystemExit(0)

r.say(f"  CR-104 queued: {r.until(lambda: queued('CR-104'))}")
second = gate("CR-102", "held")
r.say(f"  CR-102 queued: {r.until(lambda: queued('CR-102'))}")
show_rows("CR-101 runs, CR-104 then CR-102 asked")
r.run("mac", "lease", "CR-101")

r.say("\n--- C1: the main machine's gate does not wait for the Mac's")
r.run("main", "gate", "CR-103", "ok", "--lease", r.lease("CR-103"))
r.say("\n--- C2: --stop and --first typed on the main machine, a gate of a Mac CR typed there")
r.run("main", "gate", "CR-101", "--stop")
r.run("main", "gate", "CR-101", "--first", "--epoch", 1)
r.run("main", "gate", "CR-104", "--first", "--epoch", 1)
r.run("main", "gate", "CR-101", "held")
r.run("main", "gate", "CR-101", "--resend")
r.run("mac", "gate", "CR-101", "--first", "--lease", r.lease("CR-101"))
r.say(f"  first still running: {first.poll() is None}")
r.say("\n--- a waiting gate and --stop from the Driver")
r.run("mac", "gate", "CR-102", "--stop")
r.say("\n--- C2: the Driver stops its running gate")
r.run("mac", "gate", "CR-101", "--stop")
r.finish(first, "mac gate CR-101 (the stopped command)")
r.say(f"  next started CR-104: {r.until(lambda: any('start ' + names['CR-104'] in x for x in r.runlines()))}")
show_rows("after the stop")
r.hold(names["CR-104"]).unlink()
r.finish(fourth, "mac gate CR-104")
r.say(f"  next started CR-102: {r.until(lambda: any('start ' + names['CR-102'] in x for x in r.runlines()))}")
show_rows("CR-104 done")
r.hold(names["CR-102"]).unlink()
r.finish(second, "mac gate CR-102")
r.show_runs()
r.gates("CR-101", "CR-102", "CR-103", "CR-104")
r.run("mac", "gate", "CR-101", "--stop")
show_rows("all ended")

r.say("\n=== C1 reverse: the main machine's slot taken, a Mac gate runs at once")
r.hold(names["CR-103"]).write_text("x")
mine = gate("CR-103", "held", who="main")
r.say(f"  main gate started: {r.until(lambda: any('start ' + names['CR-103'] in x for x in r.runlines()))}")
r.run("mac", "gate", "CR-101", "ok", "--lease", r.lease("CR-101"))
r.say(f"  main gate still running: {mine.poll() is None}")
r.hold(names["CR-103"]).unlink()
r.finish(mine, "main gate CR-103")

r.say("\n=== parallel 2: two run on the Mac, the third waits")
r.config(2)
r.runs.unlink()
for cr in ("CR-101", "CR-102", "CR-104"):
    r.hold(names[cr]).write_text("x")
a, b = gate("CR-101", "held"), None
r.until(lambda: any("start " + names["CR-101"] in x for x in r.runlines()))
b = gate("CR-102", "held")
r.say(f"  two started: {r.until(lambda: len(r.runlines()) == 2)}")
third = gate("CR-104", "held")
r.say(f"  CR-104 queued: {r.until(lambda: queued('CR-104'))}")
show_rows("parallel 2")
r.show_runs()
r.hold(names["CR-102"]).unlink()
r.finish(b, "mac gate CR-102")
r.say(f"  CR-104 started in the freed slot: {r.until(lambda: any('start ' + names['CR-104'] in x for x in r.runlines()))}")
r.hold(names["CR-101"]).unlink()
r.hold(names["CR-104"]).unlink()
r.finish(a, "mac gate CR-101")
r.finish(third, "mac gate CR-104")
r.show_runs()
r.config(1)
