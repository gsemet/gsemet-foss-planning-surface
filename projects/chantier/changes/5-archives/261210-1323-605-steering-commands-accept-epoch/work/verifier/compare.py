"""Same read commands, no `--epoch`, on one scratch project: base build against head build."""

import os
import subprocess
import sys

proj, base, head = sys.argv[1:4]
env = {
    k: v
    for k, v in os.environ.items()
    if not k.startswith(("CHANTIER_", "CLAUDE", "T3CODE", "COPILOT")) and k != "AI_AGENT"
}
env.update(PYTHONUTF8="1", CHANTIER_HOST="claude", CLAUDE_CODE_ENTRYPOINT="claude-desktop")


def run(src, args):
    r = subprocess.run(
        [sys.executable, "-c", "import sys; from chantier.cli import main; sys.exit(main())", *args],
        cwd=proj, env={**env, "PYTHONPATH": src}, capture_output=True, text=True, encoding="utf-8",
    )
    return r.returncode, r.stdout, r.stderr


for args in (["log", "CR-101"], ["handoff", "CR-101"], ["asks"], ["handoff", "CR-101", "--log"]):
    a, b = run(base, args), run(head, args)
    print(
        f"{' '.join(args)}: base exit {a[0]}, head exit {b[0]}, "
        f"{len(a[1].splitlines())} lines, identical output={a == b}"
    )
