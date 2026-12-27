"""Question 2: the first call's parts, in characters and in tokens (the fit of fit.py), mean per role; what the host adds at the second call."""
import re, statistics as st
from lib import *
FIT = {"claude-sonnet-5-5": (.3443, .3498, 1600), "claude-sonnet-5-6": (.3307, .3668, 1478), "claude-opus-5-6": (.322, .3697, 1859), "claude-opus-5-5": (.342, .3513, 1531), "claude-fable-5-2": (.3427, .3513, 1574)}
OWN = {"Agent", "Bash", "PowerShell", "Read", "Edit", "Write", "Grep", "Glob", "SendMessage", "Monitor", "TaskStop"}
def ln(x): return len(json.dumps(x, ensure_ascii=False))
def group(name):
    if name in OWN: return "tools: in the Driver's agent file" if name != "PowerShell" else "tools: PowerShell"
    if "rtifact" in name or "Claude_Docs" in name: return "tools: Artifact(s) and Claude Docs"
    return "tools: others of the host (" + ("T3 Code" if "t3-code" in name else "Claude Code") + ")"
def split(a):
    """Counter of characters by part for the first call, and one for what the host adds at the second."""
    out, late = Counter(), Counter(); seen = 0; mid = None
    for line in open(a["paths"][0], encoding="utf-8"):
        try: r = json.loads(line)
        except ValueError: continue
        t = r.get("type")
        if t == "assistant" and r["message"].get("usage"):
            if r["message"]["id"] != mid: seen += 1; mid = r["message"]["id"]
            if seen == 2: break
            continue
        c = out if seen == 0 else late
        if t == "api-request-shape" and seen == 0:
            for i, s in enumerate(r["shape"]["system"]): c["system prompt"] += len(s.get("text", ""))
            for x in r["shape"]["tools"]:
                if not x.get("defer_loading"): c[group(x["name"])] += ln(x)
        elif t == "api-request-blob":
            for x in (r["message"].get("content") or []) if isinstance(r["message"].get("content"), list) else []:
                if x.get("type") == "tool_addition": c[group(x["tool"]["definition"]["name"])] += ln(x)
                elif x.get("type") == "text": c["_text"] += len(x["text"])
        elif t == "attachment":
            at = r["attachment"]; k = at["type"]; size = sum(len(x) if isinstance(x, str) else len(x.get("text", "") or json.dumps(x)) for x in (r.get("rendered") or []))
            if not size: continue
            if k == "agent_listing_delta":
                for ty, li in zip(at["addedTypes"], at["addedLines"]):
                    c["agent list: " + ("chantier's 18" if ty.startswith("chantier:") else "others")] += len(li) + 1
            elif k == "skill_listing":
                cur = "others"
                for li in at["content"].splitlines():
                    m = re.match(r"- ([\w-]+(?::[\w-]+)?):", li)
                    if m: cur = "chantier's 5" if m[1].startswith("chantier:") else "anthropic-skills" if m[1].startswith("anthropic-skills") else "others"
                    c["skill list: " + cur] += len(li) + 1
            elif k == "instructions":
                for f in at["files"]:
                    n = len(f.get("content") or "")
                    c["memory index (MEMORY.md)" if f.get("type") == "AutoMem" else "project instructions (AGENTS.md)" if f.get("type") == "Project" else "user instructions"] += n
            elif k == "deferred_tools_delta": c["names of deferred tools"] += size
            elif k == "mcp_instructions_delta": c["MCP servers' instructions"] += size
    for c in (out, late):
        known = sum(v for k, v in c.items() if k != "_text" and not k.startswith("tools") and k != "system prompt")
        if c["_text"]: c["prompt, environment, git status, dates, wrappers"] = max(0, c["_text"] - known)
        del c["_text"]
    return out, late
if __name__ == "__main__":
    data = everything()
    for g in ("run13", "batch37"):
        for role in ("cr-driver", "foreman", "stack-driver", "coder", "verifier", "inspector", "spec-writer"):
            A = [a for a in data[g] if a["role"] == role and a["shape"] and a["calls"][0]["model"] in FIT]
            if not A: continue
            parts = [split(a) for a in A]
            print(f"## {g} {role}: {len(A)} agents, first call mean {st.mean(a['calls'][0]['ctx'] for a in A):,.0f}, second mean {st.mean(a['calls'][1]['ctx'] for a in A if len(a['calls'])>1):,.0f}")
            kt, kx, k0 = FIT[A[0]["calls"][0]["model"]]
            keys = sorted({k for p in parts for c in p for k in c}, key=lambda k: -sum(p[0][k] for p in parts))
            tot = k0; tl = 0
            for k in keys:
                ch = st.mean(p[0][k] for p in parts); lt = st.mean(p[1][k] for p in parts); f = kt if k.startswith("tools") else kx
                tot += ch * f; tl += lt * f
                print(f"| {k} | {ch:,.0f} | {ch*f:,.0f} | {lt*f:,.0f} |")
            print(f"| constant | | {k0:,} | |\n| sum of the parts | | {tot:,.0f} | {tl:,.0f} |")
