"""Per-request cache figures of the Claude subagents and T3 child sessions whose first prompt says BENCH <nonce>."""
import datetime as dt, glob, json, os, re, sys, time

ROOT = os.path.expanduser("~/.claude/projects")
MARK = re.compile(r"BENCH ((?:n|c|sub)-[a-z0-9-]+)")


def scan():
    for p in glob.glob(ROOT + "/**/*.jsonl", recursive=True):
        if os.path.getmtime(p) < time.time() - 48 * 3600:
            continue
        name, rows, seen = None, [], {}
        for line in open(p, encoding="utf-8", errors="replace"):
            try:
                e = json.loads(line)
            except ValueError:
                continue
            m = e.get("message") or {}
            c = m.get("content")
            if e.get("type") == "user" and name is None:
                text = c if isinstance(c, str) else " ".join(x.get("text", "") for x in c or [] if isinstance(x, dict))
                found = MARK.search(text)
                if found and "delegate_task" not in text:
                    name = found.group(1)
            u = m.get("usage")
            if e.get("type") != "assistant" or not u:
                continue
            tools = [str(x.get("input", {}).get("command", x.get("name")))[-32:] for x in c or [] if x.get("type") == "tool_use"]
            if m["id"] in seen:
                seen[m["id"]].update(u=u)
                seen[m["id"]]["tools"] += tools
                continue
            row = {"t": dt.datetime.fromisoformat(e["timestamp"].replace("Z", "+00:00")).timestamp(), "u": u, "tools": tools, "model": m.get("model")}
            seen[m["id"]] = row
            rows.append(row)
        if name and rows:
            yield name, p, rows


for name, p, rows in sorted(scan()):
    if sys.argv[1:] and not any(a in name for a in sys.argv[1:]):
        continue
    print(f"== {name} {rows[0]['model']} {'subagent' if 'subagents' in p else 'session'}")
    prev = None
    for r in rows:
        u = r["u"]
        c = u.get("cache_creation") or {}
        print(f"  gap={r['t'] - prev if prev else 0:6.0f}s in={u.get('input_tokens', 0):6} read={u.get('cache_read_input_tokens', 0):7} "
              f"w5m={c.get('ephemeral_5m_input_tokens', 0):6} w1h={c.get('ephemeral_1h_input_tokens', 0):6} out={u.get('output_tokens', 0):5}  {'; '.join(r['tools'])}")
        prev = r["t"]
