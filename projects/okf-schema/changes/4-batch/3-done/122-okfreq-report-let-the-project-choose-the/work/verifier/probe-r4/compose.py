"""Write the delta verify.md: the new claims, then the claims carried from 0b9e655.

Usage: python -I compose.py <work folder>
"""

import re
import sys
from pathlib import Path

work = Path(sys.argv[1]).resolve()
saved = work / "verifier" / "verify-0b9e655.md"
if not saved.exists():
    saved.write_bytes((work / "verify.md").read_bytes())
old = saved.read_text(encoding="utf-8")
new = (work / "verifier" / "probe-r4" / "delta.md").read_text(encoding="utf-8")

sections = re.split(r"(?m)^(?=## )", old)[1:]
carried = []
reason = "carried from 0b9e655: the interdiff changes no code, test, example, skill, requirement or `docs/source` file this claim exercises (claim D6)."
for section in sections:
    heading, rest = section.split("\n", 1)
    number = int(re.match(r"## (\d+)\.", heading).group(1))
    if number == 1:  # head, gate and CI: judged again (D1, D5)
        continue
    carried.append(f"{heading}\n\n{reason}\n{rest.rstrip()}\n")

(work / "verify.md").write_text(
    new.rstrip() + "\n\n# Claims carried from 0b9e655\n\n" + "\n".join(carried),
    encoding="utf-8",
    newline="\n",
)
print(len(carried), "claims carried")
