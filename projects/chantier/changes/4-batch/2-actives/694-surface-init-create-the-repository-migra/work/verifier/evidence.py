"""Writes the kept outputs: the scratch files and this session's tool results, sanitized."""

import json
import re
import sys
from pathlib import Path

import h

TRANSCRIPT = Path.home() / ".claude/projects/C--Users-gaeta-Projets-chantier/bca73609-c711-45eb-9df0-227a58a9ec95/subagents/agent-ab0d93be9dad81762.jsonl"


def results():
    out = {}
    for number, line in enumerate(TRANSCRIPT.open(encoding="utf-8"), 1):
        content = json.loads(line).get("message", {}).get("content")
        if not isinstance(content, list):
            continue
        for block in content:
            if block.get("type") == "tool_result":
                text = block.get("content")
                if not isinstance(text, str):
                    text = "".join(x.get("text", "") for x in text if isinstance(x, dict))
                out.setdefault(number, text)
    return out


def clean(text):
    text = h.clean(text)
    text = re.sub(r"(X-Chantier-Board-Key: ?|key=|[?]k=)[A-Za-z0-9_-]{8,}", r"\1<key>", text)
    return text


if __name__ == "__main__":
    found = results()
    if sys.argv[1] == "show":
        for number in map(int, sys.argv[2:]):
            print("=====", number)
            print(clean(found[number])[:1500])
    else:
        h.EVIDENCE.mkdir(parents=True, exist_ok=True)

        def keep(name, parts):
            (h.EVIDENCE / name).write_text(clean("\n\n".join(parts)) + "\n", encoding="utf-8", newline="\n")

        scratch = lambda n: (h.ROOT / n).read_text(encoding="utf-8", errors="replace")
        keep("C1-C2-init.txt", [found[228]])
        keep("C1-C3-spawned.txt", [scratch("spawned.txt")])
        keep("C4-C5-C6-C7-C13-move.txt", [found[309], found[469]])
        keep("C7-numbers.txt", [found[515]])
        keep("C8-batches.txt", [found[382], found[442], found[450], found[457]])
        keep("C9-C10-refusals.txt", [scratch("rows.txt"), found[327], scratch("live.txt"), scratch("lockw.txt"), scratch("sync.txt")])
        keep("C10-interrupted-copy.txt", [scratch("killed.txt")])
        keep("C11-C12-faults.txt", [scratch("faults.txt")])
        keep("C14-real-run.txt", [found[527]])
        keep("during-move.txt", [scratch("during.txt")])
        keep("boards-stopped.txt", [found[336], found[630], found[835]])
        keep("before-after.txt", [scratch("before.txt")])
