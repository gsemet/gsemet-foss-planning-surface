"""C4 and the dry run before the move, then the refusals a real Board of the clone and a real
specification marker give (C10)."""

from h import ROOT, ch, git, tree, write

s, code = ROOT / "s", ROOT / "code"
demo = s / "projects" / "demo"
changes = code / ".agents" / "changes"
ch("--project", demo, "sync", "now", cwd=s)
print("### C4: the clone holds CRs, the surface's project none")
ch("--project", demo, "init", cwd=s)
git("status", "--porcelain", cwd=code)

print("### C10: a specification being written")
write(changes, {"3-ready/104-ready-one/work/specifying": "x\n"})
ch("--project", demo, "migrate", cwd=s)
ch("--project", demo, "migrate", "--yes", cwd=s)
(changes / "3-ready" / "104-ready-one" / "work" / "specifying").unlink()
