"""The same version with a changed build: a key added to the defaults file, then more than one
build check waited for: no finding and a write accepted.   same.py <checkout> <surface>"""

import sys
import time
from pathlib import Path

sys.dont_write_bytecode = True
import common  # noqa: E402

checkout, surface = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
defaults = checkout / "config" / "chantier.defaults.yml"
text = defaults.read_bytes()
defaults.write_bytes(text + b"\nprobe_added_key: true\n")
print("added to config/chantier.defaults.yml: probe_added_key: true")
MOVE = {"project": "shop-api", "to": "P4", "items": ["typo-confirmation-email"]}
try:
    time.sleep(75)
    held = common.record(surface)["server"]
    print("75 s later: board PID", held["pid"], "version", held["version"], "| newer:", common.newer(surface))
    print("write (move to P4):", common.said(common.call(surface, "backlog.move", MOVE))[:60])
    print("write (move back):", common.said(common.call(surface, "backlog.move", {**MOVE, "to": "inbox"}))[:60])
    print("config.get:", common.call(surface, "config.get", {"project": "shop-api"})[0])
finally:
    defaults.write_bytes(text)
    print("defaults file written back")
