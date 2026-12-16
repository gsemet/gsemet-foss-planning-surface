"""Per-request cache figures of each experiment's subagent transcript."""
import datetime as dt, glob, json, os, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent


def rows(sid):
    paths = glob.glob(os.path.expanduser(f"~/.claude/projects/*/{sid}/subagents/*.jsonl"))
    out, seen = [], {}
    for p in paths:
        for line in open(p, encoding="utf-8"):
            e = json.loads(line)
            m = e.get("message", {})
            if e.get("type") != "assistant" or not m.get("usage"):
                continue
            t = dt.datetime.fromisoformat(e["timestamp"].replace("Z", "+00:00")).timestamp()
            tools = [c.get("input", {}).get("command", c.get("name")) for c in m.get("content", []) if c.get("type") == "tool_use"]
            if m["id"] in seen:
                out[seen[m["id"]]]["tools"] += tools
                out[seen[m["id"]]]["u"] = m["usage"]
                continue
            seen[m["id"]] = len(out)
            out.append({"t": t, "u": m["usage"], "model": m.get("model"), "tools": tools})
    return out


for f in sorted(HERE.glob("*.json")):
    if sys.argv[1:] and not any(a in f.stem for a in sys.argv[1:]):
        continue
    d = json.loads(f.read_text(encoding="utf-8"))
    print(f"== {d['name']} {d['arm']} {d['model']} {d['arg']} {d['extra'] or ''} rc={d['rc']}")
    prev, tot = None, 0
    for r in rows(d["sid"]):
        u = r["u"]
        c = u.get("cache_creation") or {}
        rd, cw = u.get("cache_read_input_tokens", 0), u.get("cache_creation_input_tokens", 0)
        w5, w1 = c.get("ephemeral_5m_input_tokens", 0), c.get("ephemeral_1h_input_tokens", 0)
        inp, outp = u.get("input_tokens", 0), u.get("output_tokens", 0)
        cost = inp + 0.1 * rd + 1.25 * w5 + 2 * w1 + 5 * outp
        tot += cost
        gap = r["t"] - prev if prev else 0
        prev = r["t"]
        print(f"  gap={gap:6.0f}s in={inp:6} read={rd:7} w5m={w5:6} w1h={w1:6} out={outp:5} units={cost:8.0f}  {'; '.join(map(str, r['tools']))[:45]}")
    print(f"  TOTAL units={tot:.0f}")
    try:
        o = json.loads(d["out"])
        print("  claude total_cost_usd", round(o.get("total_cost_usd", 0), 4),
              {k: round(v.get("costUSD", 0), 4) for k, v in o.get("modelUsage", {}).items()})
    except ValueError:
        print("  no result json:", d["out"][:200], d["err"][:300])
