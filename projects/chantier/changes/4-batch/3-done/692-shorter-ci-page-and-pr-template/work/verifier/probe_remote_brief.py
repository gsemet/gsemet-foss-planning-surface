"""Verifier probe: the brief the Board sends a machine elsewhere (the call's environment and its
reply channel stood in, as the Board does for a remote call), Driver then Coder."""

from typing import Any

from chantier.cli import main
from chantier.core import observation

for role, extra in (("cr-driver", ("--lease", "1")), ("coder", ())):
    sent: dict[str, Any] = {}
    observation.environment = lambda: "Mac"
    observation.give = sent.__setitem__
    try:
        code = main(["brief", role, "CR-101", *extra, "--batch", "batch-01"])
    except SystemExit as e:
        code = e.code
    text = sent.get("brief", {}).get("text", "").split("\n")
    found = [x for x in text if x.startswith(("template:", "elsewhere:")) or "help remote-driver" in x]
    print(f"brief {role} sent to Mac: exit={code} lines={len(text)} facts={'=== facts' in text} -> {found}")
