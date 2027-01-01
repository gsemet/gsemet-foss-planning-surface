"""Crop and compose the images of the 1.19.0 notes. Usage: python release-images.py <done-dir> <out-dir>."""

import math
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

done = Path(sys.argv[1])
out = Path(sys.argv[2])


def source(prefix: str, rel: str) -> Image.Image:
    return Image.open(next(done.glob(f"{prefix}-*")) / rel).convert("RGB")


def scaled(image: Image.Image, width: int) -> Image.Image:
    return image.resize((width, round(image.height * width / image.width)), Image.LANCZOS)


mermaid = source("696", "evidence/open-light.png").crop((170, 96, 790, 282))
scaled(mermaid, 930).save(out / "comment-mermaid-element.png")

puml = source("733", "evidence/c16/v75-plantuml-component-element-light-900.png")
puml.crop((450, 535, 1350, 830)).save(out / "comment-plantuml-element.png")

label = source("753", "evidence/diagram-text-field.png").crop((255, 100, 705, 345))
scaled(label, 900).save(out / "edit-mermaid-label.png")

font = ImageFont.truetype("segoeui.ttf", 22)
bold = ImageFont.truetype("segoeuib.ttf", 22)
box = (940, 75, 1420, 500)
before = source("720", "work/verifier/evidence/c17-before.png").crop(box)
after = source("720", "work/verifier/evidence/c17-after.png").crop(box)
joined = Image.new("RGB", (before.width * 2 + 40, before.height + 40), "white")
draw = ImageDraw.Draw(joined)
for index, (title, half) in enumerate((("Before", before), ("After", after))):
    x = index * (before.width + 40)
    draw.text((x + 8, 4), title, font=bold, fill="#222222")
    joined.paste(half, (x, 40))
joined.save(out / "hidden-comments.png")

rows = [
    ("Arrow key in edit mode", 60000, 132),
    ("Turn edit mode on", 6100, 180),
    ("Add a comment: VS Code busy", 4400, 30),
    ("Save a comment and see it", 5046, 1531),
    ("Render after a one-word edit", 2000, 45),
]
chart = Image.new("RGB", (1100, 570), "white")
draw = ImageDraw.Draw(chart)
left, right, low, high = 330, 940, 10, 100000


def span(value: float) -> float:
    return left + (right - left) * (math.log10(value) - math.log10(low)) / (math.log10(high) - math.log10(low))


def shown(value: int) -> str:
    return f"{value / 1000:g} s" if value >= 1000 else f"{value} ms"


draw.text((20, 14), "Measured time, shorter is better (log scale)", font=bold, fill="#222222")
for index, (name, colour) in enumerate((("Before", "#b9b4ad"), ("After", "#1f6f8b"))):
    draw.rectangle((700 + index * 130, 20, 720 + index * 130, 40), fill=colour)
    draw.text((728 + index * 130, 14), name, font=font, fill="#222222")
for row, (name, old, new) in enumerate(rows):
    y = 70 + row * 98
    draw.text((20, y + 20), name, font=font, fill="#222222")
    for offset, value, colour in ((0, old, "#b9b4ad"), (38, new, "#1f6f8b")):
        draw.rectangle((left, y + offset, span(value), y + offset + 32), fill=colour)
        draw.text((span(value) + 10, y + offset), shown(value), font=font, fill="#222222")
chart.save(out / "performance-before-after.png")
