# CR-706 one-off rename, run once on the worktree: python -I rename.py <worktree>
import re
import subprocess
import sys
from pathlib import Path

root = Path(sys.argv[1])
SKIP = re.compile(
    r"^(docs/release-notes/|evals/results/|docs/proofs/|evals/kit/behaviour-fixture/|evals/kit/sandbox-crs/"
    r"|evals/kit/audit\.py$|evals/kit/behaviour\.py$)"
)
SEP = (
    r"""(?:[-_ \t\u00a0]|["'`+\\]*\r?\n[ \t]*(?:(?:\#|//|/\*|\*|>|\||<!--|--)[ \t]*)*(?:[fbr]{0,2}["'`+])?[ \t]*"""
    r"""|["'`][ \t]*\+?[ \t]*["'`])*"""
)
NAME = re.compile(
    r"(?P<c>[Cc]hief|CHIEF)(?P<p>s?)(?P<s1>" + SEP + r")(?:of|Of|OF)(?P<s2>" + SEP + r")(?P<st>[Ss]taff|STAFF)"
)


def name(m: re.Match[str]) -> str:
    c, plural, s1, s2, staff = m["c"], m["p"], m["s1"], m["s2"], m["st"]
    if c == "CHIEF":
        first, last = "SITE", "MANAGER"
    elif c == "Chief":
        first, last = "Site", "Manager" if staff[0] == "S" else "manager"
    else:
        first, last = "site", "manager"
    if "\n" in s1:
        sep = s1
    elif "\n" in s2:
        sep = s2
    else:
        sep = s2[:1] if s2 else ""
    return first + sep + last + plural


RULES = (
    (NAME, name),
    (re.compile(r"message-chief\b"), "message-site-manager"),
    (re.compile(r"\b(refused-push|refused-rebase|release|stack-changes)-chief\b"), r"\1-site-manager"),
    (re.compile(r"\b([Tt]he)(\s+)Chief\b"), r"\1\2Site Manager"),
    (re.compile(r"\bCoS\b"), "SM"),
    (re.compile(r"\bsign_cos\b"), "sign_sm"),
    (re.compile(r"audit-cos-prompt"), "audit-sm-prompt"),
    (re.compile(r"audit_cos_prompt"), "audit_sm_prompt"),
)

listed = subprocess.run(["git", "-C", str(root), "ls-files", "-z"], capture_output=True, check=True)
changed = 0
for rel in listed.stdout.decode().split("\0"):
    if not rel or SKIP.search(rel):
        continue
    path = root / rel
    try:
        old = path.read_bytes().decode("utf-8")
    except (UnicodeDecodeError, OSError):
        continue
    new = old
    for pattern, repl in RULES:
        new = pattern.sub(repl, new)
    if new != old:
        path.write_bytes(new.encode("utf-8"))
        changed += 1
print("changed", changed)
