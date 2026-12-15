import collections, sys
from replay2 import *

R = collections.defaultdict(collections.Counter)
kinds = collections.Counter()
ctxs = collections.defaultdict(list)
durations = collections.defaultdict(list)
for role, first, ev in sessions():
    rows = requests(ev)
    if not rows:
        continue
    r = R[role]
    r["sessions"] += 1
    is5 = sum(parts(x["u"])[2] for x in rows) > sum(parts(x["u"])[3] for x in rows)
    r["5m sessions"] += is5
    prev = None
    for x in rows:
        inp, rd, w5, w1, out = parts(x["u"])
        model = x["model"]
        cost = price(model, inp, rd, w5, w1, out)
        r["actual"] += cost
        ctx = inp + rd + w5 + w1
        r["requests"] += 1
        hour = cost
        if is5:
            gap = x["t"] - prev[0] if prev else 0
            lost = max(0, prev[1] - rd) if prev else 0
            miss = prev and gap > 300 and lost > 0.5 * prev[1] and model == prev[2]
            # 1 h TTL: every write costs the 1 h rate; a miss within the hour becomes a read
            back = min(lost, w5) if miss and gap < 3600 else 0
            hour = price(model, inp, rd + back, 0, w5 - back, out)
            if prev and gap > SLICE:
                shell = [(n, d, a) for n, d, a in x["before"] if n in ("Bash", "PowerShell") and d > 0.6 * gap]
                agent = [n for n, d, a in x["before"] if n in ("Agent", "Task") and d > 0.6 * gap]
                kind = "shell" if shell else "agent" if agent else "other/idle"
                if miss:
                    kinds[kind, "background" if shell and shell[0][2].get("run_in_background") else ""] += 1
                    r["misses"] += 1
                    r["miss_usd " + kind] += lost * (P[model][1] - P[model][3]) / 1e6
                    ctxs[role].append(prev[1])
                if shell:
                    n = int(gap // SLICE)
                    pings = n * price(model, 2, prev[1], PING_NEW, 0, PING_OUT)
                    saved = lost * (P[model][1] - P[model][3]) / 1e6 if miss else 0
                    r["ping_usd"] += pings
                    r["avoided_usd"] += saved
                    r["pings"] += n
                    durations[role].append(gap)
        r["hour_ttl"] += hour
        prev = (x["t"], ctx, model)

tot = collections.Counter()
print(f"last {DAYS} days, USD at API price")
print(f"{'role':18}{'n':>5}{'5m':>5}{'actual':>8}{'miss$ shell':>12}{'agent':>7}{'other':>7}{'pings$':>8}{'avoided$':>9}{'net$':>7}{'net%':>6}{'1hTTL Δ$':>10}{'medctx':>8}")
for role, r in sorted(R.items(), key=lambda kv: -kv[1]["actual"]):
    tot.update(r)
    net = r["avoided_usd"] - r["ping_usd"]
    med = sorted(ctxs[role])[len(ctxs[role]) // 2] if ctxs[role] else 0
    print(f"{role:18}{r['sessions']:5}{r['5m sessions']:5}{r['actual']:8.1f}{r['miss_usd shell']:12.2f}{r['miss_usd agent']:7.2f}{r['miss_usd other/idle']:7.2f}{r['ping_usd']:8.2f}{r['avoided_usd']:9.2f}{net:7.2f}{100*net/r['actual']:6.1f}{r['hour_ttl']-r['actual']:10.2f}{med:8}")
net = tot["avoided_usd"] - tot["ping_usd"]
print(f"TOTAL actual {tot['actual']:.1f}  slicing net {net:.2f} ({100*net/tot['actual']:.1f}%)  pings {tot['pings']}  1h TTL Δ {tot['hour_ttl']-tot['actual']:+.2f}")
print("misses by cause (kind, background):", dict(kinds))
all_d = sorted(d for v in durations.values() for d in v)
print("shell waits > 255 s:", len(all_d), "median", all_d[len(all_d)//2], "p90", all_d[int(len(all_d)*.9)], "max", all_d[-1], "over 50 min:", sum(d > 3000 for d in all_d))
