"""--html-single with a (?i) id_pattern on a StRS that has main paths, base fde135f and head."""

import re

from common import *  # noqa: F403

base = SCRATCH / "base-fde135f"

root = project("p8")
strs = new(root, "strs", "Keep notes")
swrs = new(root, "swrs", "Keep a note", "--derives-from", strs)
edit(
    doc(root, strs),
    "### Preserved stakeholder intent",
    "### Main paths\n\n#### Path S1: Keep a note\n\n- Cockburn-style step:\n\n"
    f"  - {swrs} (nominal): the user keeps a note\n\n### Preserved stakeholder intent",
)

plain = config(root).read_text(encoding="utf-8")
flagged, count = re.subn(
    r"(?m)^(\s*)id_pattern:.*$",
    lambda m: f"{m[1]}id_pattern: '(?i)^[a-z][a-z0-9_-]*$'",
    plain,
)
assert count == 1
for label, text in (("plain pattern", plain), ("(?i) pattern", flagged)):
    config(root).write_text(text, encoding="utf-8", newline="\n")
    for who, tree in (("base", base), ("head", None)):
        html = SCRATCH / "p8.html"
        code, out = run(
            ["generate-report", root / "requirements", "--html-single", html], quiet=True, base=tree
        )
        lines = [line for line in out.strip().splitlines() if line.strip()]
        tail = lines[-1]
        if "Traceback" in out:
            tail = "Traceback: " + tail
        say(f"{label} | {who} | exit {code}: {tail[:200]}")
        html.unlink(missing_ok=True)
