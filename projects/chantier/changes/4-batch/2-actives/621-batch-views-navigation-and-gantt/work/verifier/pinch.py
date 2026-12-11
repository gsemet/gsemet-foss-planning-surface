# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""A phone's two-finger pinch over the Timeline's and the Gantt's box stays the browser's own: the
page scales, the canvas does not."""

import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from board import PHONE, SEL, board, context, open_tab  # noqa: E402

with sync_playwright() as pw:
    browser = pw.chromium.launch()
    with board() as (url, surface):
        for tab, canvas in (("timeline", ".tl-canvas"), ("gantt", ".gt-area")):
            ctx = context(browser, PHONE)
            page = ctx.new_page()
            open_tab(page, url, tab)
            box = page.locator(SEL[tab]).bounding_box()
            before = (page.evaluate("visualViewport.scale"), page.locator(canvas).bounding_box()["width"])
            ctx.new_cdp_session(page).send("Input.synthesizePinchGesture", {"x": box["x"] + box["width"] / 2, "y": box["y"] + box["height"] / 2, "scaleFactor": 2, "gestureSourceType": "touch"})
            page.wait_for_timeout(1200)
            print(tab, "(page scale, canvas width) before", before, "after", (page.evaluate("visualViewport.scale"), page.locator(canvas).bounding_box()["width"]))
            ctx.close()
    browser.close()
