"""Every quoted card home of docs/protective-rules.md found, word for word, in the card it names.

Run: python homes.py <repository folder>
"""

import re
import sys
from pathlib import Path

ROOT = Path(sys.argv[1])
REFS = ROOT / "skills/chantier/references"


def words(text: str) -> str:
    return " ".join(text.split())


checked, gone = 0, []
for line in (ROOT / "docs/protective-rules.md").read_text("utf-8").splitlines():
    cells = line.split(" | ")
    if not line.startswith("| ") or len(cells) < 4 or cells[0] == "| id":
        continue
    for name, quote in re.findall(r'`([\w./-]+\.md)`[^"`;|]{0,60}?"([^"]+)"', cells[-1]):
        card = next((p for p in (REFS / name, ROOT / name, ROOT / "skills" / name) if p.is_file()), None)
        if card is None:
            continue
        checked += 1
        if words(quote) not in words(card.read_text("utf-8")):
            gone.append(f"{cells[0][2:]}: {name} \"{quote}\"")
    if cells[0] == "| R5":
        print("R5 homes:", re.findall(r'`([\w./-]+\.md)` "([^"]+)"', cells[-1]))
print(f"quoted homes checked: {checked}; not found: {len(gone)}")
for g in gone:
    print("  ", g)
