"""Compare each PR picture with the region of the page screenshot the base or the head draws.

usage: compare.py <pr-pictures> <head-screenshots> <base-screenshots> <evidence-out>
"""
import pathlib
import sys

from PIL import Image, ImageChops

pictures, head, base, out = map(pathlib.Path, sys.argv[1:5])
shots = {"light": "v27-chart-theme-light-900.png", "dark": "v28-chart-theme-dark-900.png"}


def block_origin(image):
    """Top-left of the first solid block: a horizontal run of 250 px or more in the treemap's first cell colour."""
    pixels = image.load()
    width, height = image.size
    background = pixels[2, 2]
    for y in range(height):
        x = 0
        while x < width:
            colour = pixels[x, y]
            end = x + 1
            while end < width and pixels[end, y] == colour:
                end += 1
            if colour != background and end - x >= 340 and all(
                    y + step < height and pixels[x + 2, y + step] == colour for step in range(200)):
                return (x, y)
            x = end
    raise SystemExit("no treemap block found")


for theme, shot in shots.items():
    for side, folder in (("before", base), ("after", head)):
        picture = Image.open(pictures / f"749-{side}-treemap-tree-{theme}.png").convert("RGB")
        page = Image.open(folder / shot).convert("RGB")
        here, there = block_origin(picture), block_origin(page)
        offset = (there[0] - here[0], there[1] - here[1])
        region = page.crop((offset[0], offset[1], offset[0] + picture.width, offset[1] + picture.height))
        region.save(out / f"{side}-treemap-tree-{theme}.png")
        difference = ImageChops.difference(picture, region).convert("L")
        differing = sum(difference.histogram()[25:])
        print(f"{side} {theme}: size {picture.size}, offset {offset}, pixels differing by more than 24 levels: "
              f"{differing} of {picture.width * picture.height}, box {difference.point(lambda v: 255 if v > 24 else 0).getbbox()}")
