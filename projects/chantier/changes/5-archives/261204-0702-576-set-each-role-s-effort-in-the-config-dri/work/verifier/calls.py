"""The `Agent` calls each probe "driver" made for its worker: what was passed."""

import json
from pathlib import Path

ROOT = Path.home() / ".claude" / "projects"
DRIVERS = [("e4bc3800", "agent-aa8eb946f97252856"), ("e69a87b3", "agent-a658e34284c839d56")]

for session, agent in DRIVERS:
    path = next(ROOT.glob(f"*/{session}*/subagents/{agent}.jsonl"))
    for number, line in enumerate(path.read_bytes().decode("utf-8").split("\n"), 1):
        if not line.strip():
            continue
        row = json.loads(line)
        content = (row.get("message") or {}).get("content")
        for block in content if isinstance(content, list) else []:
            if block.get("type") == "tool_use" and block.get("name") == "Agent":
                given = {k: v for k, v in block["input"].items() if k != "prompt"}
                print(f"{session} driver {agent}:{number} effort={row.get('effort')} Agent input: {json.dumps(given)}")
