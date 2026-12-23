"""CR-659: the before (base) and after (head) pairs, on the same prepared state.

Run: python -I pairs.py <scratch> <head worktree> <base worktree> <evidence folder>
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

spec = importlib.util.spec_from_file_location("probe", Path(__file__).with_name("probe.py"))
probe = importlib.util.module_from_spec(spec)
spec.loader.exec_module(probe)  # takes the same first three arguments
OUT = Path(sys.argv[4])
probe.RUN = probe.S / "y"


def cell(case: str, tree: Path, args: list[str]) -> str:
    p = probe.project(case)
    probe.surface(case, "s")
    probe.declare(p)
    code, out, err = probe.chantier(p, *args, tree=tree)
    batch = (p / ".agents/changes/4-batch/batch.json").is_file()
    if args[0] == "preflight":
        kept = [x for x in out.splitlines() if x.startswith(("P6", "P7", "preflight"))]
    elif args[0] == "brief":
        kept = ["stdout| " + x for x in out.splitlines()[:2]] + ["stderr| " + x for x in err.splitlines()]
    else:
        kept = out.splitlines() + err.splitlines()
    text = "\n".join([f"exit {code}", *kept, f"batch.json in the repository: {'yes' if batch else 'no'}"])
    return probe.clean(text).replace(case, "<case>").replace("/y/", "/v/")


probe.remove(probe.RUN)
probe.RUN.mkdir(parents=True)
lines = [
    "# CR-659: before and after",
    "",
    "Before: base `1c95153` (origin/main). After: head `7851dd1`.",
    "State: a project whose `AGENTS.md` declares `- planning: https://github.com/acme/surface, projects/demo`,",
    "a local clone of that surface beside it (ssh `origin`), an empty in-project planning folder, no `--project`.",
    "Reproduce: `python -I ../pairs.py <CR>/work/scratch <head worktree> <base worktree> <this folder>`.",
    "Paths: S the scratch folder, W the head worktree.",
    "No screenshot: the change is plain text lines of the CLI, quoted here.",
]
for title, args in (
    ("open", ["open", "--default-branch", "main"]),
    ("preflight", ["preflight"]),
    ("brief coder", ["brief", "coder"]),
):
    lines += ["", f"## {title}", ""]
    for name, tree in (("Before", probe.B), ("After", probe.W)):
        lines += [f"{name}:", "", "```text", cell(f"zz-{title[0]}-{name[0].lower()}", tree, args), "```", ""]
OUT.mkdir(parents=True, exist_ok=True)
(OUT / "before-after.md").write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8", newline="\n")
probe.remove(probe.RUN)
print("written")
