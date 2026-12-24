"""Who names each topic: the CLI's source, a card, a host row, a skill, another topic.

    python pointers.py <chantier worktree> <out.json>
"""
import glob
import json
import os
import re
import sys

root, out = sys.argv[1], sys.argv[2]
SK = os.path.join(root, "skills", "chantier")
R = os.path.join(SK, "references")
T = json.load(open(os.path.join(R, "topics.json"), encoding="utf-8"))["topics"]
CALL = re.compile(r"\bhelp ((?:[a-z][a-z0-9-]+)(?:[ ,/]+(?:and )?`?(?:help )?[a-z][a-z0-9-]+)*)")
TICK = re.compile(r"`(?:help )?([a-z][a-z0-9-]+)`")


def names(text, ticks=False):
    found = set()
    for m in re.finditer(r"\bhelp ([a-z][a-z0-9-]+(?: [a-z][a-z0-9-]+)*)", text):
        for w in m[1].split(" "):
            if w not in T:
                break
            found.add(w)
    if ticks:
        found |= {w for w in TICK.findall(text) if w in T}
    return found


by = {t: {"cli": [], "cards": [], "hosts": [], "skills": [], "topics": [], "files": [], "docs": []} for t in T}
for f in glob.glob(os.path.join(SK, "scripts", "cli", "src", "chantier", "**", "*.py"), recursive=True):
    rel = os.path.relpath(f, os.path.join(SK, "scripts", "cli", "src", "chantier")).replace("\\", "/")
    for n, line in enumerate(open(f, encoding="utf-8"), 1):
        for t in names(line):
            by[t]["cli"].append(f"{rel}:{n}")
        m = re.search(r'TOPIC = "([a-z-]+)"', line)
        if m and m[1] in T:
            by[m[1]]["cli"].append(f"{rel}:{n}")
for f in glob.glob(os.path.join(R, "**", "*.md"), recursive=True):
    rel = os.path.relpath(f, R).replace("\\", "/")
    text = open(f, encoding="utf-8").read()
    rare = "\n".join(x for x in text.splitlines() if re.match(r"Rare( cases)?\b", x))
    kind = "topics" if rel.startswith("topics/") else "hosts" if rel.startswith(("hosts/", "forges/")) else "cards"
    for t in names(text) | names(rare, True):
        by[t][kind].append(rel)
    for t in T:  # a page that links another page's file
        if re.search(rf"\b(?:topics/)?{re.escape(t)}\.md\b", text) and rel != f"topics/{t}.md":
            by[t]["files"].append(rel)
for f in glob.glob(os.path.join(root, "skills", "*", "SKILL.md")):
    for t in names(open(f, encoding="utf-8").read(), True):
        by[t]["skills"].append(os.path.basename(os.path.dirname(f)))
json.dump(by, open(out, "w", encoding="utf-8"), indent=1)
own = {t: {r for r in T[t]["readings"] if isinstance(r, str)} for t in T}
c = {k: sum(1 for t in T if by[t][k]) for k in ("cli", "cards", "hosts", "skills", "topics")}
print("topics named by", c)
print("by nothing but another topic", sorted(t for t in T if not any(by[t][k] for k in ("cli", "cards", "hosts", "skills")) and by[t]["topics"]))
print("by nothing", sorted(t for t in T if not any(by[t][k] for k in ("cli", "cards", "hosts", "skills", "topics"))))
