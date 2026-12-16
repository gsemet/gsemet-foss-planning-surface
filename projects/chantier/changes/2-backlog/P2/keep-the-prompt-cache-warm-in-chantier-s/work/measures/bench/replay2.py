"""Replay real chantier transcripts in USD: what a cache-warm wait, a 1 h TTL, a lighter context and fewer passes would change."""
import collections, datetime as dt, glob, json, os, re, sys, time

DAYS = float(sys.argv[1]) if len(sys.argv) > 1 else 10
# input, write 5m, write 1h, read, output, USD per M (chantier costs/transcripts.py)
P = {"claude-opus-5-5": (4, 5, 8, .2, 20), "claude-sonnet-5-5": (2, 2.5, 4, .1, 10),
     "claude-fable-5-2": (8, 10, 16, .2, 40), "claude-haiku-5-5": (.1, .125, .2, .01, .5)}
FIRST = re.compile(r"chantier ([a-z-]+) for ")
SLICE, PING_OUT, PING_NEW = int(os.environ.get("SLICE", 255)), 170, 190  # measured by the bench, checked below


def text_of(c):
    return c if isinstance(c, str) else " ".join(x.get("text", "") for x in c or [] if isinstance(x, dict))


def when(e):
    return dt.datetime.fromisoformat(e["timestamp"].replace("Z", "+00:00")).timestamp()


def sessions():
    cutoff = time.time() - DAYS * 86400
    for path in glob.glob(os.path.expanduser("~/.claude/projects") + "/**/*.jsonl", recursive=True):
        if os.path.getmtime(path) < cutoff or "bench" in path:
            continue
        ev = []
        for line in open(path, encoding="utf-8", errors="replace"):
            try:
                e = json.loads(line)
            except ValueError:
                continue
            if e.get("type") in ("user", "assistant") and e.get("timestamp"):
                ev.append(e)
        role = first = None
        for e in ev[:40]:
            if e["type"] == "user":
                first = text_of(e.get("message", {}).get("content"))
                m = FIRST.search(first[:600])
                if m:
                    role = m.group(1)
                    break
        if role:
            yield role, first, ev


def requests(ev):
    """One row per request: time, usage, model, and the tool calls that filled the wait before it."""
    seen, rows, uses, done = {}, [], {}, []
    for e in ev:
        m = e.get("message", {})
        content = m.get("content") if isinstance(m.get("content"), list) else []
        for part in content:
            if part.get("type") == "tool_result" and part.get("tool_use_id") in uses:
                name, t0, args = uses[part["tool_use_id"]]
                done.append((name, when(e) - t0, args))
        if e["type"] != "assistant" or m.get("model") not in P:
            continue
        for part in content:
            if part.get("type") == "tool_use":
                uses[part["id"]] = (part["name"], when(e), part.get("input", {}))
        if m["id"] in seen:
            seen[m["id"]]["u"] = m["usage"]
            continue
        row = {"t": when(e), "u": m["usage"], "model": m["model"], "before": done}
        done = []
        seen[m["id"]] = row
        rows.append(row)
    return rows


def parts(u):
    c = u.get("cache_creation") or {}
    w5, w1 = c.get("ephemeral_5m_input_tokens", 0), c.get("ephemeral_1h_input_tokens", 0)
    if not c:
        w5 = u.get("cache_creation_input_tokens", 0)
    return u.get("input_tokens", 0), u.get("cache_read_input_tokens", 0), w5, w1, u.get("output_tokens", 0)


def price(model, inp, rd, w5, w1, out):
    p = P[model]
    return (inp * p[0] + w5 * p[1] + w1 * p[2] + rd * p[3] + out * p[4]) / 1e6
