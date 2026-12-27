"""C23: the installed skills give the purge procedure, refusals and recovery, offline."""

import re

from probe_common import SCRATCH, check, run, save, say

ROOT = SCRATCH / "c23-installed" / "skills"


def slug(title):
    kept = re.sub(r"[^\w\- ]", "", title.strip().lower())
    return kept.replace(" ", "-")


def prose(text):
    return re.sub(r"(?ms)^```.*?^```\s*$", "", text)


files = sorted(ROOT.rglob("*.md"))
say(f"installed markdown files: {len(files)}")
links = broken = 0
outside = []
for file in files:
    text = prose(file.read_text(encoding="utf-8"))
    for target in re.findall(r"\]\(([^)\s]+)\)", text):
        if "://" in target or target.startswith("mailto:"):
            continue
        links += 1
        path, _, anchor = target.partition("#")
        there = (file.parent / path).resolve() if path else file.resolve()
        name = file.relative_to(ROOT).as_posix()
        if not there.exists() or not there.is_relative_to(ROOT.resolve()):
            broken += 1
            say(f"  unresolved: {name}: {target}")
        elif anchor and there.suffix == ".md":
            heads = re.findall(r"(?m)^#+ (.+)$", prose(there.read_text(encoding="utf-8")))
            if anchor not in {slug(head) for head in heads}:
                broken += 1
                say(f"  no heading: {name}: {target}")
    for line in text.splitlines():
        if re.search(r"\]\([^)]*(docs|src)/|(?<![\w/])(docs/source|src/okf_schema)", line):
            outside.append(f"{file.relative_to(ROOT).as_posix()}: {line.strip()}")
say(f"relative links checked: {links}")
for line in outside:
    say(f"  names docs/ or src/: {line}")
check("every relative link of the installed skills resolves inside them", broken == 0)
check("no installed skill file links or points to docs/ or src/ of this tool", not outside)

operations = (ROOT / "okfreq" / "references" / "operations.md").read_text(encoding="utf-8")
section = re.search(r"(?ms)^## Purge retired requirements\n.*?(?=^## )", operations)
check("operations.md has the section Purge retired requirements", section is not None)
body = section.group(0)
say(f"section: {len(body.splitlines())} lines")
say(body)
check("the section has no relative or web link", not re.search(r"\]\(|https?://", body))
for label, needle in [
    ("preview command", "okfreq purge --path ."),
    ("confirmation", "--yes"),
    ("what blocks", "**What blocks.**"),
    ("refusal table", "**Refused**"),
    ("recovery", "**Recovery.**"),
    ("restore line", "Restore FILE from COPY"),
    ("killed process", "A process killed from outside"),
    ("archived kept", "`archived` requirements are not purged"),
]:
    check(f"procedure holds: {label}", needle in body)

for message in [
    "cannot purge ID (now NEW): cited by",
    "cannot purge ID (now NEW): markers in",
    "unknown scope:",
    "but superseded_by names no requirement",
    "supersession cycle",
    "already exists; choose another name.",
    "leaves the project; it is not changed.",
]:
    check(f"refusal listed: {message}", message in body)

skill = (ROOT / "okfreq" / "SKILL.md").read_text(encoding="utf-8")
check("okfreq/SKILL.md routes to the procedure",
      "(references/operations.md#purge-retired-requirements)" in skill)
run(ROOT.parent, "purge", "--help")
save("c23-skills.log")

