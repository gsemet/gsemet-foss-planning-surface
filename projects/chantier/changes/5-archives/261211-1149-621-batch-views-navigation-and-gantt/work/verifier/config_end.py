# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""The long Configuration page at 812x375, three times: the 80-turn wheel to its end."""

import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from board import board, context, ds  # noqa: E402

with sync_playwright() as pw:
    browser = pw.chromium.launch()
    with board() as (url, _):
        root = url.split("#", 1)[0]
        sep = "&" if "?" in root else "?"
        for run in range(3):
            ctx = context(browser, (812, 375))
            page = ctx.new_page()
            page.goto(f"{root}{sep}p=shop-api&v=config&lang=en")
            page.wait_for_selector(".view > *", state="attached")
            ds.settle(page)
            page.wait_for_timeout(1500)
            page.mouse.move(252, 187)
            for _ in range(30):
                page.mouse.wheel(0, 900)
                page.wait_for_timeout(80)
            page.wait_for_timeout(800)
            print(run, page.evaluate("(() => { const m = document.querySelector('.main'), a = document.querySelector('.app'); return { main: [m.clientHeight, m.scrollHeight, Math.round(m.scrollTop)], app: Math.round(a.scrollTop), mainTop: Math.round(m.getBoundingClientRect().top) }; })()"))
            ctx.close()
    browser.close()
