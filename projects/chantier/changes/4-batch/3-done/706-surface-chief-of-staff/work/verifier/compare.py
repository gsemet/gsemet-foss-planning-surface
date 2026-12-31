# /// script
# requires-python = ">=3.11"
# dependencies = ["pillow"]
# ///
"""Which before and after pictures differ, and where.

usage: uv run --script compare.py <before folder> <after folder>
"""

import sys
from pathlib import Path

from PIL import Image, ImageChops

before, after = Path(sys.argv[1]), Path(sys.argv[2])
for old in sorted(before.glob("*.png")):
    new = after / old.name
    a, b = Image.open(old).convert("RGB"), Image.open(new).convert("RGB")
    if a.size != b.size:
        print(f"{old.stem}: size {a.size} -> {b.size}")
        continue
    box = ImageChops.difference(a, b).getbbox()
    if box:
        print(f"{old.stem}: differs in {box} of {a.size}")
    else:
        print(f"{old.stem}: same")
