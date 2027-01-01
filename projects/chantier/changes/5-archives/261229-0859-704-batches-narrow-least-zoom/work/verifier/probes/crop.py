# /// script
# requires-python = ">=3.11"
# dependencies = ["pillow"]
# ///
"""crop.py before.png after.png out.png x0 y0 x1 y1 [zoom]: the two crops stacked."""
import sys

from PIL import Image

a, b, out = sys.argv[1:4]
box = tuple(map(int, sys.argv[4:8]))
k = int(sys.argv[8]) if len(sys.argv) > 8 else 4
x, y = Image.open(a).convert("RGB").crop(box), Image.open(b).convert("RGB").crop(box)
c = Image.new("RGB", (x.width, x.height * 2 + 4), (255, 0, 0))
c.paste(x, (0, 0))
c.paste(y, (0, x.height + 4))
c.resize((c.width * k, c.height * k), Image.NEAREST).save(out)
