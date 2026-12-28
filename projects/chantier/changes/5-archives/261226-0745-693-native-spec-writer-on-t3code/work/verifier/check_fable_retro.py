"""Read-only: the native retro critics on Fable 5.2 with entrypoint t3-code, on this machine."""

import json
from collections import Counter
from pathlib import Path

PROJECTS = Path.home() / ".claude" / "projects"
HOME_PART = str(Path.home()).replace(":", "-").replace("\\", "-").replace("/", "-")


def lines(path):
    for raw in path.read_text(encoding="utf-8", errors="replace").splitlines():
        try:
            yield json.loads(raw)
        except ValueError:
            continue


for meta_path in sorted(PROJECTS.glob("*/*/subagents/**/*.meta.json")):
    folder = meta_path.relative_to(PROJECTS).parts[0]
    if "chantier" not in folder:
        continue
    meta = json.loads(meta_path.read_text(encoding="utf-8"))
    if meta.get("agentType") != "chantier:retro-critic":
        continue
    records = list(lines(meta_path.with_name(meta_path.name.replace(".meta.json", ".jsonl"))))
    replies = [r for r in records if r.get("type") == "assistant"]
    models = dict(Counter(r["message"].get("model") for r in replies))
    if "claude-fable-5-2" not in models:
        continue
    entry = dict(Counter(r.get("entrypoint") for r in records if r.get("entrypoint")))
    print("---", folder.replace(HOME_PART, "~"), meta_path.parents[1].name[:8], meta_path.name.split(".")[0])
    print("meta:", {k: meta.get(k) for k in ("agentType", "requestShape", "model")})
    print("entrypoints:", entry, "reply models:", models)
    for r in lines(meta_path.parents[1].with_suffix(".jsonl")):
        content = (r.get("message") or {}).get("content")
        for b in content if isinstance(content, list) else []:
            if b.get("type") == "tool_use" and b.get("id") == meta.get("toolUseId"):
                print("parent call:", b["name"], {k: v for k, v in b["input"].items() if k not in ("prompt", "description")})
                print("at:", r.get("timestamp"), "parent model:", r["message"].get("model"), "entrypoint:", r.get("entrypoint"))
    finals = [r for r in replies if any(b.get("type") == "text" for b in r["message"].get("content", []))]
    if finals:
        text = next(b["text"] for b in finals[-1]["message"]["content"] if b.get("type") == "text")
        print("last reply starts:", text[:90].replace("\n", " | ").replace(str(Path.home()), "~"))
