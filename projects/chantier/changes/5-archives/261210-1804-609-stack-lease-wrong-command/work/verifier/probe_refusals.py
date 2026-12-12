"""Evidence 1 to 7: the stack's number on a CR's command."""

from world import PR, World

CASE_CMDS = lambda cr, n: [
    ("ship", cr, PR, "--lease", n),
    ("gate", cr, "unit", "--lease", n),
    ("note", cr, "gaps: x", "--lease", n),
]
DRIVER_CMDS = lambda cr, n: [
    ("round", cr, "--lease", n),
    ("handback", cr, "ready", "--no-gate", "scratch", "--lease", n),
    ("handback", cr, "blocked", "why", "--lease", n),
    ("phase", cr, "rebase", "--lease", n),
    ("push", cr, "--lease", n),
    ("lease", cr, "renew", "--lease", n),
    ("lease", cr, "hold", "--lease", n),
    ("msg", "steering", "note", "words", "--cr", cr, "--lease", n),
    ("release", "start", cr, "--lease", n),
    ("next", cr, "--lease", n),
]


def refusals(w, cr, n, cmds):
    w.show_state("before")
    before = w.state()
    for argv in cmds(cr, n):
        w.run(*argv)
    w.show_state("after")
    print("  UNCHANGED" if w.state() == before else "  *** CHANGED ***")


def stack_to(w, n):
    """Take the stack lease until its number is `n`, with real commands."""
    for i in range(n):
        if i:
            w.ok("agents", "set", "stack", "-", "--epoch", 1)
        out = w.ok("take", "stack", "--epoch", 1)
    for ln in out.splitlines():
        if ln.startswith("lease:"):
            print("  take stack prints: " + ln)


print("=== A (items 1, 4, 5, 6, 7): CR handed back, own lease 1; stack lease 2")
w = World("a")
one, two = w.open_stack()
w.hand_back(one, 1)
stack_to(w, 2)
w.leases()
refusals(w, one, 2, CASE_CMDS)
print("--- item 4 and the other Driver commands")
refusals(w, one, 2, DRIVER_CMDS)
print("--- item 7, handed-back CR")
w.run("access", "push", one, "--lease", 2)
w.run("access", one, "--lease", 2)
print("--- item 5, a number that is neither (9)")
before = w.state()
w.run("ship", one, PR, "--lease", 9)
w.run("gate", one, "unit", "--lease", 9)
w.run("note", one, "x", "--lease", 9)
w.run("round", one, "--lease", 9)
w.run("access", "push", one, "--lease", 9)
print("  UNCHANGED" if w.state() == before else "  *** CHANGED ***")
print("--- item 6, the form the refusal names (no --lease)")
w.run("ship", one, PR)
w.run("note", one, "gaps: from the stack driver")
w.run("gate", one, "unit")
w.leases()

print("\n=== B (item 2): CR handed back, own ended lease 1 = stack lease 1")
w = World("b")
one, two = w.open_stack()
w.hand_back(one, 1)
stack_to(w, 1)
w.leases()
refusals(w, one, 1, CASE_CMDS)
refusals(w, one, 1, DRIVER_CMDS)
w.run("access", one, "--lease", 1)

print("\n=== C (items 3, 5, 7): CR working with a live lease 1; stack lease 2")
w = World("c")
one, two = w.open_stack()
stack_to(w, 2)
w.leases()
refusals(w, one, 2, CASE_CMDS)
refusals(w, one, 2, DRIVER_CMDS)
print("--- item 7, working CR")
before = w.state()
w.run("access", "push", one, "--lease", 2)
w.run("access", one, "--lease", 2)
print("  UNCHANGED" if w.state() == before else "  *** CHANGED ***")
print("--- item 5, neither (9): claim lost; own number (1): accepted")
w.run("ship", one, PR, "--lease", 9)
w.run("gate", one, "unit", "--lease", 9)
w.run("note", one, "x", "--lease", 9)
w.run("note", one, "own number", "--lease", 1)
w.run("gate", one, "unit", "--lease", 1)
w.run("ship", one, PR, "--lease", 1)
w.run("round", one, "--lease", 1)
w.run("access", "push", one, "--lease", 1)
print("--- the stack's number on the stack's commands still works; verdict/log/handoff/wait take it")
w.run("lease", "stack", "renew", "--lease", 2)
w.run("log", one, "--lease", 2, lines=["lease"])
w.run("handoff", one, "--lease", 2, quiet=True)
w.run("next", "stack", "--lease", 2, quiet=True)
w.run("msg", "steering", "note", "words", "--cr", "stack", "--lease", 2)
w.leases()

print("\n=== D (item 3, autonomous): CR lease NOT CONFIRMED, stack lease 2 live")
w = World("d")
one, two = w.open_stack()
stack_to(w, 2)
import json

p = w.changes / "4-batch" / "batch.json"
data = json.loads(p.read_text("utf-8"))
c = next(x for x in data["crs"] if x["id"] == one)
c["lease"].update(taken="2026-01-01T00:00:00Z", renewed="2026-01-01T00:00:00Z", expires="2026-01-01T00:10:00Z")
p.write_text(json.dumps(data), encoding="utf-8")
w.leases()
refusals(w, one, 2, CASE_CMDS)

print("\n=== E: both numbers, CR lease not ended is not the both case; stack ENDED => claim lost")
w = World("e")
one, two = w.open_stack()
stack_to(w, 2)
w.ok("agents", "set", "stack", "-", "--epoch", 1)
w.leases()
w.run("ship", one, PR, "--lease", 2)
w.run("note", one, "x", "--lease", 2)
