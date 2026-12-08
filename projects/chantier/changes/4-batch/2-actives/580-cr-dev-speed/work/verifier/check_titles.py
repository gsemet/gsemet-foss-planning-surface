import re, sys
from pathlib import Path
t = (Path(sys.argv[1]) / "experiments/04-program.md").read_text(encoding="utf-8")
sec = t.split("## The ranked program")[1].split("### Cost")[0]
for l in sec.splitlines():
    c = [x.strip() for x in l.strip().strip("|").split("|")]
    if len(c) == 7 and c[0].isdigit():
        print(c[0], c[1], len(c[2]), c[3], c[4], "|", c[5], "|", c[6])
