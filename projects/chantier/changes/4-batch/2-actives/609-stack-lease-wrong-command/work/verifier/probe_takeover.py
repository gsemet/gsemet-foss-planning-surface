"""Evidence 8 to 10, and the rest of the PR body's claims (handback ready, release steps)."""

import json
import time

from world import PR, World

SHORT = {"CHANTIER_LEASE_TEST_TTL": "2"}  # the CLI's own seam: the lease runs out after 2 s
TAKE = ("take", "stack", "--epoch", 1)


def tail(w, n=3, kinds=("reclaim", "stack-take", "take", "agent", "lease", "lease-late")):
    for e in [e for e in w.events() if e["kind"] in kinds][-n:]:
        e.pop("batch", None)
        print("  event: " + json.dumps(e))


print("=== F (item 8, live): a LIVE stack lease, no stack agent: take stack is refused as today")
w = World("f")
one, two = w.open_stack()
w.run(*TAKE, quiet=True)
before = w.state()
w.run(*TAKE)
w.run(*TAKE, "--note", "x")
print("  UNCHANGED" if w.state() == before else "  *** CHANGED ***")
w.leases()

print("\n=== G (item 8): NOT CONFIRMED stack lease, no stack agent: take stack with no --reclaim")
w = World("g")
one, two = w.open_stack()
w.run(*TAKE, extra=SHORT, quiet=True)
time.sleep(4)
w.run("lease", "stack")
w.leases()
w.run(*TAKE, lines=["lease:"])
w.leases()
tail(w, 3)
print("--- the old driver's number now: claim lost")
w.run("lease", "stack", "renew", "--lease", 1)

print("\n=== H (item 9): NOT CONFIRMED, agents set stack - ends it, take stack follows")
w = World("h")
one, two = w.open_stack()
w.run(*TAKE, extra=SHORT, quiet=True)
time.sleep(4)
w.run("lease", "stack")
w.run("agents", "set", "stack", "-", "--epoch", 1)
w.run("lease", "stack")
w.leases()
w.run(*TAKE, lines=["lease:"])
w.leases()
tail(w, 4)
print("--- a LIVE one is ended by `-` too (as before)")
w.run("agents", "set", "stack", "-", "--epoch", 1)
w.run("lease", "stack")
print("--- a CR's NOT CONFIRMED lease keeps today's rule: `agents set <cr> -` leaves it")
p = w.changes / "4-batch" / "batch.json"
data = json.loads(p.read_text("utf-8"))
c = next(x for x in data["crs"] if x["id"] == one)
c["lease"].update(taken="2026-01-01T00:00:00Z", renewed="2026-01-01T00:00:00Z", expires="2026-01-01T00:10:00Z")
p.write_text(json.dumps(data), encoding="utf-8")
w.run("agents", "set", one, "-", "--epoch", 1)
w.run("lease", one)
w.run("take", one, "--note", "resume: x", "--epoch", 1)

print("\n=== I (item 10): stack agent recorded, lease NOT CONFIRMED")
w = World("i")
one, two = w.open_stack()
w.hand_back(one, 1)
w.run(*TAKE, extra=SHORT, quiet=True)
w.run("agents", "set", "stack", "agent-s", "--epoch", 1)
time.sleep(4)
w.run("lease", "stack")
before = w.state()
code, out, err = w.run("next", "--epoch", 1)
w.run("stack", one, two)
w.run("forge-stack", "create")
w.run("forge-stack", "rebuild")
w.run(*TAKE)
w.run(*TAKE, "--reclaim")
code, out, err = w.run("status", quiet=True)
print("  status lines naming stack lease or reclaim:")
for ln in out.splitlines():
    if "reclaim" in ln or "stack:" in ln:
        print("  | " + ln)
print("  UNCHANGED" if w.state() == before else "  (state changed by next/status heartbeat or a command)")
w.leases()
print("--- follow the advised route")
w.run("agents", "set", "stack", "-", "--epoch", 1)
w.run(*TAKE, lines=["lease:"])
w.leases()
tail(w, 4)

print("\n=== J: stack agent recorded, lease LIVE: --reclaim still only on the user's word")
w = World("j")
one, two = w.open_stack()
w.run(*TAKE, quiet=True)
w.run("agents", "set", "stack", "agent-s", "--epoch", 1)
w.run("next", "--epoch", 1)
w.run("stack", one, two)
w.run("forge-stack", "create")
w.run(*TAKE)

print("\n=== K: handback ready with the stack's number; own number = stack's number while live")
w = World("k")
one, two = w.open_stack()
w.run(*TAKE, quiet=True)
print("--- own live lease 1 and stack lease 1: the CR's own number is accepted as today")
w.run("note", one, "own and stack both 1", "--lease", 1)
w.run("gate", one, "unit", "--lease", 1, lines=["pass", "refused", "error"])
w.run("round", one, "--lease", 1, lines=["round 1"])
w.run("agents", "set", "stack", "-", "--epoch", 1, quiet=True)
w.run(*TAKE, quiet=True)
before = w.state()
w.run("handback", one, "ready", PR, "--no-gate", "scratch", "--lease", 2)
print("  UNCHANGED" if w.state() == before else "  *** CHANGED ***")

print("\n=== L: release steps given the stack's number")
w = World("l")
from pathlib import Path

folders = []
for title in ("Aa", "Release x"):
    out = w.ok("file", title)
    folder = w.repo / out.splitlines()[0].removeprefix("filed ").split(";")[0]
    (folder / "03-change-spec.md").write_text(f"# {title}\n\nDo it.\n", encoding="utf-8")
    folders.append(folder)
w.run("open", *folders, "--mode", "stack", "--default-branch", "main", "--release", 2, quiet=True)
w.ok("foreman", "set", "local_foreman_t", "--epoch", 1)
one, rel = [c["id"] for c in w.record()["crs"]]
w.batch = w.record()["id"]
w.run("take", one, "--epoch", 1, quiet=True)
c = w.cr(one)
w.git("worktree", "add", "-q", "-b", c["branch"], c["worktree"], "HEAD")
w.hand_back(one, 1)
code, out, err = w.run("take", rel, "--epoch", 1, quiet=True)
if code == 0:
    w.run(*TAKE, quiet=True)
    w.run("agents", "set", "stack", "-", "--epoch", 1, quiet=True)
    w.run(*TAKE, quiet=True)
    w.leases()
    before = w.state()
    w.run("release", "start", rel, "--lease", 2)
    w.run("release", "go", rel, "--note", "x", "--lease", 2)
    w.run("release", "published", rel, "--note", "x", "--lease", 2)
    print("  UNCHANGED" if w.state() == before else "  *** CHANGED ***")
else:
    print("  " + out + err)
