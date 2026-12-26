"""C8: a real paused batch of the clone (opened with no CR by the CLI)."""

from h import ROOT, ch, tree, write

code = ROOT / "code"
spec = "3-ready/104-ready-one"
write(code / ".agents" / "changes" / spec, {"03-change-spec.md": "# Ready one\n\n## Goal\n\nx\n"})
ch("open", "--direct", "--default-branch", "main", f".agents/changes/{spec}", cwd=code)
print(sorted(p for p in tree(code / ".agents" / "changes") if p.startswith(("4-batch", "5-arch"))))
