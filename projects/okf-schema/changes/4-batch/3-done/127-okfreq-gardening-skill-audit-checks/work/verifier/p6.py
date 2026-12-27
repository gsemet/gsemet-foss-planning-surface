"""The reworded sentence on a scope folder given as an absolute path outside the project."""

import re

from common import SCRATCH, config, marker, new, project, run, say, write

root = project("p6-project")
outside = SCRATCH / "p6-outside"
absent = SCRATCH / "p6-absent"
parent = new(root, "strs", "Keep notes")
ident = new(root, "swrs", "Keep a note", "--derives-from", parent)
write(outside / "a.py", marker("implements", ident) + marker("tests", ident))

for label, folder in (("existing folder", outside), ("absent folder", absent)):
    text = config(root).read_text(encoding="utf-8")
    entry = folder.as_posix()
    text, count = re.subn(
        r"(?ms)^scopes:.*?(?=^\S|\Z)",
        f"scopes:\n  default:\n    source_dirs: ['{entry}']\n    test_dirs: ['{entry}']\n",
        text,
    )
    assert count == 1, text
    config(root).write_text(text, encoding="utf-8", newline="\n")
    say("##", label)
    run(["trace", root / "requirements", "--json"])
    run(["update-coverage", root / "requirements"])
    needles = (folder.as_posix(), str(folder))
    holders = [
        p.relative_to(root).as_posix()
        for p in (root / "requirements/tiers").rglob("*.md")
        if any(n in p.read_text(encoding="utf-8") for n in needles)
    ]
    say("documents under tiers/ holding the folder:", holders)
