"""Run the posted description's yaml block as written: `yaml_example.py <body> <worktree> <scratch>`."""

import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

BODY, WT, SCRATCH = (Path(a).resolve() for a in sys.argv[1:4])
blocks = re.findall(r"```yaml\n(.*?)```", BODY.read_text(encoding="utf-8"), re.S)
print("yaml blocks:", len(blocks))
print(blocks[0], end="")
shutil.rmtree(SCRATCH, ignore_errors=True)
repo = SCRATCH / "repo"
repo.mkdir(parents=True)
subprocess.run(["git", "init", "-q", "-b", "main", str(repo)], check=True)
(repo / "AGENTS.md").write_text("# test\n", encoding="utf-8")
(repo / "chantier.yaml").write_text(blocks[0], encoding="utf-8")
drop = ("CHANTIER", "CLAUDE", "T3CODE", "COPILOT", "AI_AGENT", "VIRTUAL_ENV", "PYTHONPATH")
env = {k: v for k, v in os.environ.items() if not k.startswith(drop)}
env |= {"CHANTIER_CONFIG_HOME": str(SCRATCH / "home"), "CHANTIER_HOST": "claude", "PYTHONUTF8": "1"}
done = subprocess.run(
    ["uv", "run", "--quiet", "--project", str(WT), "chantier", "playbook"],
    env=env, cwd=repo, capture_output=True, encoding="utf-8", check=False,
)
print("exit", done.returncode)
for line in (done.stdout + done.stderr).splitlines():
    if re.match(r"(playbook|chantier\.yaml|coder|[a-z]+-driver):", line) or "effort" in line:
        print(line)
shutil.rmtree(SCRATCH)
