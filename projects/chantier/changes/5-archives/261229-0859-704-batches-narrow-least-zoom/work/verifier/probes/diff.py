# /// script
# requires-python = ">=3.11"
# dependencies = ["pillow"]
# ///
import sys
from pathlib import Path

from PIL import Image, ImageChops

a, b = Path(sys.argv[1]), Path(sys.argv[2])
for f in sorted(a.glob("*.png")):
    if not f.name.startswith(("batches-wide", "batch-graph", "timecards")):
        continue
    x, y = Image.open(f).convert("RGB"), Image.open(b / f.name).convert("RGB")
    if x.size != y.size:
        print(f.name, "SIZE", x.size, y.size)
        continue
    d = ImageChops.difference(x, y)
    box = d.getbbox()
    if not box:
        print(f.name, "identical")
        continue
    px = sum(1 for p in d.getdata() if max(p) > 0)
    big = sum(1 for p in d.getdata() if max(p) > 40)
    print(f.name, "differs", box, "pixels", px, "strong", big, "max", max(m for _, m in d.getextrema()))
