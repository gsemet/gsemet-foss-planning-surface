"""Other levers on the recorded calls: spec-writers as native subagents, no AGENTS.md in a worker, an earlier compaction, calls that hold one small thing."""
import math, statistics as st
from lib import *
from levers import lost, rate, T, prefix
from q3 import key, REAL_OTHER
data = everything()
R = data["batch37"]
# 1. spec-writers: thread -> native foreground subagent
A = [a for a in R if a["role"] == "spec-writer"]
first = 1859 + (2700 + 16805 + 6223 + 8000) * .3697 + 22336 * .322
old = new = 0.0; m = 0
for a in A:
    prev = None; D = a["calls"][0]["ctx"] - first
    for c in a["calls"]:
        r = rate(c); old += sum(c["usd"]); o = c["tokens"][4] * r[4] / 1e6
        if prev is None: new += first * r[1] / 1e6 + o
        else:
            x = lost(prev, c); w = sum(c["tokens"][1:3]) - x; base = max(0, c["ctx"] - w - D); gap = (T(c["t"]) - T(prev["t"])).total_seconds() / 60
            m += gap > 5; new += base * (r[1] if gap > 5 or x else r[3]) / 1e6 + w * r[1] / 1e6 + o
        prev = c
print(f"spec-writers: {len(A)} threads, first call {st.mean(a['calls'][0]['ctx'] for a in A):,.0f} -> {first:,.0f}; {old/len(A):.2f} -> {new/len(A):.2f} dollars each ({m} waits over 5 min), {(old-new)/16:.3f} per CR of the batch at {len(A)/16:.1f} per CR")
# 2. AGENTS.md left out of a worker (omitClaudeMd), by role
for role in ("coder", "verifier", "inspector", "conflict-resolver"):
    print("omit AGENTS.md:", role, round(prefix([a for a in R if a["role"] == role], 16802 * .3668, False) / 16, 3), "per CR")
# 3. an earlier compaction
for role in ("foreman", "stack-driver"):
    a = max((x for x in R if x["role"] == role), key=lambda x: len(x["calls"]))
    for trigger in (267_000, 167_000, 117_000):
        off = 0; cost = 0.0; comp = 0; ctxs = []; prev = None; restart = 62_000
        for c in a["calls"]:
            r = rate(c)
            if prev is not None and c["ctx"] < prev["ctx"] * .8: off = 0; comp += 1; cost += (prev_ctx * r[3] + 4000 * r[4] + 35_000 * r[2]) / 1e6  # the recorded compaction
            ctx = c["ctx"] - off
            if ctx > trigger and trigger < 267_000:
                off += ctx - restart; comp += 1; cost += (ctx * r[3] + 4000 * r[4] + 35_000 * r[2]) / 1e6; ctx = restart
            w = min(sum(c["tokens"][1:3]), ctx) if prev is None or not (c["ctx"] < prev["ctx"] * .8) else 0
            cost += ((ctx - w) * r[3] + w * r[2] + c["tokens"][4] * r[4]) / 1e6
            ctxs.append(ctx); prev = c; prev_ctx = ctx
        print(f"{role}: compaction at {trigger:,}: {comp} compactions, mean context {st.mean(ctxs):,.0f}, {cost:.2f} dollars, {cost/16:.3f} per CR")
# 4. calls that hold one small thing
for g, crs in (("run13", 5), ("batch37", 16)):
    for role in ("cr-driver", "foreman", "stack-driver"):
        c_ = Counter(); d = Counter()
        for a in data[g]:
            if a["role"] != role: continue
            for c in a["calls"]:
                names = {t["name"].replace("mcp__t3-code__", "t3:") for t in c["tools"]}; money = sum(c["usd"][3:]) if c["usd"] else 0
                k = None
                if names and names <= {"ToolSearch", "t3:orchestrator_capabilities"}: k = "only ToolSearch or orchestrator_capabilities"
                elif names == {"t3:t3_background_wait"}: k = "only t3_background_wait"
                elif not names: k = "text only (ends a turn or speaks)"
                elif names == {"Read"} and len(c["tools"]) == 1: k = "one Read"
                elif names and all(t["chantier"] and not REAL_OTHER(t["other"]) and {key(x["words"], x["plain"]) for x in t["chantier"]} <= {"brief", "phase", "note", "round", "help", "host start-driver"} and any(x["words"][:1] == ["brief"] for x in t["chantier"]) for t in c["tools"]): k = "brief (with note, phase, round) and nothing else"
                elif names == {"Agent"}: k = "Agent alone"
                if k: c_[k] += 1; d[k] += money
        print(g, role, {k: f"{v/crs:.1f} per CR, ${d[k]/crs:.3f}" for k, v in c_.most_common()})
