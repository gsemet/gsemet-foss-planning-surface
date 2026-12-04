"""Re-read the transcript lines `evidence/effort-inheritance.md` cites; print no path of the user."""

import json
from pathlib import Path

ROOT = Path.home() / ".claude" / "projects"
RUNS = {
    "e4bc3800-9716-4cab-b424-04c15097cd4c": [
        ("agent-aa8eb946f97252856", 14),
        ("agent-afaeafdb4d8757a7d", 14),
    ],
    "e69a87b3-0fdd-4719-85c1-f0168da0fd96": [
        ("agent-a658e34284c839d56", 14),
        ("agent-ad457d5db8400a4c0", 14),
    ],
    "3e7f04f5-8b27-4779-8e18-88294252f647": [(None, 22), ("agent-a60ac306d5eb0951f", 14)],
    "922b86e2-97a6-41f9-a78b-3aa99a20b323": [("agent-ac38050106a2e997f", 14)],
}


def rows(path: Path) -> list[dict]:
    return [json.loads(x) for x in path.read_bytes().decode("utf-8").rstrip(chr(10)).split(chr(10))]


def summary(path: Path) -> str:
    seen = rows(path)
    efforts = sorted({r["effort"] for r in seen if isinstance(r.get("effort"), str)})
    models = sorted(
        {r["message"]["model"] for r in seen if r.get("type") == "assistant" and "model" in r["message"]}
    )
    first = next((i for i, r in enumerate(seen, 1) if "effort" in r), None)
    versions = sorted({r["version"] for r in seen if "version" in r})
    meta = path.with_suffix("").with_suffix(".meta.json")
    extra = ""
    if meta.is_file():
        data = json.loads(meta.read_text("utf-8"))
        extra = " meta=" + json.dumps({k: data.get(k) for k in ("agentType", "spawnDepth", "model")})
    return f"efforts={efforts} first-line={first} models={models} version={versions}{extra}"


for session, cited in RUNS.items():
    found = sorted(ROOT.glob(f"*/{session}.jsonl")) + sorted(ROOT.glob(f"*/{session}"))
    folders = {p.parent for p in found}
    print(f"session {session}: {len(folders)} project folder(s)")
    for folder in folders:
        main = folder / f"{session}.jsonl"
        for agent, line in cited:
            path = main if agent is None else folder / session / "subagents" / f"{agent}.jsonl"
            name = "<session>.jsonl" if agent is None else f"<session>/subagents/{agent}.jsonl"
            if not path.is_file():
                print(f"  {name}: MISSING")
                continue
            row = rows(path)[line - 1]
            msg = row.get("message") or {}
            print(f"  {name}:{line} type={row.get('type')} effort={row.get('effort')} model={msg.get('model')}")
            print(f"    whole file: {summary(path)}")
        # the Agent calls that started the probe's subagents: effort and model passed, or none
        calls = [main] if main.is_file() else []
        calls += sorted((folder / session / "subagents").glob("agent-*.jsonl"))
        wanted = {a for a, _ in cited if a}
        if session.startswith("922b"):
            calls = [p for p in calls if "576" in p.read_text("utf-8", errors="replace")[:4000] or p == main]
        for path in calls:
            for i, row in enumerate(rows(path), 1):
                result = row.get("toolUseResult")
                if isinstance(result, dict) and result.get("agentId"):
                    if "agent-" + result["agentId"] not in wanted:
                        continue
                    use = next(
                        (c.get("tool_use_id") for c in row["message"]["content"] if isinstance(c, dict)),
                        None,
                    )
                    for other in rows(path):
                        content = (other.get("message") or {}).get("content")
                        for block in content if isinstance(content, list) else []:
                            if block.get("type") == "tool_use" and block.get("id") == use:
                                given = block.get("input", {})
                                kept = {k: given.get(k) for k in ("subagent_type", "model", "effort")}
                                who = "session" if path == main else path.stem
                                print(
                                    f"  started agent-{result['agentId']} by {who} (line {i}, "
                                    f"parent effort={other.get('effort')}): {json.dumps(kept)}"
                                )
