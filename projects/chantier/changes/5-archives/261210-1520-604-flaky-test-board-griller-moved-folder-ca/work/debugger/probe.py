"""Light probe of the two scenario flakes: no batch, no server, no write.
Run: <worktree>/.venv/Scripts/python.exe -B probe.py"""

import os
import time
from types import SimpleNamespace as NS

import chantier
from chantier.core import clock, leases
from chantier.core.records import Lease
from chantier.hub import autostart, watch_net

print("code under test:", chantier.__file__)

# 1. parallel, "a live lease is never named": `lease hold --minutes 1` with a 3 s minute
os.environ["CHANTIER_LEASE_TEST_MINUTE"] = "3"
time.sleep(1.9 - time.time() % 1)  # take the hold late in a second (stamps drop the fraction)
t = clock.now()
lease = Lease(n=1, taken=t, renewed=t, expires=t)
leases.hold(lease, 1)
left = clock.seconds_until(lease.expires)
print(f"hold: asked 3 s, really live {left:.1f} s")
time.sleep(left + 0.1)  # the time the next `next --epoch 1` process takes to reach the lease
print(f"after {left + 0.1:.1f} s: seconds left {clock.seconds_until(lease.expires):.1f} (<= 0: not confirmed)")


# 2. surface-board: the net's check lands after `order merged CR-102`, before CR-103's and CR-105's
def row(cr, n, at):
    url = f"https://github.com/acme/demo/pull/{n}"
    return {"cr": cr, "pr": url, "why": "merged", "merged_at": at,
            "merged_into": {"branch": "main", "cr": None}, "landed_with": None}


rows = [row("CR-102", 911, "2026-11-16T10:01:00Z"), row("CR-103", 912, "2026-11-16T10:01:30Z"),
        row("CR-105", 914, "2026-11-16T10:03:00Z")]
crs = [NS(id="CR-102", status="merged", no_pr=None), NS(id="CR-103", status="queued", no_pr=None),
       NS(id="CR-105", status="queued", no_pr=None)]
autostart.open_record = lambda repo: NS(crs=crs)
board = NS(recorded=lambda g: ({"host": "127.0.0.1", "port": 1}, "k"),
           prs=lambda *a: (200, {"ok": True, "data": {"batch": "batch-01", "rows": rows}}))
net = watch_net.Net()
net.ask(board, NS(git_dir=None), "demo", 0.0)
print("net lines held until the watcher's end block:")
for x in net.take():
    print(" ", x)
