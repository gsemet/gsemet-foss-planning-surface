# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""Copy the short cost receipt from the running board, as its button does: <url> <out.png>."""

import base64
import sys

from playwright.sync_api import sync_playwright

url, out = sys.argv[1], sys.argv[2]
with sync_playwright() as pw:
    browser = pw.chromium.launch()
    ctx = browser.new_context(viewport={"width": 1400, "height": 900}, locale="en-US")
    ctx.grant_permissions(["clipboard-read", "clipboard-write"])
    page = ctx.new_page()
    page.goto(f"{url}&p=chantier&v=costs&lang=en")
    page.wait_for_selector("[data-copy-receipt]")
    page.wait_for_timeout(3000)
    page.click("[data-copy-receipt]")
    page.click('[data-copy="short"]')
    page.wait_for_timeout(3000)
    data = page.evaluate(
        """async () => {
          for (const item of await navigator.clipboard.read()) {
            const bytes = new Uint8Array(await (await item.getType('image/png')).arrayBuffer());
            let s = ''; for (const b of bytes) s += String.fromCharCode(b); return btoa(s);
          }
        }"""
    )
    with open(out, "wb") as f:
        f.write(base64.b64decode(data))
    browser.close()
