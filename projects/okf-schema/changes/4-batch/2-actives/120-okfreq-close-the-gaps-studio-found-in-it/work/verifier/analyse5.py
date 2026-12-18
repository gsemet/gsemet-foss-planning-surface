import re, sys
from pathlib import Path
S = Path(sys.argv[1])
for d in ("out-base-chunks", "out-head-chunks"):
    t = (S/d/"alpha/StRS-default-001/index.html").read_text(encoding="utf-8")
    svg = re.search(r'<svg class="metro".*?</svg>', t, re.DOTALL)[0]
    nums = re.findall(r'(?<![\w.#-])-?\d+\.0(?![\d])', re.sub(r'<title>.*?</title>', '', svg))
    attr = re.findall(r'(?:cx|cy|x|y|width|d|min-width)="[^"]*\b\d+\.0\b[^"]*"', svg)
    print(d, "svg len", len(svg), "numbers ending .0:", len(nums), nums[:5], "attrs with .0:", len(attr))
    print("  min-width/map-width:", re.findall(r"--okfreq-map-width:[^;\"]*", svg), "width", re.findall(r'<svg class="metro" width="(\d+)"', svg))
    pills = re.findall(r'<rect class="pill[^"]*"[^>]*/>', svg)
    print("  pills:", pills[:3])
    print("  opt pill rects with stroke-dasharray attr:", [p for p in pills if "stroke-dasharray" in p].__len__(), "of", len(pills))
    dots = re.findall(r'<circle cx="([\d.]+)" cy="([\d.]+)" r="4.2"', svg)
    print("  dots", dots[:12])
