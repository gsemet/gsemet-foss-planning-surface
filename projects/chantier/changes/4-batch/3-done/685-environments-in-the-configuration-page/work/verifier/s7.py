# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""C1: no planning surface, no section; a client's `environments` change is refused and no root
file appears."""

import sys
from pathlib import Path

import lib
from lib import board, headings, wait

url = sys.argv[1]
repo = Path(__file__).resolve().parent.parent / "scratch" / "p" / "plain"

CALL = """async ([op, args]) => { const r = await fetch('api/v1/call/' + op, {method: 'POST',
  headers: {'Content-Type': 'application/json'}, body: JSON.stringify(args)});
  return [r.status, await r.json()]; }"""

with board(url, "p", height=2500, project="plain") as page:
    wait(page)
    print("headings:", headings(page))
    print(".envs sections:", page.locator(".envs").count(), "| Settings:", page.locator("#cfg-settings").count())
    status, got = page.evaluate(CALL, ["config.get", {"project": "plain"}])
    print("config.get", status, "surface:", got["data"]["surface"])
    for dry in (True, False):
        status, got = page.evaluate(CALL, ["config.put", {"project": "plain", "dry_run": dry,
            "changes": [{"key": "environments", "value": [{"name": "Desk", "slots": 1}]}]}])
        print("config.put dry_run", dry, "->", status, str(got.get("error"))[:200])
print("root files:", sorted(p.name for p in repo.glob("chantier.y*ml")))
