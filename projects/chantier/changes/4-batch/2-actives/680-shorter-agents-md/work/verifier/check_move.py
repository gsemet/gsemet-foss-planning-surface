"""CR-680 C1 to C4, C8: read the blobs of the two SHAs with `git show`; write nothing.

usage: python check_move.py <repo> <base> <head> [<pr body file>]
"""

from __future__ import annotations

import difflib
import re
import subprocess
import sys

REPO, BASE, HEAD = sys.argv[1:4]
NAMES = ("No setup, the files written and the network", "The package and how it runs")
STARTS = ("- The plugin must work with no setup", "- The CLI is one Python package")


def blob(sha: str, path: str) -> bytes:
    return subprocess.run(
        ["git", "-C", REPO, "show", f"{sha}:{path}"], check=True, capture_output=True
    ).stdout


def text(sha: str, path: str) -> str:
    return blob(sha, path).decode("utf-8")


def bullet(doc: str, start: str) -> str:
    lines = doc.split("\n")
    first = next(i for i, line in enumerate(lines) if line.startswith(start))
    out = [lines[first][2:]]
    for line in lines[first + 1 :]:
        if not line.startswith("  "):
            break
        out.append(line)
    return "\n".join(out)


def section(doc: str, name: str) -> str:
    return doc.split(f"\n## {name}\n", 1)[1].split("\n## ", 1)[0].strip("\n")


base_agents, head_agents = text(BASE, "AGENTS.md"), text(HEAD, "AGENTS.md")
base_const, head_const = text(BASE, "CONSTITUTION.md"), text(HEAD, "CONSTITUTION.md")
headings = [line[3:] for line in head_const.split("\n") if line.startswith("## ")]

print(f"== C1: word-by-word, AGENTS.md bullets at {BASE[:7]} vs CONSTITUTION.md sections at {HEAD[:7]}")
for start, name in zip(STARTS, NAMES):
    old, new = bullet(base_agents, start).split(), section(head_const, name).split()
    matcher = difflib.SequenceMatcher(a=old, b=new, autojunk=False)
    print(f"-- {name}: {len(old)} words before, {len(new)} after")
    edits = [op for op in matcher.get_opcodes() if op[0] != "equal"]
    for tag, i1, i2, j1, j2 in edits:
        print(f"   {tag}: {' '.join(old[i1:i2])!r} -> {' '.join(new[j1:j2])!r}")
        print(f"      context: ... {' '.join(new[max(j1 - 6, 0):j2 + 3])} ...")
    print(f"   edits: {len(edits)}")
    paragraphs = section(head_const, name).split("\n\n")
    print(f"   paragraphs: {len(paragraphs)}; each ends a sentence: {all(p.endswith('.') for p in paragraphs)}")
    odd = [ln for ln in section(head_const, name).split("\n") if re.match(r"\s*([-*+] |#|>|\d+\. |    )", ln)]
    print(f"   lines that Markdown would read as list, heading, quote or code: {odd}")

print("\n== C1b: the rest of CONSTITUTION.md (new sections removed) against the base")
stripped = head_const
for name in NAMES:
    head_part, rest = stripped.split(f"\n## {name}\n", 1)
    stripped = head_part + "\n## " + rest.split("\n## ", 1)[1]
for line in difflib.unified_diff(base_const.split("\n"), stripped.split("\n"), lineterm="", n=0):
    print("   " + line)

print("\n== C2: AGENTS.md")
spec_bullets = [
    "The plugin must work with no setup. Before you add or change a configuration file or key, a file "
    "or setting that chantier (or an agent for it) writes, a use of the network or a tool to install, "
    'read `CONSTITUTION.md`, "No setup, the files written and the network".',
    "The CLI is one Python package, run by one method, and stays portable (POSIX and Windows, UTF-8 "
    "everywhere). Before you sync the checkout, run chantier by any command but the `$CHANTIER` you "
    "were given, or change the launcher, the launch modes, `pyproject.toml`, `uv.lock` or a "
    'dependency, read `CONSTITUTION.md`, "The package and how it runs".',
]
for start, want in zip(STARTS, spec_bullets):
    print(f"   bullet equals the specification's, words: {bullet(head_agents, start).split() == want.split()}")
for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(
    a=base_agents.split("\n"), b=head_agents.split("\n"), autojunk=False
).get_opcodes():
    if tag != "equal":
        print(f"   {tag}: base lines {i1 + 1}-{i2} ({i2 - i1}) -> head lines {j1 + 1}-{j2} ({j2 - j1})")
print(f"   markdown link to CONSTITUTION.md in AGENTS.md: {re.findall(r'\]\([^)]*CONSTITUTION[^)]*\)|^\[[^\]]+\]:\s*\S*CONSTITUTION', head_agents, re.M)}")
for quoted in ("`login` and `logout`", "The forge calls of the batch's commands", "The end of a batch's last CR"):
    at = [ln for ln in head_const.split("\n") if ln.lstrip("#") == f" {quoted}" and ln.startswith("##")]
    print(f"   section named by the moved text: {quoted}: {at}")

print("\n== C3: bytes of the blobs (git show)")
for sha in (BASE, HEAD):
    data = blob(sha, "AGENTS.md")
    print(f"   AGENTS.md at {sha[:7]}: {len(data)} bytes, CR bytes {data.count(b'\r')}, lines {data.count(b'\n')}")

print("\n== C4: names, headings, index")
index = head_const.split("\n## Index\n", 1)[1].split("\n## ", 1)[0].split("\n")
index = [line[2:] for line in index if line.startswith("- ")]
for name in NAMES:
    print(f"   {name!r}: in AGENTS.md {head_agents.replace(chr(10) + '  ', ' ').count(chr(34) + name + chr(34))}, heading {headings.count(name)}, index {index.count(name)}")
print(f"   index equals the headings in order: {index == headings[1:]}")
print(f"   index order: {index[:4]}")

if len(sys.argv) > 4:
    with open(sys.argv[4], encoding="utf-8") as handle:
        body = handle.read().replace("\r\n", "\n")
    quoted = [line[4:] for line in body.split("\n") if line.startswith("> - ")]
    print("\n== C8: the PR body as read from the forge")
    print(f"   quoted bullets: {len(quoted)}")
    for start, got in zip(STARTS, quoted):
        print(f"   quoted bullet equals AGENTS.md at {HEAD[:7]}, words: {got.split() == bullet(head_agents, start).split()}")
    print("   sizes line: " + next(ln for ln in body.split("\n") if "bytes before" in ln))
