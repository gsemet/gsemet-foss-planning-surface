# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""The before (base) and after (head) pairs: each page opened, then read about 450px further."""
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

sys.path.insert(0, __file__.rsplit("\\", 1)[0])
from lib import *  # noqa: E402,F403

OUT = Path(__file__).resolve().parents[2] / "verifier" / "evidence"
with sync_playwright() as pw:
    br = pw.chromium.launch()
    for size, name in (("375t", "phone"), ("900", "narrow")):
        for tab in ("graph", "dag"):
            for side, when in (("o", "before"), ("a", "after")):
                with page_of(br, size, side) as page:
                    open_tab(page, tab, side)
                    # from the top of what scrolls, read on as a reader does
                    page.evaluate("(() => { const e = document.querySelector('.gunder') || document.querySelector('.main'); e.scrollTop = 0; })()")
                    page.wait_for_timeout(200)
                    read_on(page, 450, page.viewport_size["height"] - 130)
                    page.mouse.move(1, 1)
                    page.wait_for_timeout(600)
                    page.screenshot(path=str(OUT / f"{when}-{tab}-{name}.png"), animations="disabled", caret="hide")
                    print(when, tab, name, page.viewport_size, "scrolled", vs(page, "Math.round(e.scrollTop)"), rects(page, [".titlerow", ".batch .vbar", ".batch .bhd"]))
    br.close()
