"""The cited lines as raw text: every `"effort"` match, with its context, no user path."""

import re
from pathlib import Path

ROOT = Path.home() / ".claude" / "projects"
CITED = [
    ("e4bc3800", "agent-aa8eb946f97252856", 14),
    ("e4bc3800", "agent-afaeafdb4d8757a7d", 14),
    ("e69a87b3", "agent-a658e34284c839d56", 14),
    ("e69a87b3", "agent-ad457d5db8400a4c0", 14),
    ("3e7f04f5", None, 22),
    ("3e7f04f5", "agent-a60ac306d5eb0951f", 14),
    ("922b86e2", "agent-ac38050106a2e997f", 14),
]

for session, agent, number in CITED:
    pattern = f"*/{session}*.jsonl" if agent is None else f"*/{session}*/subagents/{agent}.jsonl"
    path = next(ROOT.glob(pattern))
    line = path.read_bytes().split(b"\n")[number - 1].decode("utf-8")
    found = [m.group(0) for m in re.finditer(r'.{0,40}\\?"effort\\?"\s*:\s*\\?"?\w+\\?"?.{0,20}', line)]
    print(f"{session} {agent or '<session>'}:{number} ({len(line)} chars) {len(found)} match(es)")
    for one in found[:3]:
        print("   ", one.replace(Path.home().name, "<user>"))
