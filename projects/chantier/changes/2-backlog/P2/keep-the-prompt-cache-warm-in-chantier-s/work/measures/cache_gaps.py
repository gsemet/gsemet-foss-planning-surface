"""Measure prompt-cache expiries in chantier agents' Claude transcripts (read-only)."""
import collections
import datetime as dt
import glob
import json
import os
import re
import sys
import time

ROOT = os.path.expanduser("~/.claude/projects")
DAYS = float(sys.argv[1]) if len(sys.argv) > 1 else 10
FIRST = re.compile(r"chantier ([a-z-]+) for ")


def text_of(content):
    if isinstance(content, str):
        return content
    return " ".join(c.get("text", "") for c in content or [] if isinstance(c, dict))


def ts(e):
    return dt.datetime.fromisoformat(e["timestamp"].replace("Z", "+00:00")).timestamp()


def role_of(events):
    for e in events[:40]:
        if e.get("type") == "user":
            m = FIRST.search(text_of(e.get("message", {}).get("content"))[:600])
            if m:
                return m.group(1)
    return None


stats = collections.defaultdict(lambda: collections.Counter())
causes = collections.defaultdict(lambda: collections.Counter())
cutoff = time.time() - DAYS * 86400
for path in glob.glob(ROOT + "/**/*.jsonl", recursive=True):
    if os.path.getmtime(path) < cutoff:
        continue
    events = []
    with open(path, encoding="utf-8", errors="replace") as f:
        for line in f:
            try:
                e = json.loads(line)
            except ValueError:
                continue
            if e.get("type") in ("user", "assistant") and e.get("timestamp"):
                events.append(e)
    role = role_of(events)
    if not role:
        continue
    seen = set()
    prev = None  # (time, context, model)
    between = []  # events since the previous request
    s = stats[role]
    s["sessions"] += 1
    for e in events:
        msg = e.get("message", {})
        u = msg.get("usage") if e["type"] == "assistant" else None
        if not u or "claude" not in str(msg.get("model", "")):
            between.append(e)
            continue
        if msg.get("id") in seen:
            between.append(e)
            continue
        seen.add(msg.get("id"))
        cr = u.get("cache_read_input_tokens", 0)
        cw = u.get("cache_creation_input_tokens", 0)
        det = u.get("cache_creation") or {}
        w5 = det.get("ephemeral_5m_input_tokens", 0)
        w1 = det.get("ephemeral_1h_input_tokens", 0)
        inp = u.get("input_tokens", 0)
        out = u.get("output_tokens", 0)
        now = ts(e)
        s["requests"] += 1
        s["w5"] += w5
        s["w1"] += w1
        s["cost"] += inp + 0.1 * cr + 1.25 * w5 + 2 * w1 + 5 * out
        if prev:
            gap = now - prev[0]
            ctx = prev[1]
            if gap > 300:
                s["long_gaps"] += 1
                lost = max(0, ctx - cr)
                if lost > 0.5 * ctx and msg.get("model") == prev[2]:
                    excess = lost * 1.15
                    pings = int(gap // 270)
                    ping = 0.1 * ctx + 5 * 200
                    s["misses"] += 1
                    s["excess"] += excess
                    s["miss_ctx"] += ctx
                    b = "<10m" if gap < 600 else "10-30m" if gap < 1800 else "30-60m" if gap < 3600 else ">60m"
                    s["gap " + b] += 1
                    # keep-alive with a cap of 10 pings per wait, only where the model is waiting
                    if pings <= 10:
                        saved = excess - pings * ping
                    else:
                        saved = -10 * ping
                    # what was running during the gap
                    uses, results_t, kind = {}, {}, None
                    for b_ in between + ([prev_evt] if prev_evt else []):
                        c = b_.get("message", {}).get("content")
                        for part in c if isinstance(c, list) else []:
                            if part.get("type") == "tool_use":
                                uses[part["id"]] = (part["name"], ts(b_), part.get("input", {}))
                            if part.get("type") == "tool_result":
                                results_t[part.get("tool_use_id")] = ts(b_)
                    longest = 0
                    for i, (name, t0, args) in uses.items():
                        d = results_t.get(i, t0) - t0
                        if d > longest and d > 0.6 * gap:
                            longest = d
                            cmd = str(args.get("command", ""))
                            if name in ("Bash", "PowerShell"):
                                m = re.search(r"\b(just [\w-]+|chantier[^;&|]*? (gate|lease|watch)\b|gh (pr|run) \w+|pytest|npm \w+|uv run \w+)", cmd)
                                kind = "shell: " + (m.group(1)[-30:] if m else "other")
                            else:
                                kind = "tool: " + name
                    if not kind:
                        kind = "idle (turn ended, woken later)"
                    causes[role][kind] += excess
                    if kind.startswith("shell"):
                        s["saved_shell"] += saved
                    elif kind.startswith("tool"):
                        s["saved_tool"] += saved
                    else:
                        s["saved_idle"] += saved
        prev = (now, inp + cr + cw, msg.get("model"))
        prev_evt = e
        between = []

M = 1e6
print(f"last {DAYS} days; cost in M input-token equivalents (read 0.1, write 5m 1.25, 1h 2, out 5)")
tot = collections.Counter()
for role, s in sorted(stats.items(), key=lambda kv: -kv[1]["cost"]):
    tot.update(s)
    print(f"{role:18} n={s['sessions']:4} req={s['requests']:6} cost={s['cost']/M:7.1f} "
          f"w5={s['w5']/M:6.1f} w1={s['w1']/M:5.1f} misses={s['misses']:4} excess={s['excess']/M:6.1f} "
          f"({100*s['excess']/max(1,s['cost']):4.1f}%) gaps: <10m {s['gap <10m']}, 10-30m {s['gap 10-30m']}, "
          f"30-60m {s['gap 30-60m']}, >60m {s['gap >60m']}")
print(f"TOTAL cost={tot['cost']/M:.1f} excess={tot['excess']/M:.1f} ({100*tot['excess']/max(1,tot['cost']):.1f}%) "
      f"keep-alive net saving: shell waits {tot['saved_shell']/M:.1f}, other tool waits {tot['saved_tool']/M:.1f}, idle {tot['saved_idle']/M:.1f}")
allc = collections.Counter()
for r, c in causes.items():
    allc.update(c)
print("causes of expiry (excess M):")
for k, v in allc.most_common(15):
    print(f"  {v/M:6.2f}  {k}")
print("by role:")
for r, c in causes.items():
    print(" ", r, {k: round(v / M, 2) for k, v in c.most_common(4)})
