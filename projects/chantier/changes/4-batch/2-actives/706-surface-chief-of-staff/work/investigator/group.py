"""Old-name counts per area of the change. Read only. Usage: python -I group.py <worktree>"""

import collections
import re
import subprocess
import sys

root = sys.argv[1]
SKIP = re.compile(r"^(docs/release-notes/|evals/results/|docs/proofs/)")
C = "skills/chantier/scripts/cli/"
AREAS = (
    ("references: cards and topics", r"^skills/chantier/references/(?!hosts/.*\.json|topics\.json)"),
    ("references: hosts json + topics.json", r"^skills/chantier/references/"),
    ("roles.yaml", r"^skills/chantier/roles\.yaml"),
    ("skills, SKILL.md, plugin json, install/version", r"^(skills/(?!chantier/)|skills/chantier/SKILL|\.github|\.claude-plugin|scripts/)"),
    ("agents (both hosts)", r"^(agents|com\.github\.copilot)/"),
    ("hooks", r"^hooks/"),
    ("web client", "^" + C + r"src/chantier/clients/web/"),
    ("CLI python (src)", "^" + C + r"src/"),
    ("CLI tests", "^" + C + r"tests/"),
    ("scenario", r"^scenario/"),
    ("evals/quiz", r"^evals/quiz/"),
    ("evals other (kit, runbooks, README)", r"^evals/"),
    ("docs/demo", r"^docs/demo/"),
    ("docs SVG", r"^docs/.*\.svg$"),
    ("docs md", r"^docs/"),
    ("root md", r"^[^/]+\.md$"),
)
NAME = re.compile(r"chiefs?(?:[-_ \t]|[\"'`+\\]*\r?\n[ \t]*(?:(?:#|//|\*|>)[ \t]*)*[fbr]?[\"'`]?[ \t]*)*of"
                  r"(?:[-_ \t]|[\"'`+\\]*\r?\n[ \t]*(?:(?:#|//|\*|>)[ \t]*)*[fbr]?[\"'`]?[ \t]*)*staff", re.I)
listed = subprocess.run(["git", "-C", root, "ls-files", "-z"], capture_output=True, check=True)
got = collections.defaultdict(lambda: [0, 0])
other = []
for name in listed.stdout.decode().split("\0"):
    if not name or SKIP.search(name):
        continue
    try:
        with open(root + "/" + name, encoding="utf-8") as handle:
            n = len(NAME.findall(handle.read()))
    except (UnicodeDecodeError, OSError):
        continue
    if not n:
        continue
    area = next((label for label, pattern in AREAS if re.search(pattern, name)), None)
    if area is None:
        other.append(name)
        area = "other"
    got[area][0] += n
    got[area][1] += 1
for label, (n, files) in got.items():
    print(f"{label}: {n} in {files} files")
print("other:", other)
