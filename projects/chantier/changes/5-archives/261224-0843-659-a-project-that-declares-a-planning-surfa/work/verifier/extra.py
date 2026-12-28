"""CR-659: `review_steps` base against head, the declaration's forms, and the remaining stages.

Run: uv run --no-sync --project <W> python -I extra.py <scratch> <W> <base worktree>
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

S, W, B = (Path(a).resolve() for a in sys.argv[1:4])
RUN = S / "x"
RUN.mkdir(parents=True, exist_ok=True)

SAMPLES = {
    "this-repo": (W / "AGENTS.md").read_text("utf-8"),
    "wrapped": (
        "# x\n\n## chantier\n\n- planning: https://h.example/o/s,\n  projects/demo\n- release: a.md\n"
        "- `security`: read the diff\n  twice,\n\n  and once more\n\nfree text\n  not an entry\n"
        "* perf: measure\n- coder: a role name\n- demo: x\n## other\n- not: here\n"
    ),
    "no-section": "# x\n\n- security: no section\n",
    "bom-crlf": "\ufeff## chantier\r\n\r\n- security: crlf\r\n",
}
PROBE = (
    "import json, sys; from pathlib import Path; from chantier.core.repo import Repo; "
    "from chantier import plugin_files as f; r = Path(sys.argv[1]); "
    "print(json.dumps([f.__file__, {h: f.review_steps(Repo(r, r, {}), h) for h in ('claude', 'copilot')}]))"
)


def steps(tree: Path, folder: Path) -> tuple[str, dict]:
    env = {**os.environ, "PYTHONPATH": str(tree / "skills/chantier/scripts/cli/src"),
           "PYTHONDONTWRITEBYTECODE": "1", "PYTHONUTF8": "1"}
    got = subprocess.run([sys.executable, "-c", PROBE, str(folder)], env=env, capture_output=True, encoding="utf-8")
    if got.returncode:
        sys.exit(got.stderr[-600:])
    return tuple(json.loads(got.stdout))


print("=== review_steps, base 1c95153 against head 7851dd1")
for name, text in SAMPLES.items():
    folder = RUN / name
    folder.mkdir(exist_ok=True)
    (folder / "AGENTS.md").write_bytes(text.encode("utf-8"))
    (base_file, base), (head_file, head) = steps(B, folder), steps(W, folder)
    assert Path(base_file).is_relative_to(B) and Path(head_file).is_relative_to(W)
    print(f"  {name}: identical {base == head}; claude entries {len(head['claude'])}: "
          f"{[x.split(':')[0] for x in head['claude']]}")

from chantier.commands.declared_surface import declared_surface  # noqa: E402
from chantier.core.origin import normalize_origin  # noqa: E402
from chantier.core.repo import Repo  # noqa: E402

print("\n=== the declaration's forms (head), against an ssh origin git@github.com:acme/surface.git")
FORMS = [
    "- planning: https://github.com/acme/surface, projects/demo",
    "- planning: https://github.com/acme/surface.git, projects/demo",
    "- planning: ssh://git@github.com/acme/surface.git, projects/demo",
    "- planning: git@github.com:acme/surface, projects/demo",
    "- planning: https://GitHub.com/acme/surface/,projects/demo",
    "- planning: https://github.com/acme/surface,\n  projects/demo",
    "- planning: https://github.com/<you>/<surface>, projects/<name>",
    "- planning: see the wiki",
    "- planning: https://github.com/acme/surface",
    "- planning: acme/surface, projects/demo",
    "- planning: https://github.com/acme/surface, projects/../..",
    "- release: CONTRIBUTING.md",
]
folder = RUN / "forms"
folder.mkdir(exist_ok=True)
for form in FORMS:
    (folder / "AGENTS.md").write_text(f"## chantier\n\n{form}\n", encoding="utf-8")
    found = declared_surface(Repo(folder, folder, {}))
    same = found and normalize_origin(found.url) == normalize_origin("git@github.com:acme/surface.git")
    print(f"  {form!r} -> " + (f"name {found.name!r}, matches the origin {same}" if found else "declares nothing"))
(folder / "AGENTS.md").unlink()
(folder / "CLAUDE.md").write_text(f"## chantier\n\n{FORMS[0]}\n", encoding="utf-8")
found = declared_surface(Repo(folder, folder, {}))
print(f"  CLAUDE.md alone -> {found.instructions if found else None}")

print("\n=== is the folder empty? (head)")
from chantier.commands.declared_surface import _empty  # noqa: E402

HOLDS = ["2-backlog/P4/101-x/", "4-batch/batch.json", "5-archives/batches/batch-01.json",
         "5-archives/261201-1000-101-x/", ".batch-number", "1-inbox/note.md", "6-trash/101-x/"]
for n, held in enumerate(HOLDS):
    root = RUN / f"e{n}"
    target = root / ".agents" / "changes" / held
    (target if held.endswith("/") else target.parent).mkdir(parents=True, exist_ok=True)
    if not held.endswith("/"):
        target.write_text("1", encoding="utf-8")
    print(f"  only {held}: empty {_empty(Repo(root, root, {}))}")
