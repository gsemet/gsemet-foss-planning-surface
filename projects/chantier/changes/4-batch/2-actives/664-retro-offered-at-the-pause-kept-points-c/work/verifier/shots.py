# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""Before and after captures of the changed docs diagrams, both read from git.

Run: uv run --script shots.py <repository> <out> <base sha> <head sha>
"""
import pathlib
import re
import subprocess
import sys

from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(sys.argv[1])
OUT = pathlib.Path(sys.argv[2])
BASE, HEAD = sys.argv[3], sys.argv[4]
NAMES = [
    "batch-flow", "batch-flow-server", "batch-lifecycle", "cr-folder-lifecycle",
    "cr-lifecycle", "cr-lifecycle-simple", "release-driver",
]

OUT.mkdir(parents=True, exist_ok=True)
with sync_playwright() as p:
    browser = p.chromium.launch()
    for name in NAMES:
        sides = {
            side: subprocess.run(
                ["git", "-C", str(ROOT), "show", f"{rev}:docs/{name}.svg"],
                capture_output=True, check=True,
            ).stdout.decode("utf-8")
            for side, rev in (("before", BASE), ("after", HEAD))
        }
        for side, svg in sides.items():
            box = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', svg)
            width, height = (int(float(v)) for v in box.groups())
            page = browser.new_page(viewport={"width": width, "height": height}, device_scale_factor=2)
            page.set_content("<style>html,body{margin:0}svg{display:block}</style>" + svg)
            page.locator("svg").first.screenshot(path=str(OUT / f"{name}-{side}.png"))
            page.close()
            print(f"{name}-{side}.png {width}x{height}")
    browser.close()
