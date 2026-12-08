"""Lines of the split's own text (02-gates.md section, 04-program.md row) that speak of a
precision cost: a failure missed, lost, uncaught, or a D6 guard. Args: <CR folder>."""
import re, sys
from pathlib import Path
root = Path(sys.argv[1]) / "experiments"
pat = re.compile(r"(?i)precision|guard|\bcatch|caught|\bmiss|\blost|\blose|break|nothing later|defect|safeguard|NOT VERIFIED|rounds|red `?main")
g = (root / "02-gates.md").read_text(encoding="utf-8").splitlines()
start = next(i for i, l in enumerate(g) if l.startswith("## The web UI and the board"))
hits = [(i + 1, g[i]) for i in range(start, len(g)) if pat.search(g[i])]
print(f"02-gates.md lines {start + 1}-{len(g)}: {len(hits)} hits", hits)
rows = [l for l in (root / "04-program.md").read_text(encoding="utf-8").splitlines() if l.startswith("| the split of the web UI")]
print(f"04-program.md split rows: {len(rows)}, with a hit: {sum(bool(pat.search(r)) for r in rows)}")
print(rows[0])
