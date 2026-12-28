"""C2 (main machine's refusals), C5, C6, C7 by the real flow: a Board, and a second clone logged in
as Mac. No worktree is created on the Mac: under this scratch path a command that reads one fails
on the path's length.

    python flow_seen.py <head|base> <seen|blocked|ready>     (its Board running)

`at(n)` reads the planning files as if n seconds from now (`core.clock.fix`); `mac_skewed(n)` sends
a Mac command whose own clock is n seconds off."""

from __future__ import annotations

import sys

from rig import Rig

sys.stdout.reconfigure(encoding="utf-8")
r = Rig(sys.argv[1])
part = sys.argv[2]

AT = (
    "import sys\nfrom chantier.core import clock\nclock.fix(clock.after(int(sys.argv[1])))\n"
    "from chantier.cli import main\nsys.exit(main(sys.argv[2:]))"
)
SKEW = (
    "import sys\nfrom chantier.core import clock\nfrom chantier.clients import elsewhere\n"
    "off = int(sys.argv[1])\nelsewhere.now = lambda: clock.after(off)\n"
    "from chantier.cli import main\nsys.exit(main(sys.argv[2:]))"
)


def at(seconds: int, *args):
    r.say(f"$ [main, clock +{seconds} s] chantier {' '.join(map(str, args))}")
    return r.finish(r.popen("main", seconds, *args, prelude=AT), "main")


def mac_skewed(seconds: int, *args):
    r.say(f"$ [mac, its clock {seconds:+d} s] chantier {' '.join(map(str, args))}")
    return r.finish(r.popen("mac", seconds, *args, prelude=SKEW), "mac")


def journal(label: str) -> None:
    found = [(e.get("unit"), e.get("type"), e.get("wakes"), e.get("text", "")[:110]) for e in r.journal("handback")]
    r.say(f"  journal handback lines ({label}): {len(found)} {found}")


if part == "seen":
    r.say("\n=== setup: login, take CR-101/102/104 --environment Mac, CR-103 on the main machine")
    r.login()
    for cr in ("CR-101", "CR-102", "CR-104"):
        _, out, _ = r.run("main", "take", cr, "--epoch", 1, "--environment", "Mac", quiet=True)
        r.say(f"$ [main] chantier take {cr} --environment Mac -> {out.splitlines()[0]}")
    r.run("main", "take", "CR-103", "--epoch", 1, quiet=True)
    one = r.lease("CR-101")

    r.say("\n=== C5: working, with the time left on the lease line")
    r.run("mac", "lease", "CR-101", "renew", "--lease", one)
    r.run("main", "status")
    r.run("main", "lease", "CR-101")
    r.run("main", "lease", "CR-103")
    at(180, "status")

    r.say("\n=== C2: --stop and --first typed on the main machine for a CR held on the Mac")
    r.run("main", "gate", "CR-101", "--stop")
    r.run("main", "gate", "CR-101", "--first", "--epoch", 1)
    r.run("main", "gate", "CR-101", "ok")

    r.say("\n=== C6: the Mac's clock 7 min ahead, behind, then 30 s")
    for seconds in (420, -420, 30):
        mac_skewed(seconds, "lease", "CR-101", "renew", "--lease", one)
        lease = r.entry("CR-101")["lease"]
        r.say(f"  record| lease renewed {lease['renewed']} expires {lease['expires']}")
        r.run("main", "status")
    mac_skewed(420, "lease", "CR-101", "renew", "--lease", one)
    at(660, "lease", "CR-101")
    mac_skewed(0, "lease", "CR-101", "renew", "--lease", one)

    r.say("\n=== C5: CR-102 says it waits (wait), CR-104 (msg steering blocked), CR-101 says nothing")
    r.run("mac", "wait", "CR-102", "add", "answer", "--ref", "q7", "--note", "which one?", "--lease", r.lease("CR-102"))
    r.run("mac", "msg", "steering", "blocked", "the forge is down", "--cr", "CR-104", "--lease", r.lease("CR-104"))
    at(1680, "status")
    at(1680, "next", "--epoch", 1)
    r.say("\n--- the message read by the steering session: CR-104 is silent like CR-101")
    r.run("main", "inbox", "--read", "all", "--epoch", 1)
    at(1680, "status")
    at(1680, "next", "--epoch", 1)

elif part in ("blocked", "ready"):
    cr = {"blocked": "CR-101", "ready": "CR-102"}[part]
    r.say(f"\n=== C7: `handback {cr} {part}` typed on the Mac")
    journal("before")
    extra = ("--no-pr",) if part == "ready" else ()
    why = "the forge is down" if part == "blocked" else "done"
    r.run("mac", "handback", cr, part, why, *extra, "--lease", r.lease(cr))
    journal("after")
    if part == "blocked":
        r.say("\n--- from the main machine")
        r.run("main", "handback", "CR-103", "blocked", "stuck here", "--lease", r.lease("CR-103"))
        journal("after the main machine's")
