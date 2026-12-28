"""Count, over every session of the third pass, the faults asked for, from the raw stream logs.

Per session: its launcher calls (any Bash or PowerShell call that names chantier.py) and whether
one has --project with no surface, lacks it with a surface, has --sync in a non-steering session,
or has --project before the flag. Writes evidence/c11-r3-count.txt.
"""

import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent / "scratch" / "v688"
logs = sorted(ROOT.glob("r3*.stream.log")) + sorted((ROOT / "e2e").glob("*.stream.log"))
CALL = re.compile(r'chantier\.py"((?:\s+(?:--print|--sync|--project(?:\s+|=)(?:"[^"]*"|\S+)))+)')
KEYS = ("sessions", "--project with no surface", "--project missing with a surface",
        "--sync by a non-steering session", "--project before the flag")
tally, out = {}, []
for log in logs:
    name = log.name.removesuffix(".stream.log")
    e2e = log.parent.name == "e2e"
    surface = bool(re.search(r"-s\d+$", name))
    steering = name.startswith("c") if e2e else "cos" in name
    kind = ("surface" if surface else "no surface", "Chief of Staff" if steering else "Griller")
    calls = []
    for line in log.read_text(encoding="utf-8").splitlines():
        try:
            ev = json.loads(line)
        except ValueError:
            continue
        msg = ev.get("message")
        content = msg.get("content") if isinstance(msg, dict) else None
        if ev.get("type") != "assistant" or not isinstance(content, list):
            continue
        for c in content:
            cmd = c.get("input", {}).get("command", "") if c.get("type") == "tool_use" else ""
            calls += [m.group(1).split() for m in CALL.finditer(cmd)]
    flags = [" ".join(t if t.startswith("--") else "<p>" for t in words) for words in calls]
    has = [any(t.startswith("--project") for t in words) for words in calls]
    t = tally.setdefault(kind, dict.fromkeys(KEYS, 0))
    t["sessions"] += 1
    t[KEYS[1]] += not surface and any(has)
    t[KEYS[2]] += surface and not all(has)
    t[KEYS[3]] += not steering and any("--sync" in words for words in calls)
    t[KEYS[4]] += any(words[0].startswith("--project") for words in calls)
    out.append(f"{'e2e/' if e2e else ''}{name} [{', '.join(kind)}]: " + (" ; ".join(flags) or "(no launcher call)"))
for kind, t in sorted(tally.items()):
    out.append(f"{', '.join(kind)}: " + ", ".join(f"{k}={v}" for k, v in t.items()))
text = "\n".join(out) + "\n"
(HERE / "evidence" / "c11-r3-count.txt").write_text(text, encoding="utf-8")
print(text)
