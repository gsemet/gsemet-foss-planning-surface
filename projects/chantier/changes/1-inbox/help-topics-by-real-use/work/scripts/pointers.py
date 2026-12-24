"""Who names each topic: a line of the CLI's source, a card, a host row, a skill, another page.

    python pointers.py <chantier worktree> <out.json>

A pointer is read as `tests/test_help_pages.py` reads one: `help <name>` in backticks, the
backticked names of the comma list that follows it, and a card's "Rare cases" list.
"""
import json
import re
import sys
from pathlib import Path

root, out = Path(sys.argv[1]), sys.argv[2]
SK = root / "skills" / "chantier"
R = SK / "references"
SRC = SK / "scripts" / "cli" / "src" / "chantier"
T = json.loads((R / "topics.json").read_text(encoding="utf-8"))["topics"]
POINTER = re.compile(r"(?:`|\$CHANTIER )help +([a-z][a-z0-9-]*)`?((?:, `[a-z][a-z0-9-]*`)*)")
RARE = re.compile(r"`\$CHANTIER help <topic>`:(.*)")


def names(text):
    found = set()
    for m in POINTER.finditer(text):
        found |= {m[1], *re.findall(r"`([a-z][a-z0-9-]*)`", m[2])}
    for m in RARE.finditer(text):
        rest = m[1]
        while (inner := re.sub(r"\([^()]*\)", " ", rest)) != rest:
            rest = inner
        found |= set(re.findall(r"`([a-z][a-z0-9-]*)`", rest))
    return found & set(T)


by = {t: {"cli": [], "cards": [], "hosts": [], "skills": [], "topics": []} for t in T}
for f in SRC.rglob("*.py"):
    rel = f.relative_to(SRC).as_posix()
    for n, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
        for w in re.findall(r"\bhelp ([a-z][a-z0-9-]*)", line) + re.findall(r'TOPIC = "([a-z-]+)"', line):
            if w in T and not re.search(r"help=", line):
                by[w]["cli"].append(f"{rel}:{n}")
for f in R.rglob("*.md"):
    rel = f.relative_to(R).as_posix()
    kind = "topics" if rel.startswith("topics/") else "hosts" if rel.startswith(("hosts/", "forges/")) else "cards"
    for t in names(f.read_text(encoding="utf-8")):
        if rel != f"topics/{t}.md":
            by[t][kind].append(rel)
for f in R.rglob("hosts/*.json"):
    for t in names(f.read_text(encoding="utf-8")):
        by[t]["hosts"].append(f.relative_to(R).as_posix())
for f in root.glob("skills/*/SKILL.md"):
    for t in names(f.read_text(encoding="utf-8")):
        by[t]["skills"].append(f.parent.name)
json.dump(by, open(out, "w", encoding="utf-8"), indent=1)
print("topics named by", {k: sum(1 for t in T if by[t][k]) for k in ("cli", "cards", "hosts", "skills", "topics")})
page = sorted(t for t in T if not any(by[t][k] for k in ("cli", "cards", "hosts", "skills")) and by[t]["topics"])
print("by another page only", len(page), page)
print("by nothing", sorted(t for t in T if not any(by[t].values())))
