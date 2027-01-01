# /// script
# requires-python = ">=3.11"
# dependencies = ["pillow"]
# ///
"""One contact sheet of the differing regions, before (left) and after (right).

usage: uv run --script crops.py <before folder> <after folder> <out.png> <name>...
"""

import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw

before, after, out, names = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3], sys.argv[4:]
rows = []
for name in names:
    a = Image.open(before / f"{name}.png").convert("RGB")
    b = Image.open(after / f"{name}.png").convert("RGB")
    left, top, right, bottom = ImageChops.difference(a, b).getbbox()
    phone = a.width < 500
    x0, x1 = (0, a.width) if phone else (max(0, left - 220), min(a.width, max(right + 60, left + 420)))
    y0, y1 = max(0, top - 30), min(a.height, min(bottom, top + 330) + 30)
    row = Image.new("RGB", (2 * (x1 - x0) + 12, y1 - y0 + 18), "red")
    row.paste(a.crop((x0, y0, x1, y1)), (0, 18))
    row.paste(b.crop((x0, y0, x1, y1)), (x1 - x0 + 12, 18))
    ImageDraw.Draw(row).text((4, 3), name, fill="white")
    rows.append(row)
sheet = Image.new("RGB", (max(r.width for r in rows), sum(r.height + 8 for r in rows)), "black")
y = 0
for row in rows:
    sheet.paste(row, (0, y))
    y += row.height + 8
sheet.save(out)
print(sheet.size)
