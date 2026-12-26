"""Verifier probe (C2, C6, C7, C8): read-only checks of the shipped files, head against base.

`python probe_static.py <head checkout> <base checkout>`
"""

import json
import re
import sys
from pathlib import Path

head, base = (Path(a) / "skills/chantier" for a in sys.argv[1:3])


def read(p: Path) -> str:
    return p.read_text(encoding="utf-8").replace("\r\n", "\n")


refs = head / "references"
topics = json.loads(read(refs / "topics.json"))["topics"]

print("== C2: files holding the pipeline-job rule")
needle = "name a pipeline job as the long gate: run no `gate`"
print([p.relative_to(head).as_posix() for p in head.rglob("*.md") if needle in read(p)])
old = read(base / "references/topics/ci-beside-gate.md").split("\n")[2]
new = next(x for x in read(refs / "topics/ci.md").split("\n") if needle in x)
print("moved bullet differs only by the pointer:", old.replace("read CI (`help ci`)", "read CI as this page says") == new)
for name in ("ci-beside-gate.md", "ci-beside-gate-t3code.md"):
    was = read(base / "references/topics" / name).split("\n")
    print(name, "equals base minus that bullet:", read(refs / "topics" / name).split("\n") == was[:2] + was[3:])
print("ci-no-check.md unchanged:", read(refs / "topics/ci-no-check.md") == read(base / "references/topics/ci-no-check.md"))

print("== C6: the template")


def block(text: str) -> str:
    return re.search(r"^```markdown\n.*?^```$", text, re.M | re.S)[0]


was = read(base / "references/pr-template.md")
body = read(refs / "topics/pr-template-body.md")
now = read(refs / "pr-template.md")
print("markdown block identical:", block(was) == block(body), "bytes", len(block(body).encode()))


def section(text: str, title: str) -> str:
    return text.split(f"## {title}\n", 1)[1].split("\n## ", 1)[0].strip()


print("The rules unchanged:", section(was, "The rules") == section(now, "The rules"))
print("The template section word for word:", was[was.index("## The template") : was.index("## A customised")].strip() == body.strip())
print("headings left in pr-template.md:", re.findall(r"^## .*$", now, re.M))
print("pr-audit.md unchanged:", read(refs / "pr-audit.md") == read(base / "references/pr-audit.md"))

print("== C7: the card's list")
card = read(refs / "cr-driver.md")
last = card.rstrip("\n").split("\n")[-1]
rules = card[: card.index(last)]
listed = re.findall(r"`([a-z-]+)` \(", last)
was_last = read(base / "references/cr-driver.md").rstrip("\n").split("\n")[-1]
was_listed = [n for n in re.findall(r"`([a-z-]+)` \(", was_last)]
print("base list", len(was_listed), "bytes", len(was_last.encode()))
print("head list", listed, "bytes", len(last.encode()))
path = read(refs / "topics/cr-path.md")
cli = head / "scripts/cli/src/chantier"


def naming(text: str, name: str) -> list[str]:
    found = re.findall(rf"[^.;\n]*help [^)\n.;]*(?<![a-z-]){re.escape(name)}(?![a-z-])[^.;\n]*", text)
    return [x.strip()[-110:] for x in found[:1]]


for name in [n for n in was_listed if n not in listed]:
    in_cli = [
        f"{p.relative_to(cli).as_posix()}:{i}"
        for p in cli.rglob("*.py")
        for i, ln in enumerate(read(p).split("\n"), 1)
        if re.search(rf"help {re.escape(name)}(?![a-z-])", ln)
    ]
    print(f"-- {name}: card={naming(rules, name)}\n     cr-path={naming(path, name)}\n     cli={in_cli[:4]}")
    print(f"     roles keep cr-driver: {'cr-driver' in topics[name]['roles']}")

print("== C8: help pointers")
words: list[tuple[str, str]] = []
files = [*refs.rglob("*.md"), *cli.rglob("*.py")]
for p in files:
    text = read(p)
    for m in re.finditer(r"(?:CHANTIER help|chantier help|`help) ((?:[a-z][a-z0-9-]*)(?: [a-z][a-z0-9-]*)*)", text):
        words += [(w, p.relative_to(head).as_posix()) for w in m[1].split()]
    for line in text.split("\n"):
        if "Rare cases" in line or "help <topic>" in line:
            words += [(w, p.name) for w in re.findall(r"`(?:help )?([a-z][a-z0-9-]*-[a-z0-9-]+)`", line)]
print("pointers read:", len(words))
print("not a topic:", sorted({(w, f) for w, f in words if w not in topics}))


def readings(entry: dict) -> list[str]:
    out: list[str] = []
    for r in entry["readings"]:
        out += [r] if isinstance(r, str) else list(r.values())
    return out


used = {r.split("#")[0] for e in topics.values() for r in readings(e)}
print("topic files with no topic:", sorted(f"topics/{p.name}" for p in (refs / "topics").glob("*.md") if f"topics/{p.name}" not in used))
print("readings with no file:", sorted(r for r in used if not (refs / r).is_file()))
for n in ("ci", "ci-beside-gate", "ci-no-check", "pr-template", "pr-template-body", "own-pr-template"):
    print(n, json.dumps(topics[n]))
