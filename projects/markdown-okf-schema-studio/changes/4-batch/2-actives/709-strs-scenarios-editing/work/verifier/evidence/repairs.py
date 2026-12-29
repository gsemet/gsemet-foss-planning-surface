"""For each spec section 3 location (base file, line): markers of that test on base and at head."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).parent
LOCATIONS = {
    "core/protocol/pageToHost": [219, 237, 276, 438],
    "core/mapping/insertion": [98, 114],
    "core/paste/htmlToMarkdown.holes": [12, 19, 27, 39],
    "session/blockReq": [52, 349],
    "session/paletteReq": [74],
    "page/paletteReq": [41],
    "page/runtimeBlockEditor": [970, 1295],
    "page/modules/editActions": [644, 906, 1105, 1148],
    "page/modules/inlineCodeAction": [229, 270],
    "page/modules/slashMenu": [681],
    "page/modules/textEditing": [136],
}
MARK = re.compile(r"@tests_req SwRS-MDOKFSTUDIO-EDIT-(\S+)")
TITLE = re.compile(r"""^\s*(?:test|it)\(\s*(["'`])(.*?)\1""")


def find(tree, name):
    for suffix in (".test.ts", ".requirements.test.ts", ".ts"):
        path = ROOT / tree / "test" / (name + suffix)
        if path.exists():
            return path
    return None


def tests(path):
    """(title, line, markers) of every test; markers are those of the comment block above or inside."""
    out, pending = [], []
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        found = MARK.search(line)
        if found:
            pending.append(found.group(1))
        title = TITLE.match(line)
        if title:
            out.append((title.group(2), number, pending))
            pending = []
    return out


for name, lines in LOCATIONS.items():
    base, head = find("base", name), find("head", name)
    if not base:
        print("NO BASE FILE", name)
        continue
    before = tests(base)
    after = {}
    for path in (ROOT / "head" / "test").rglob("*.test.ts"):
        for title, number, marks in tests(path):
            after.setdefault(title, []).append((path.relative_to(ROOT / "head" / "test").as_posix(), number, marks))
    for wanted in lines:
        raw = base.read_text(encoding="utf-8").splitlines()[wanted - 1].strip()
        owner = next((t for t in before if t[1] >= wanted), None)
        if "@tests_req" not in raw and (owner is None or owner[1] - wanted > 8):
            owner = next((t for t in reversed(before) if t[1] <= wanted), None)
        print(f"== {name}:{wanted}  base line: {raw[:110]}")
        if not owner:
            continue
        print(f"   base  [{owner[1]}] {owner[0][:90]} :: {owner[2]}")
        for where in after.get(owner[0], []) or [("(title gone)", 0, [])]:
            print(f"   head  {where[0]}:{where[1]} :: {where[2]}")


print("\n######## by marked set")
ROWS = {
    "core/protocol/pageToHost": [(219, ["020#S4", "042#S10"]), (237, ["042#S9"]), (276, ["112#S3"]), (438, ["042#S4", "042#S5"])],
    "session/blockReq": [(52, ["034#S6"]), (349, ["035#S1"])],
    "session/paletteReq": [(74, ["108#S4"])],
    "page/runtimeBlockEditor": [(970, ["123#S3"]), (1295, ["039#S3"])],
    "page/modules/editActions": [(644, ["093#S3"]), (906, ["129#S6", "129#S7"]), (1105, ["129#S7"]), (1148, ["104#S7"])],
}
for name, rows in ROWS.items():
    before = tests(find("base", name))
    for wanted, marks in rows:
        hits = [t for t in before if set(marks) <= set(t[2])]
        hits.sort(key=lambda t: abs(t[1] - wanted))
        print(f"== {name}:{wanted} {marks}")
        for title, number, markers in hits[:2]:
            print(f"   base [{number}] {title[:100]} :: {markers}")
            for path in (ROOT / "head" / "test").rglob("*.test.ts"):
                for t2, n2, m2 in tests(path):
                    if t2 == title and path.stem.split('.')[0] == name.split('/')[-1]:
                        print(f"   head {path.name}:{n2} :: {m2}")
