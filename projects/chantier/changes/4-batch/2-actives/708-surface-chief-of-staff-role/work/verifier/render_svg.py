# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""Render one SVG alone at 2x to a PNG: <svg> <png>."""

import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

svg, png = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
with sync_playwright() as pw:
    browser = pw.chromium.launch()
    page = browser.new_page(viewport={"width": 1200, "height": 640}, device_scale_factor=2)
    page.goto(svg.as_uri())
    page.screenshot(path=str(png))
    browser.close()
