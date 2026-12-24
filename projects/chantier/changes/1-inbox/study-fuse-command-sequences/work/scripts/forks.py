"""How T3 Code's copies of one session relate: files per session, message ids shared, the union against the largest file."""
from lib import *
mains = defaultdict(list)
for path in (PROJECTS / REAL).glob("*.jsonl"):
    first, when, uid = head(path)
    if when and when >= "2026-12-18T16:41":
        mains[when].append((path, role_of(first, None)))
for when, g in sorted(mains.items()):
    if len(g) < 2: continue
    ids = []
    for path, _ in g:
        s = set()
        for l in open(path, encoding="utf-8"):
            if '"assistant"' in l:
                r = json.loads(l)
                if r.get("type") == "assistant" and (r["message"].get("usage") and r["message"].get("model") != "<synthetic>"): s.add(r["message"]["id"])
        ids.append(s)
    u = set().union(*ids)
    subs = Counter(p.name for path, _ in g for p in path.with_suffix("").glob("subagents/agent-*.jsonl"))
    print(when, g[0][1], "files", len(g), "union", len(u), "largest", max(map(len, ids)), "sum", sum(map(len, ids)), "subagent files", len(subs), "seen in", sum(subs.values()))
