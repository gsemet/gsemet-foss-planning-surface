# /// script
# dependencies = ["pillow"]
# ///
import sys
from pathlib import Path
from PIL import Image
files = [Path(a) for a in sys.argv[2:]]
ims = [Image.open(f).convert("RGB") for f in files]
s = 0.5
ims = [i.resize((int(i.width * s), int(i.height * s))) for i in ims]
W = sum(i.width for i in ims) + 10 * len(ims); H = max(i.height for i in ims)
out = Image.new("RGB", (W, H), "white"); x = 0
for i in ims:
    out.paste(i, (x, 0)); x += i.width + 10
out.save(sys.argv[1])
