# CR-706 one-off: the `cos` names in tests: python -I rename_tests.py <worktree>
import re
import sys
from pathlib import Path

root = Path(sys.argv[1])
T = "skills/chantier/scripts/cli/tests/"
FILES = {
    T + "test_msg_steering.py": [(r"\bCOS\b", "SM"), (r"\bcos-1\b", "sm-1"), (r"\bcos\b", "sm")],
    T + "test_watch_foreman.py": [(r"\bCOS\b", "SM"), (r"\bcos-1\b", "sm-1")],
    T + "test_watch_idle.py": [(r"\bCOS\b", "SM"), (r"\bcos-1\b", "sm-1")],
    T + "test_watch_stack.py": [(r"\bCOS\b", "SM"), (r"\bcos-1\b", "sm-1")],
    "hooks/register.test.tsx": [(r"\bcos: reload", "sm: reload"), (r"\bRELOAD\.cos\b", "RELOAD.sm")],
}
for rel, rules in FILES.items():
    path = root / rel
    text = path.read_bytes().decode("utf-8")
    for pattern, repl in rules:
        text = re.sub(pattern, repl, text)
    path.write_bytes(text.encode("utf-8"))
