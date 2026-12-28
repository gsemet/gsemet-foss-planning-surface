"""C6 rule matching and C8 card/SAMPLES agreement, run with the worktree's package."""

import json
import re
import sys
from pathlib import Path

from chantier.commands import allow_samples as s
from chantier.commands.permissions import PROBES, rule_matches
from chantier.launch import launcher_line, launcher_rule

WT = Path("C:/Users/gaeta/Projets/chantier.worktrees/batch-37-CR-688")
if sys.argv[1:] == ["filled"]:
    print(json.dumps(s.filled_allow()))
    raise SystemExit

print("package:", Path(s.__file__).is_relative_to(WT))
rule = launcher_rule(WT)
line = launcher_line(WT)
print("rule:", rule)
for tool in ("Bash", "PowerShell"):
    for cmd in (
        f'{line} --sync --project "C:/s/projects/chantier"',
        f'{line} --print --project "C:/s/projects/chantier"',
        f"{line} --sync",
        f"{line} --print",
        f'{line} --project "C:/s/projects/chantier" --sync',
        f'{line} --project "C:/s/projects/chantier" --print',
    ):
        print(tool, rule_matches(f"{tool}({rule})", tool, cmd), "<-", cmd[len(line):])
    print(tool, "PROBES matched:", [p for p in PROBES if rule_matches(f"{tool}({rule})", tool, p)], "of", len(PROBES))
    print(tool, "other path matched:", rule_matches(f"{tool}({rule})", tool, 'uv run --script "C:/elsewhere/skills/chantier/scripts/chantier.py" --print'))
print("launcher sample rows:", [(c, f) for c, f, _, r in s.SAMPLES if r == launcher_rule(s.PLUGIN_ROOT)])

# C8: the host card against SAMPLES
card = (WT / "skills/chantier/references/hosts/claude-code.md").read_text(encoding="utf-8")
block = re.search(r"```json\n(.*?)```", card, re.S).group(1)
js = json.loads(block)
allow = js["permissions"]["allow"] if "permissions" in js else js
wanted = {f"{t}({r})" for _, _, _, r in s.SAMPLES for t in ("Bash", "PowerShell")}
have = {a for a in allow if a != "SendMessage"}
print("JSON block rules:", len(have), "SAMPLES rules x2:", len(wanted))
print("  in SAMPLES, not in JSON:", sorted(wanted - have))
print("  in JSON, not in SAMPLES:", sorted(have - wanted))
rows = [ln for ln in card.splitlines() if ln.startswith("| `Bash(")]
tabled = {m for ln in rows for m in re.findall(r"`Bash\((.*?)\)` and `PowerShell", ln)}
samp = {r for _, _, _, r in s.SAMPLES}
print("rules table rows:", len(rows), " SAMPLES rules not in the table:", sorted(samp - tabled))
print("launcher rows in the table:", sum("skills/chantier/scripts/chantier.py" in ln for ln in rows))
caps = {}
for c, _, _, r in s.SAMPLES:
    caps.setdefault(c, set()).add(r)
names = {"batch": "| Every batch |"}
row = next(ln for ln in card.splitlines() if ln.startswith(names["batch"]))
cells = [c.strip() for c in row.split(" | ")]
listed = set(re.findall(r"`([^`]+)`", cells[3]))
print("Every batch capability: not listed:", sorted(caps["batch"] - listed), " listed, no sample:", sorted(listed - caps["batch"]))
print("JSON block == set(RECOMMENDED_ALLOW):", set(allow) == set(s.RECOMMENDED_ALLOW), "entries:", len(allow))
