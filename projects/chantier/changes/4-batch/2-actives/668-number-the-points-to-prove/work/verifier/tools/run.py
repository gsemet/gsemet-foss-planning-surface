"""Run `chantier` from a given source tree, with a made environment: run.py <tree> <args>...

<tree> holds `skills/chantier` (the worktree at the head, or the base's extract)."""

import os
import sys
from pathlib import Path

tree = Path(sys.argv[1]).resolve()
for key in list(os.environ):
    if key.startswith(("CHANTIER_", "T3CODE_", "CLAUDE_CODE_", "CLAUDECODE")):
        del os.environ[key]
os.environ["CHANTIER_HOST"] = "claude"
os.environ["CLAUDE_CODE_ENTRYPOINT"] = "claude-desktop"
os.environ["CHANTIER_SKILL_DIR"] = str(tree / "skills" / "chantier")
os.environ["CHANTIER_PLUGIN_ROOT"] = str(tree)
os.environ["CHANTIER_CONFIG_HOME"] = str(Path(__file__).resolve().parent.parent / "cfg")
sys.dont_write_bytecode = True
sys.path.insert(0, str(tree / "skills" / "chantier" / "scripts" / "cli" / "src"))

import chantier  # noqa: E402
from chantier.cli import main  # noqa: E402

assert Path(chantier.__file__).resolve().is_relative_to(tree), chantier.__file__
sys.argv = ["chantier", *sys.argv[2:]]
sys.exit(main())
