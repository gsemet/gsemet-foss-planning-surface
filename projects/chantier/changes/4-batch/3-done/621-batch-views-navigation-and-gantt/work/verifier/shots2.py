# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""Second pass, the pairs the docs recipe does not take: the three views on a phone, the PR panel at
1000px (closed and open) and a low window (1280x560, as loaded). Demo board, clock fixed."""

import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from board import BASE, MID, PHONE, WT, board, context, open_tab  # noqa: E402

E = Path(__file__).parent / "evidence"

with sync_playwright() as pw:
    browser = pw.chromium.launch()
    for name, checkout in (("before", BASE), ("after", WT)):
        out = E / name
        with board(checkout) as (url, surface):
            for tab in ("timeline", "gantt", "kanban"):
                ctx = context(browser, PHONE)
                page = ctx.new_page()
                open_tab(page, url, tab)
                page.screenshot(path=str(out / f"batch-{tab}-phone.png"), animations="disabled", caret="hide")
                ctx.close()
            ctx = context(browser, MID)
            page = ctx.new_page()
            open_tab(page, url, "timeline")
            page.screenshot(path=str(out / "batch-timeline-1000.png"), animations="disabled", caret="hide")
            if name == "after":
                page.click(".prtoggle")
                page.wait_for_timeout(500)
                page.screenshot(path=str(out / "batch-timeline-1000-panel-open.png"), animations="disabled", caret="hide")
            ctx.close()
            ctx = context(browser, (1280, 560))
            page = ctx.new_page()
            open_tab(page, url, "timeline")
            page.screenshot(path=str(out / "low-window-1280x560.png"), animations="disabled", caret="hide")
            ctx.close()
    browser.close()
