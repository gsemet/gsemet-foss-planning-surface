# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""Capture the running board's copy-as-image menu over the cost receipt: <url> <out.png>."""

import sys

from playwright.sync_api import sync_playwright

url, out = sys.argv[1], sys.argv[2]
with sync_playwright() as pw:
    browser = pw.chromium.launch()
    ctx = browser.new_context(viewport={"width": 700, "height": 900}, locale="en-US", device_scale_factor=1.75)
    page = ctx.new_page()
    page.goto(f"{url}&p=chantier&v=costs&lang=en")
    page.wait_for_selector("[data-copy-receipt]")
    page.wait_for_timeout(3000)
    page.click("[data-copy-receipt]")
    boxes = [page.locator(s).first.bounding_box() for s in ("[data-copy-receipt]", ".copy-menu", ".ticket")]
    print(boxes)
    button, menu, ticket = boxes
    left = min(button["x"], menu["x"], ticket["x"]) - 4
    right = max(menu["x"] + menu["width"], ticket["x"] + ticket["width"]) + 4
    top = button["y"] - 8
    page.screenshot(path=out, clip={"x": left, "y": top, "width": right - left, "height": 268})
    browser.close()
