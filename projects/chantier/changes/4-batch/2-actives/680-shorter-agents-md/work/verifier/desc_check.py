"""CR-680 description pass: the figures the posted text states, read from git.

usage: python desc_check.py <worktree> <base sha> <head sha> <posted body>
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

repo, base, head, body_path = sys.argv[1:5]


def show(sha: str, path: str) -> bytes:
    out = subprocess.run(["git", "-C", repo, "show", f"{sha}:{path}"], capture_output=True, check=True)
    return out.stdout


for sha in (base, head):
    data = show(sha, "AGENTS.md")
    print(f"AGENTS.md at {sha}: {len(data)} bytes, CR bytes {data.count(b'\r')}")

# The two bullets' share of the base file: a bullet runs to the next line that starts one.
lines = show(base, "AGENTS.md").split(b"\n")
total = 0
for start in (b"- The plugin must work with no setup", b"- The CLI is one Python package"):
    i = next(n for n, line in enumerate(lines) if line.startswith(start))
    j = next(n for n in range(i + 1, len(lines)) if not lines[n].startswith(b"  "))
    size = sum(len(line) + 1 for line in lines[i:j])
    total += size
    print(f"bullet {start.decode()!r}: {size} bytes")
print(f"both: {total} of {len(show(base, 'AGENTS.md'))} = {total / len(show(base, 'AGENTS.md')):.1%}")

body = Path(body_path).read_text(encoding="utf-8")
quoted = [line[2:] for line in body.splitlines() if line.startswith("> - ")]
agents = " ".join(show(head, "AGENTS.md").decode("utf-8").split())
for text in quoted:
    print(f"quoted bullet in AGENTS.md at head: {' '.join(text.split()) in agents}: {text[:45]!r}")

tests = "skills/chantier/scripts/cli/tests/"
print(f"test_help_topics.py lines at head: {len(show(head, tests + 'test_help_topics.py').splitlines())}")
limit = show(head, tests + "test_code_targets.py").decode("utf-8")
for n, line in enumerate(limit.splitlines(), 1):
    if "400" in line:
        print(f"test_code_targets.py:{n}: {line.strip()}")
