"""C7: the next CR and batch numbers, asked of the CLI by opening one new CR in the moved plan and one
in the untouched copy of the source."""

from h import ROOT, ch, write

s, code, copy = ROOT / "s", ROOT / "code", ROOT / "copy"
demo = s / "projects" / "demo"
for label, changes, cwd, project in (
    ("source (copy)", copy / ".agents" / "changes", copy, ()),
    ("moved plan (surface)", demo / "changes", s, ("--project", demo)),
):
    print(f"### C7: {label}")
    ch(*project, "file", "Number probe text", "--title", "Number probe", cwd=cwd, check=True)
    filed = changes / "1-inbox" / "number-probe"
    spec = changes / "3-ready" / "number-probe"
    filed.rename(spec)
    write(spec, {"03-change-spec.md": "# Number probe\n\n## Goal\n\nx\n"})
    ch(*project, "open", "--direct", "--default-branch", "main", spec, cwd=cwd)
    print("3-ready:", sorted(p.name for p in (changes / "3-ready").iterdir()))
    print("actives:", sorted(p.name for p in (changes / "4-batch" / "2-actives").iterdir()))
    print(".batch-number:", (changes / ".batch-number").read_text(encoding="utf-8").strip(), "\n")
