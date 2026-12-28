# Usage: python -I only.py <worktree> <trace.json> EDIT numbers...: prints the unmarked scenarios only.
import re, subprocess, sys
out = subprocess.run([sys.executable, "-I", "unmarked.py", *sys.argv[1:]], capture_output=True, text=True, encoding="utf-8").stdout
keep, ids = False, []
for line in out.splitlines():
    head = re.match(r"===== (EDIT-\d+) UNMARKED: (.*)", line)
    if head:
        ids, keep = head.group(2).split(), False
        print(line)
        continue
    m = re.match(r"### Scenario (S\d+)", line)
    if m:
        keep = m.group(1) in ids
    elif line.startswith("### ") or line.startswith("--- markers"):
        keep = False
    if keep:
        print(line)
