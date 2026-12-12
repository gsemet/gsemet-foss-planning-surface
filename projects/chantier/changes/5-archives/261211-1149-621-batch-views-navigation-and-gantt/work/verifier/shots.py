# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""The pairs the docs recipe does not take: the three views on a phone, the PR panel at 1000px, and
the short windows. Also the drag with a pen, head only. Demo board, clock fixed."""

import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from board import BASE, MID, PHONE, SEL, WT, board, context, open_tab  # noqa: E402
from pan import BG, OWN, left, put  # noqa: E402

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
                page.screenshot(path=str(out / f"batch-{tab}-phone.png"))
                ctx.close()
            ctx = context(browser, MID)
            page = ctx.new_page()
            open_tab(page, url, "timeline")
            page.screenshot(path=str(out / "batch-timeline-1000.png"))
            if name == "after":
                page.click(".prtoggle")
                page.wait_for_timeout(500)
                page.screenshot(path=str(out / "batch-timeline-1000-panel-open.png"))
            ctx.close()
            for size in ((812, 375), (1280, 560)):
                ctx = context(browser, size)
                page = ctx.new_page()
                open_tab(page, url, "timeline")
                sel = SEL["timeline"] if name == "after" else ".tl"
                print(name, size, page.evaluate("""(s) => { const m = document.querySelector('.main'), b = document.querySelector(s);
                    m.scrollTop += b.getBoundingClientRect().top - 60; const r = b.getBoundingClientRect(); return { mainScrollTop: Math.round(m.scrollTop), box: [Math.round(r.top), Math.round(r.bottom)], window: innerHeight }; }""", sel))
                page.wait_for_timeout(300)
                page.screenshot(path=str(out / f"low-window-{size[0]}x{size[1]}.png"))
                ctx.close()
            if name == "after":
                ctx = context(browser, (1400, 860))
                page = ctx.new_page()
                open_tab(page, url, "timeline")
                sel = SEL["timeline"]
                put(page, sel, 600)
                bg = page.evaluate(BG, [sel, OWN, 0.5])
                cdp = ctx.new_cdp_session(page)
                page.evaluate("window.__types = []; document.addEventListener('pointerdown', (e) => window.__types.push(e.pointerType), true)")
                a = left(page, sel)
                for kind, x in [("mousePressed", bg[0])] + [("mouseMoved", bg[0] + 15 * i) for i in range(1, 11)] + [("mouseReleased", bg[0] + 150)]:
                    cdp.send("Input.dispatchMouseEvent", {"type": kind, "x": x, "y": bg[1], "button": "left", "buttons": 1, "clickCount": 1, "pointerType": "pen"})
                    page.wait_for_timeout(16)
                page.wait_for_timeout(500)
                print("pen drag +150:", a, "->", left(page, sel), "pointer types", page.evaluate("window.__types"))
                ctx.close()
    for name in ("low-window-1280x560-after.png", "low-window-812x375-after.png", "low-window-812x375-before.png", "low-window-1280x560-before.png"):
        (E / name).unlink(missing_ok=True)
    browser.close()
