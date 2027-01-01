"""Correct the commit and PR items of the Unreleased lines and add the version heading. Usage: <CHANGELOG>."""

import re
import sys
from pathlib import Path

# change request -> (commit to name, or None to keep; pull request)
FIXES = {
    "733": ("066a264f0", "906"),
    "693": ("e9cea7d4f", "832"),
    "684": ("98d52a9f2", "819"),
    "668": ("9b233b07a", None),
    "661": ("2fe7f5d46", None),
    "666": ("ae0f09d9e", None),
    "665": ("2c71f88b9", None),
    "656": ("c65c2bebd", None),
    "655": ("4ef3610c0", None),
    "651": ("e2099325d", None),
    "652": ("572676284", None),
    "653": ("5dc592915", None),
    "663": ("f2fe0bfdf", None),
    "667": ("1a2297ed3", None),
}
MISSING = {"752": "912", "749": "905", "746": "901", "732": "891", "737": "890", "728": "874", "725": "873",
           "710": "848", "707": "849", "705": "847", "704": "845", "685": "813", "708": "850", "712": "854",
           "709": "871"}

path = Path(sys.argv[1])
text = path.read_bytes().decode("utf-8")
newline = "\r\n" if "\r\n" in text else "\n"
head, rest = text.split("## Unreleased", 1)
body, tail = re.split(r"(?=^## \d)", rest, maxsplit=1, flags=re.M)
out = []
for line in body.split(newline):
    start = line.rfind("(")
    group = line[start:]
    cr = re.search(r"CR-(\d+)", group)
    if line.startswith("- ") and cr:
        number = cr[1]
        commit, pull = FIXES.get(number, (None, None))
        if number == "651" and "dragging the start or end" not in line:
            commit = None
        if commit:
            group = re.sub(r"commit [0-9a-f]+", f"commit {commit}", group)
        pull = pull or MISSING.get(number)
        if pull and "PR #" in group:
            group = re.sub(r"PR #\d+", f"PR #{pull}", group)
        elif pull:
            group = group[:-1] + f", PR #{pull})"
        line = line[:start] + group
    out.append(line)
body = newline.join(out)
path.write_bytes((head + "## Unreleased" + newline * 2 + "## 1.19.0 - 2026-12-31" + body + tail).encode("utf-8"))
