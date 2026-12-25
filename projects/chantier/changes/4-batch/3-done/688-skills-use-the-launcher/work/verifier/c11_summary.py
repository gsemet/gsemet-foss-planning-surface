"""One line per tool call of each recorded session, paths shortened."""

import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
for f in sorted((HERE / "evidence").glob("c11-*.txt")):
    if f.name == "c11-summary.txt" or (sys.argv[1:] and not any(a in f.name for a in sys.argv[1:])):
        continue
    print(f.stem)
    lines = f.read_text(encoding="utf-8").splitlines()
    for i, ln in enumerate(lines):
        if ln.startswith(("- Bash:", "- PowerShell:")):
            cmd = re.sub(r'[^" =;\']*/skills/chantier/scripts/chantier\.py', "<launcher>", ln[2:])
            cmd = re.sub(r'"<home>/[^"]*?/v688/surface/projects/demo"', "<demo>", cmd)
            cmd = re.sub(r'"(<home>|C:/Users)[^"]*?/projects/chantier"', "<real chantier surface folder>", cmd)
            cmd = re.sub(r'uvx --from "[^"]*" chantier --skill "[^"]*"', "$CHANTIER(uvx)", cmd)
            after = lines[i + 1].strip() if i + 1 < len(lines) else ""
            print("   ", cmd[:200], " =>", "ran" if after.startswith("-> ok") else "denied/error")
