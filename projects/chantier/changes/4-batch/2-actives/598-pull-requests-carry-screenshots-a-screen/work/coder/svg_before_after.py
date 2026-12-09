# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""Turn one docs SVG into a before and an after PNG: `svg_before_after.py <repo> <svg> <before rev> <after rev> <out folder>`.

The SVG is read from git at each revision (no worktree needed), shown alone in Chromium on a white
page at 2x, and the screenshot is the diagram's own box.
"""

import subprocess
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

repo, svg, before, after, out = sys.argv[1:6]
Path(out).mkdir(parents=True, exist_ok=True)
with sync_playwright() as pw:
    browser = pw.chromium.launch()
    for name, rev in (("before", before), ("after", after)):
        text = subprocess.run(
            ["git", "-C", repo, "show", f"{rev}:{svg}"],
            check=True, capture_output=True, text=True, encoding="utf-8",
        ).stdout
        page = browser.new_page(device_scale_factor=2, viewport={"width": 1400, "height": 900})
        page.set_content(f'<body style="margin:0;background:#fff">{text}</body>')
        page.locator("svg").first.screenshot(path=str(Path(out) / f"{Path(svg).stem}-{name}-{rev[:7]}.png"))
        page.close()
    browser.close()
