"""Question 5: dollars per CR of each lever, simulated on the recorded calls."""
import statistics as st, math
from datetime import datetime
from lib import *
def T(x): return datetime.fromisoformat(x.replace("Z", "+00:00"))
def rate(c): return costs._price(c["model"], c["ctx"], PRICES)
def lost(prev, c):
    w = sum(c["tokens"][1:3]); x = min(max(0, min(prev["ctx"], c["ctx"]) - c["tokens"][3]), w)
    return x if x > 3000 else 0
def prefix(agents, tokens, shared):
    """Dollars of `tokens` standing in the prefix of every call: written at the first (read when the part is shared by all sessions), read after, written again after a loss."""
    d = 0.0
    for a in agents:
        prev = None
        for c in a["calls"]:
            r = rate(c); w = r[2] if c["tokens"][2] else r[1]
            d += tokens / 1e6 * ((r[3] if shared else w) if prev is None else w if lost(prev, c) else r[3]); prev = c
    return d
DRV = ("cr-driver", "stack-driver", "foreman"); WRK = ("coder", "verifier", "inspector", "conflict-resolver", "investigator", "debugger")
def main():
    data = everything()
    for g, crs, tk, tx in (("run13", 5, .3443, .3498), ("batch37", 16, .3307, .3668)):
        ag = data[g]; pick = lambda roles: [a for a in ag if a["role"] in roles]
        print(f"## {g}: dollars per CR", "total per CR", round(sum(usd(a["calls"]) for a in ag) / crs, 2), {r: round(sum(usd(a["calls"]) for a in pick((r,))) / crs, 3) for r in dict.fromkeys(a["role"] for a in ag)})
        # 1. the workers' waits
        now = new = 0.0; n = cut = extra = 0; hit = set(); byrole = Counter()
        for a in pick(WRK):
            prev = None
            for c in a["calls"]:
                if prev:
                    L = lost(prev, c); gap = (T(c["t"]) - T(prev["t"])).total_seconds() / 60
                    if L and gap > 5 and not c["woke"]:
                        r = rate(c); n += 1; hit.add(a["what"])
                        d = L * (r[1] - r[3]) / 1e6; k = math.ceil(gap / 4.5) - 1
                        e = k * (c["ctx"] * r[3] + 250 * r[1] + 150 * r[4]) / 1e6
                        now += d; new += e; extra += k; byrole[a["role"]] += d - e
                        cut += any("did not complete within" in (t["result"] or "") or "moved to the background" in (t["result"] or "") for t in prev["tools"])
                prev = c
        print(f"worker waits over 5 min: {n} waits in {len(hit)} CRs, {cut} of them cut by the 10-minute limit; lost {now/crs:.3f}, with waits of 4.5 min {new/crs:.3f} ({extra} more calls), net {(now-new)/crs:.3f} per CR", {k: round(v / crs, 3) for k, v in byrole.items()})
        # 2. parts of the prefix
        P = lambda name, roles, t, shared: print(f"{name} | {t:,.0f} tokens | {prefix(pick(roles), t, shared)/crs:.3f} per CR | on one Driver session {prefix(pick(('cr-driver',)), t, shared)/len(pick(('cr-driver',))):.3f}" if "cr-driver" in roles else f"{name} | {t:,.0f} tokens | {prefix(pick(roles), t, shared)/crs:.3f} per CR")
        P("project AGENTS.md, all roles", DRV + WRK, (16802 if g == "batch37" else 753) * tx, False)
        P("each 1,000 tokens of AGENTS.md, all roles", DRV + WRK, 1000, False)
        P("each 1,000 tokens of a thread's messages, Drivers", ("cr-driver",), 1000, False)
        P("memory index, all roles", DRV + WRK, 6170 * tx if g == "batch37" else 0, False)
        P("PowerShell tool, workers", WRK, (10407 if g == "batch37" else 10195) * tk, True)
        P("PowerShell tool, threads", DRV, (10407 if g == "batch37" else 10195) * tk, True)
        P("Claude Code tools a Driver's agent file does not list, threads", DRV, 22979 * tk, True)
        P("skill list: claude.ai's anthropic-skills, threads", DRV, 10217 * tx, False)
        P("skill list: others of the machine, threads", DRV, 8647 * tx, False)
        P("skill list: chantier's 5, threads", DRV, 1754 * tx, False)
        P("agent list: chantier's 18, threads", DRV, 6307 * tx, False)
        P("agent list: others, threads", DRV, 5725 * tx, False)
        P("names of deferred tools, threads", DRV, 4859 * tx, False)
        P("MCP servers' instructions, workers", WRK, 5630 * tx if g == "run13" else 2229 * tx, False)
        P("Artifact and Claude Docs tools, threads", DRV, (27445 + 9100 if g == "run13" else 2232) * tk, False)
        # 3. a native background subagent as the Driver
        first = {"run13": 1600 + (2700 + 753 + 6000) * .3498 + 42361 * .3443, "batch37": 1478 + (2700 + 16802 + 6170 + 8000) * .3668 + 42361 * .3307}[g]
        for slices in (False, True):
            old = new = rew = 0.0; m = 0; firsts = []
            for a in pick(("cr-driver",)):
                prev = None; D0 = a["calls"][0]["ctx"] - first; firsts.append(a["calls"][0]["ctx"]); second = a["calls"][1]["ctx"] - a["calls"][0]["ctx"]
                late = {"run13": 4684 - 1969, "batch37": 1378 - 818}[g]; D = D0 + max(0, late)
                for c in a["calls"]:
                    r = rate(c); old += sum(c["usd"]); o = c["tokens"][4] * r[4] / 1e6
                    if prev is None: new += first * r[1] / 1e6 + o
                    else:
                        gap = (T(c["t"]) - T(prev["t"])).total_seconds() / 60; w = sum(c["tokens"][1:3]) - lost(prev, c)
                        base = c["ctx"] - w - D
                        shell = all(t["command"] for t in prev["tools"]) and not c["woke"]
                        if gap > 5 and not (slices and shell): x = base * r[1] / 1e6; rew += x; m += 1
                        else: x = base * r[3] / 1e6 + ((math.ceil(gap / 4.5) - 1) * (base * r[3] + 250 * r[1] + 150 * r[4]) / 1e6 if gap > 5 else 0)
                        new += x + max(0, w - (late if prev is a["calls"][0] else 0)) * r[1] / 1e6 + o
                    prev = c
            print(f"native Driver, first call {first:,.0f} instead of {st.mean(firsts):,.0f}, waits {'cut at 4.5 min' if slices else 'as today'}: {old/crs:.3f} -> {new/crs:.3f} per CR ({m} rewrites, {rew/crs:.3f})")
        # 4. bookkeeping: what note, phase and lease cost in tokens
        out = res = cnt = 0
        for a in pick(("cr-driver",)):
            for i, c in enumerate(a["calls"]):
                left = len(a["calls"]) - i - 1
                for t in c["tools"]:
                    for x in t["chantier"]:
                        if x["words"] and x["words"][0] in ("note", "phase"):
                            ch = len(" ".join(x["plain"])) + 12; cnt += 1; tok = ch * tx; r = rate(c)
                            out += tok * (r[4] + r[2] + left * r[3]) / 1e6
        print(f"note and phase in Drivers: {cnt/crs:.1f} per CR, their text costs {out/crs:.4f} dollars per CR (written once as output, once in the cache, then re-read)")
        # 5. Agent prompts typed again by a Driver
        p = q = 0.0
        for a in pick(("cr-driver", "stack-driver")):
            for c in a["calls"]:
                for t in c["tools"]:
                    if t["name"] == "Agent": q += 1; p += len(str(t["args"].get("prompt") or "")) * tx * rate(c)[4] / 1e6
        print(f"worker prompts written by the Drivers: {q/crs:.1f} per CR, {p/crs:.4f} dollars of output per CR")


if __name__ == "__main__":
    main()
