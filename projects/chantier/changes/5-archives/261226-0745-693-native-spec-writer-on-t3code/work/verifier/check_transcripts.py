"""Read-only: print what the records on this machine say for each native start of section 3.

No path is printed in full: project folders are named without the home folder.
"""

import json
from collections import Counter
from datetime import datetime
from pathlib import Path

PROJECTS = Path.home() / ".claude" / "projects"
TABLE = [
    ("b3be5b00", "agent-a8101c5517bf12a7f"),
    ("ff244635", "agent-a47f404ca070d5b90"),
    ("ff244635", "agent-aa9c52a0e9db62ba2"),
    ("6a961e37", "agent-af52c7e515931148d"),
]
HOME_PART = str(Path.home()).replace(":", "-").replace("\\", "-").replace("/", "-")


def lines(path):
    for raw in path.read_text(encoding="utf-8", errors="replace").splitlines():
        try:
            yield json.loads(raw)
        except ValueError:
            continue


def ts(value):
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def blocks(record):
    content = (record.get("message") or {}).get("content")
    return content if isinstance(content, list) else []


for session, agent in TABLE:
    print(f"=== {session} {agent}")
    metas = list(PROJECTS.glob(f"*/{session}*/subagents/**/{agent}.meta.json"))
    print("meta files found:", len(metas))
    for meta_path in metas:
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
        print("project folder:", meta_path.relative_to(PROJECTS).parts[0].replace(HOME_PART, "~"))
        print("meta:", {k: meta[k] for k in ("agentType", "requestShape", "model", "modelNotNamed", "toolUseId") if k in meta})
        records = list(lines(meta_path.with_name(f"{agent}.jsonl")))
        print("entrypoints:", dict(Counter(r.get("entrypoint") for r in records if r.get("entrypoint"))))
        replies = [r for r in records if r.get("type") == "assistant"]
        print("reply models:", dict(Counter(r["message"].get("model") for r in replies)))
        print("reply efforts:", dict(Counter(str(r.get("effort", r["message"].get("effort"))) for r in replies)))
        print("claude code versions:", sorted({r.get("version") for r in records if r.get("version")}))
        print("cwd OS:", sorted({"Windows" if ":\\" in r["cwd"] else "other" for r in records if r.get("cwd")}))
        stamps = [ts(r["timestamp"]) for r in records if r.get("timestamp")]
        print("first record:", stamps[0].isoformat(), "last:", stamps[-1].isoformat())

        parent_path = meta_path.parents[1].with_suffix(".jsonl")
        parent = list(lines(parent_path))
        use_id = meta.get("toolUseId")
        start = None
        for r in parent:
            for b in blocks(r):
                if b.get("type") == "tool_use" and b.get("id") == use_id:
                    start = ts(r["timestamp"])
                    given = b["input"]
                    print("parent call:", b["name"], {k: v for k, v in given.items() if k not in ("prompt", "description")})
                    print("parent model:", r["message"].get("model"), "entrypoint:", r.get("entrypoint"))
                    print("call at:", start.isoformat())
                if b.get("type") == "tool_result" and b.get("tool_use_id") == use_id and start:
                    end = ts(r["timestamp"])
                    print("reply to parent after s:", round((end - start).total_seconds()))
        if start:
            print("transcript ends after call, s:", round((stamps[-1] - start).total_seconds()))
        sends = []
        for r in parent:
            for b in blocks(r):
                if b.get("type") == "tool_use" and b.get("name") == "SendMessage":
                    if agent.removeprefix("agent-") in json.dumps(b.get("input")) and r.get("timestamp"):
                        sends.append(round((ts(r["timestamp"]) - start).total_seconds()))
        print("SendMessage to this agent at s after call:", sends)

print("=== all native spec-writer / spec-critic / retro-critic starts, chantier project folders, t3-code")
found = Counter()
detail = []
for meta_path in PROJECTS.glob("*/*/subagents/**/*.meta.json"):
    folder = meta_path.relative_to(PROJECTS).parts[0]
    if "chantier" not in folder:
        continue
    try:
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
    except ValueError:
        continue
    kind = meta.get("agentType", "")
    if kind.split(":")[-1] not in ("spec-writer", "spec-critic", "retro-critic"):
        continue
    transcript = meta_path.with_name(meta_path.name.replace(".meta.json", ".jsonl"))
    if not transcript.is_file():
        continue
    records = list(lines(transcript))
    entry = {r.get("entrypoint") for r in records if r.get("entrypoint")}
    if "t3-code" not in entry:
        continue
    day = next(r["timestamp"] for r in records if r.get("timestamp"))[:16]
    models = sorted({r["message"].get("model") for r in records if r.get("type") == "assistant"})
    shape = meta.get("requestShape")
    found[(folder.replace(HOME_PART, "~"), kind, shape)] += 1
    detail.append((day, kind, shape, meta.get("model"), models, meta_path.parents[1].name[:8], meta_path.name.split(".")[0]))
for key, count in sorted(found.items(), key=str):
    print(count, key)
for row in sorted(detail):
    print(row)
