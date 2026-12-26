"""Short vs long PNG: the short must be the long with one band removed. Usage: analyse.py <evidence folder>"""
import sys
from pathlib import Path
from PIL import Image, ImageChops

d = Path(sys.argv[1])
for size in ("pc", "phone", "dpr3", "dpr125"):
    for project in ("mobile-app", "shop-api"):
        s = Image.open(d / f"short-{size}-{project}.png").convert("RGB")
        l = Image.open(d / f"long-{size}-{project}.png")
        a = l.getchannel("A")
        h = l.height
        while a.getpixel((0, h - 1)) < 255:
            h -= 1
        l = l.convert("RGB").crop((0, 0, l.width, h))

        def rowmax(x, y):
            diff = ImageChops.difference(x, y)
            px = diff.tobytes()
            stride = diff.width * 3
            return [max(px[i * stride : (i + 1) * stride]) for i in range(diff.height)]

        top = rowmax(s, l.crop((0, 0, s.width, s.height)))
        bot = rowmax(s, l.crop((0, l.height - s.height, s.width, l.height)))
        for tol in (0, 8):
            pre = next((i for i, v in enumerate(top) if v > tol), len(top))
            suf = next((i for i, v in enumerate(reversed(bot)) if v > tol), len(bot))
            print(size, project, "tolerance", tol, "short", s.size, "long-opaque", l.height, "prefix", pre, "suffix", suf, "covered", pre + suf >= s.height, "max-diff-bottom-200-rows", max(bot[-200:]))
