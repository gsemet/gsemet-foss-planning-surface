"""C22: the guideline, the skills and the files of section 8 hold no stale text."""

import re

from probe_common import TREE, check, save, say

SECTION_8 = [
    "docs/source/reference/okfreq-cli.md",
    "docs/source/reference/okfreq-configuration.md",
    "docs/source/reference/okfreq-frontmatter.md",
    "docs/source/explanation/okfreq-choices.md",
    "docs/source/how-to/okfreq-build-requirement-base.md",
    "docs/source/explanation/project-feature-coverage.md",
    "docs/spec/okf-rec.md",
    "docs/source/specifications/okf-rec.md",
    "README.md",
]
GUIDELINE = "src/okf_schema/data/requirements/guidelines/requirements.guidelines.md"
files = [GUIDELINE, "requirements/guidelines/requirements.guidelines.md",
         "examples/okfreq-examples/requirements/guidelines/requirements.guidelines.md",
         *sorted(p.relative_to(TREE).as_posix() for p in (TREE / "skills").glob("okfreq*/**/*.md")),
         *SECTION_8]

# Phrases that would say "never deleted" or "only retire deletes".
STALE = re.compile(
    r"never (by )?delet|never (be )?removed|only .{0,40}delet|kept for (history|good)"
    r"|keeps? (its|their) files?|delet\w* .{0,30}without .{0,10}retire|for good",
    re.I,
)

say(f"files searched: {len(files)}")
say(f"pattern: {STALE.pattern}")
hits = []
for name in files:
    for number, line in enumerate((TREE / name).read_text(encoding="utf-8").splitlines(), 1):
        for match in STALE.finditer(line):
            hits.append(f"{name}:{number}: {line.strip()[:230]}")
            break
for hit in hits:
    say("  " + hit)
say("(each hit is read by hand in verify.md)")

for name in [GUIDELINE, "docs/source/reference/okfreq-cli.md", "skills/okfreq/references/operations.md"]:
    text = (TREE / name).read_text(encoding="utf-8")
    flat = " ".join(text.split())
    for command in ("okfreq retire", "okfreq move", "okfreq purge"):
        check(f"{name} names {command}", f"`{command}" in text or command in flat)
    said = [s for s in re.split(r"(?<=\.) ", flat) if "`archived`" in s and re.search(r"not purged|keeps those", s)]
    if name != GUIDELINE:
        check(f"{name} says archived is not purged", bool(said))
    for sentence in said:
        say(f"  {sentence[:260]}")
save("c22-docs.log")
