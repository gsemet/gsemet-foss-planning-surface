"""Verifier CR-642: pixel diff of each before/after pair. usage: python -I pixdiff.py <pagesDir>"""
import sys, glob, os
from PIL import Image, ImageChops

d = sys.argv[1]
rows = []
for before in sorted(glob.glob(os.path.join(d, "*-before.png"))):
    name = os.path.basename(before)[: -len("-before.png")]
    after = os.path.join(d, name + "-after.png")
    a = Image.open(before).convert("RGB")
    b = Image.open(after).convert("RGB")
    w, h = max(a.width, b.width), max(a.height, b.height)
    ca = Image.new("RGB", (w, h), (255, 255, 255)); ca.paste(a, (0, 0))
    cb = Image.new("RGB", (w, h), (255, 255, 255)); cb.paste(b, (0, 0))
    diff = ImageChops.difference(ca, cb).convert("L")
    mask = diff.point(lambda v: 255 if v > 16 else 0)
    changed = sum(1 for v in mask.getdata() if v)
    pct = 100.0 * changed / (w * h)
    # diff image: after dimmed, differing pixels in red
    out = cb.copy().point(lambda v: 255 - (255 - v) // 3)
    red = Image.new("RGB", (w, h), (220, 0, 0))
    out.paste(red, (0, 0), mask)
    out.save(os.path.join(d, name + "-diff.png"))
    rows.append((name, a.size, b.size, round(pct, 2)))
for r in rows:
    print(f"{r[0]}\tbefore {r[1][0]}x{r[1][1]}\tafter {r[2][0]}x{r[2][1]}\tdiff {r[3]} %")
