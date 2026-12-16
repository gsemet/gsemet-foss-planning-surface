"""Cache hit rate and expiries of cr-driver transcripts, split by the TTL they write."""
import collections, datetime as dt, glob, json, os, re, time
FIRST = re.compile(r"chantier cr-driver for ")
tot = collections.defaultdict(collections.Counter)
for p in glob.glob(os.path.expanduser("~/.claude/projects") + "/**/*.jsonl", recursive=True):
    if os.path.getmtime(p) < time.time() - 10 * 86400:
        continue
    ev = []
    for line in open(p, encoding="utf-8", errors="replace"):
        try:
            e = json.loads(line)
        except ValueError:
            continue
        if e.get("type") in ("user", "assistant") and e.get("timestamp"):
            ev.append(e)
    if not any(e["type"] == "user" and FIRST.search(str(e.get("message", {}).get("content"))[:600]) for e in ev[:40]):
        continue
    rows, seen = [], set()
    for e in ev:
        m = e.get("message", {})
        u = m.get("usage") if e["type"] == "assistant" else None
        if not u or m.get("id") in seen:
            continue
        seen.add(m.get("id"))
        rows.append((dt.datetime.fromisoformat(e["timestamp"].replace("Z", "+00:00")).timestamp(), u))
    if not rows:
        continue
    det = [(u.get("cache_creation") or {}) for _, u in rows]
    ttl = "1h" if sum(d.get("ephemeral_1h_input_tokens", 0) for d in det) > sum(d.get("ephemeral_5m_input_tokens", 0) for d in det) else "5m"
    s = tot[ttl]
    s["sessions"] += 1
    prev = None
    for t, u in rows:
        cr, cw, inp = u.get("cache_read_input_tokens", 0), u.get("cache_creation_input_tokens", 0), u.get("input_tokens", 0)
        s["read"] += cr
        s["all"] += cr + cw + inp
        if prev:
            gap = t - prev[0]
            if gap > 300:
                s["waits over 5m"] += 1
                if prev[1] - cr > 0.5 * prev[1]:
                    s["cold after wait"] += 1
                    s["cold <1h" if gap < 3600 else "cold >=1h"] += 1
        prev = (t, cr + cw + inp)
for ttl, s in tot.items():
    print(ttl, dict(s), f"hit={100 * s['read'] / s['all']:.1f}%")
