"""Per-request tokens of the Antigravity conversations whose prompt says BENCH <nonce> (T3 Code's store, read-only)."""
import glob, os, pathlib, re, sqlite3, sys, time
from pb import walk

ROOT = os.path.expanduser("~/.t3/userdata/providers/antigravity/*/antigravity-acp/conversations/*.db")
MARK = re.compile(rb"BENCH (g-[a-z0-9-]+)")


def get(blob, *path):
    return next((v for p, v in walk(blob) if p == path), 0)


for p in sorted(glob.glob(ROOT), key=os.path.getmtime):
    if os.path.getmtime(p) < time.time() - 48 * 3600:
        continue
    db = sqlite3.connect(pathlib.Path(p).as_uri() + "?mode=ro", uri=True, timeout=10)
    steps = db.execute("select idx, step_type, metadata, step_payload from steps order by idx").fetchall()
    found = next((m for s in steps[:3] if s[3] and (m := MARK.search(s[3]))), None)
    if not found or (sys.argv[1:] and not any(a in found[1].decode() for a in sys.argv[1:])):
        continue
    times = [get(s[2], 1, 1) for s in steps if s[1] == 15]
    gens = [d for _, d in db.execute("select idx, data from gen_metadata order by idx")]
    print(f"== {found[1].decode()} requests={len(gens)} times={len(times)}")
    prev = None
    for i, g in enumerate(gens):
        fresh, cached, out = get(g, 1, 4, 2), get(g, 1, 4, 5), get(g, 1, 4, 3)
        t = times[i] if i < len(times) else 0
        share = 100 * cached / max(1, cached + fresh)
        print(f"  gap={t - prev if prev else 0:6}s fresh={fresh:7} cached={cached:7} ({share:3.0f}%) out={out:5}")
        prev = t
