# /// script
# requires-python = ">=3.11"
# dependencies = ["pillow"]
# ///
"""One image per before/after pair: before on the left, after on the right, each captioned.

usage: uv run --script pairs.py <scratch/shots folder> <evidence folder>
"""

import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE, HEAD = "dfb40f9", "8558425"
WEB = "costs-pc costs-phone costs-open-pc help-pc inbox-pc config-settings-pc project-pc".split()

shots, out = Path(sys.argv[1]), Path(sys.argv[2])


def pair(old: Path, new: Path, target: Path) -> None:
    a, b = Image.open(old).convert("RGB"), Image.open(new).convert("RGB")
    gap, bar = 24, max(28, a.width // 40)
    sheet = Image.new("RGB", (a.width + gap + b.width, bar + max(a.height, b.height)), (60, 60, 60))
    sheet.paste(a, (0, bar))
    sheet.paste(b, (a.width + gap, bar))
    draw = ImageDraw.Draw(sheet)
    font = ImageFont.load_default(size=bar - 8)
    draw.text((8, 2), f"before {BASE}", fill="white", font=font)
    draw.text((a.width + gap + 8, 2), f"after {HEAD}", fill="white", font=font)
    target.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(target, optimize=True)
    print(f"{target.relative_to(out).as_posix()} {sheet.size[0]}x{sheet.size[1]}")


for name in WEB:
    pair(shots / "before" / f"{name}.png", shots / "after" / f"{name}.png", out / "web" / f"{name}.png")
for old in sorted((shots / "svg").glob("*-before.png")):
    stem = old.name.removesuffix("-before.png")
    pair(old, shots / "svg" / f"{stem}-after.png", out / "diagrams" / f"{stem}.png")
