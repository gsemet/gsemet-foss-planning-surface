"""The PR Summary's two "before" faults, on the base's CLI (232d91e5, exported under scratch/z)."""

import os
import subprocess
import time

import world
from world import PR, SCRATCH, World, env

BASE_SRC = str(SCRATCH / "z" / "skills" / "chantier" / "scripts" / "cli" / "src")
os.environ["PYTHONPATH"] = BASE_SRC  # carried to every child by world.env()

where = subprocess.run(
    ["uv", "run", "--no-sync", "--project", str(world.WT), "python", "-c", "import chantier; print(chantier.__file__)"],
    env=env(), capture_output=True, text=True,
).stdout.strip()
print("base CLI loaded from scratch/z:", os.path.normcase(where).startswith(os.path.normcase(BASE_SRC)))

SHORT = {"CHANTIER_LEASE_TEST_TTL": "2"}
TAKE = ("take", "stack", "--epoch", 1)

print("\n=== fault 1: handed-back CR (own lease 1), live stack lease 2: ship with the stack's number")
w = World("m")
one, two = w.open_stack()
w.hand_back(one, 1)
w.run(*TAKE, quiet=True)
w.run("agents", "set", "stack", "-", "--epoch", 1, quiet=True)
w.run(*TAKE, quiet=True)
w.run("ship", one, PR, "--lease", 2)

print("\n=== fault 2: stack agent recorded, lease not confirmed: the advised --reclaim is refused")
w = World("n")
one, two = w.open_stack()
w.hand_back(one, 1)
w.run(*TAKE, extra=SHORT, quiet=True)
w.run("agents", "set", "stack", "agent-s", "--epoch", 1)
time.sleep(4)
w.run("lease", "stack")
w.run("next", "--epoch", 1)
w.run("stack", one, two)
w.run(*TAKE)
w.run(*TAKE, "--reclaim")

print("\n=== fault 2b: not confirmed, no stack agent: take stack needed --reclaim")
w.run("agents", "set", "stack", "-", "--epoch", 1)
w.run("lease", "stack")
w.run(*TAKE, lines=["lease:", "reclaim"])
