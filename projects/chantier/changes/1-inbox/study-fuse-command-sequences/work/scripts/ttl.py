"""The one-hour cache for native workers (`experimental.cacheTtl: 1h` in an agent file) against waits cut at 4.5 minutes, on the recorded calls."""
import math
from datetime import datetime
from lib import *
from levers import lost, rate, T
data = everything()
for g, crs in (("run13", 5), ("run12", 5), ("run11", 5), ("batch37", 16)):
    print("##", g)
    for role in ("coder", "verifier", "inspector", "conflict-resolver", "investigator"):
        now = hour = sl = 0.0; n = 0
        A = [a for a in data[g] if a["role"] == role]
        for a in A:
            prev = None
            for c in a["calls"]:
                r = rate(c); now += sum(c["usd"]); w = sum(c["tokens"][1:3]); x = lost(prev, c) if prev else 0
                gap = (T(c["t"]) - T(prev["t"])).total_seconds() / 60 if prev else 0
                keep = x and 5 < gap < 60  # what the hour would have kept
                n += bool(keep)
                hour += c["usd"][0] + c["usd"][3] + c["usd"][4] + ((w - x) * r[2] + (x * r[3] if keep else x * r[2])) / 1e6
                k = math.ceil(gap / 4.5) - 1 if keep and not c["woke"] else 0
                sl += sum(c["usd"]) - ((x * (r[1] - r[3]) - k * (c["ctx"] * r[3] + 250 * r[1] + 150 * r[4])) / 1e6 if k else 0)
                prev = c
        if A: print(f"  {role:18} {len(A):3} agents, {n:3} losses | now {now/crs:.3f} | one-hour cache {hour/crs:.3f} ({(hour-now)/crs:+.3f}) | waits of 4.5 min {sl/crs:.3f} ({(sl-now)/crs:+.3f}) per CR")
# the native Driver with the one-hour cache
for g, crs, first, late in (("run13", 5, 19492, 2715), ("run12", 5, 19492, 2715), ("batch37", 16, 27838, 560)):
    old = new = 0.0; hits = 0
    for a in data[g]:
        if a["role"] != "cr-driver": continue
        prev = None; D = a["calls"][0]["ctx"] - first + late
        for c in a["calls"]:
            r = rate(c); old += sum(c["usd"]); o = c["tokens"][4] * r[4] / 1e6
            if prev is None: new += first * r[2] / 1e6 + o
            else:
                x = lost(prev, c); w = sum(c["tokens"][1:3]) - x; base = max(0, c["ctx"] - w - D); hits += bool(x)
                new += base * (r[2] if x else r[3]) / 1e6 + max(0, w - (late if prev is a["calls"][0] else 0)) * r[2] / 1e6 + o
            prev = c
    print(f"{g}: native Driver with a one-hour cache {old/crs:.3f} -> {new/crs:.3f} ({(new-old)/crs:+.3f} per CR), {hits} losses kept")
