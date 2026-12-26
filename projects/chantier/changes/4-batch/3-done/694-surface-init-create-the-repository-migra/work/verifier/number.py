"""Give the scratch CR folders numbers, commit a part of the plan, and push it."""

from h import ROOT, git

code = ROOT / "code"
changes = code / ".agents" / "changes"
renames = {
    "1-inbox/archived-one": "1-inbox/101-inbox-one",
    "2-backlog/P1/backlog-four": "2-backlog/P1/102-backlog-one",
    "2-backlog/P4/backlog-one": "2-backlog/P4/103-backlog-four",
    "3-ready/dropped": "3-ready/104-ready-one",
    "5-archives/inbox-idea": "5-archives/105-archived-one",
    "6-trash/ready-one": "6-trash/106-dropped",
}
for old, new in renames.items():
    (changes / old).rename(changes / new)
git(
    "add",
    "-f",
    ".agents/changes/.gitignore",
    ".agents/changes/1-inbox",
    ".agents/changes/5-archives",
    ".agents/changes/kept-notes.md",
    cwd=code,
)
git("commit", "-qm", "plan", cwd=code)
git("push", "-q", cwd=code)
print(git("ls-files", ".agents", cwd=code, quiet=True))
