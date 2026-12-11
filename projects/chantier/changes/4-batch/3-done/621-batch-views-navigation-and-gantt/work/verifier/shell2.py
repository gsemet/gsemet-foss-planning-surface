# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""Second pass, head only. Desktop sizes: wheel over the main area until nothing moves, then ask
whether the page's end is on the screen. The PR column and the open PR panel on short windows. A
finger swipe on the phone's Kanban from its first column."""

import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from board import PHONE, SEL, board, context, ds, open_tab  # noqa: E402
from shell import ENDS, PAGES  # noqa: E402

SIZES = [(1400, 860), (1400, 500), (1000, 400), (812, 375), (761, 600)]

PANEL = """() => { const q = (s) => document.querySelector(s), m = q('.main'), p = q('.prpanel'), prs = q('.prs');
  const h = (e) => e && Math.round(e.getBoundingClientRect().height);
  const body = q('.prbody');
  return { panel: h(p), body: body && !body.hidden ? [body.clientHeight, body.scrollHeight, getComputedStyle(body).overflowY] : null,
    prs: h(prs), prsScroll: prs && [prs.clientHeight, prs.scrollHeight, getComputedStyle(prs).overflowY],
    cards: document.querySelectorAll('.prs .card').length, main: [m.clientHeight, m.scrollHeight] }; }"""

END = """() => { const m = document.querySelector('.main'); m.scrollTop = 1e6;
  const bar = document.querySelector('.bnav'), floor = bar && bar.offsetHeight ? bar.getBoundingClientRect().top : innerHeight;
  const out = { floor: Math.round(floor) };
  for (const s of ['.prpanel', '.prs', '.vframe']) { const e = document.querySelector(s);
    out[s] = e && Math.round(e.getBoundingClientRect().bottom); }
  return out; }"""


def to_the_end(page, size):
    page.mouse.move(252, size[1] // 2)
    last = None
    for turn in range(80):
        page.mouse.wheel(0, 900)
        page.wait_for_timeout(60)
        now = page.evaluate("[document.querySelector('.app').scrollTop, document.querySelector('.main').scrollTop]")
        if turn > 3 and now == last:
            break
        last = now
    page.wait_for_timeout(400)


def main():
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        with board() as (url, _):
            root = url.split("#", 1)[0]
            sep = "&" if "?" in root else "?"
            for size in SIZES:
                ctx = context(browser, size)
                page = ctx.new_page()
                errors = []
                page.on("pageerror", lambda e: errors.append(str(e)))
                bad = []
                seen = 0
                for view, project in PAGES:
                    page.goto(f"{root}{sep}p={project}&v={view}&lang=en")
                    page.wait_for_selector(".view > *", state="attached")
                    ds.settle(page)
                    page.wait_for_timeout(200)
                    page.evaluate("for (const s of ['.app', '.main']) document.querySelector(s).scrollTop = 0")
                    to_the_end(page, size)
                    e = page.evaluate(ENDS)
                    left = page.evaluate("(() => { const m = document.querySelector('.main'); return Math.round(m.scrollHeight - m.clientHeight - m.scrollTop); })()")
                    seen += 1
                    if e["main"]["bottom"] > e["floor"] + 1 or left > 1 or e["mainTop"] != 0:
                        bad.append((view, project, e["main"], e["floor"], "left to scroll", left, "mainTop", e["mainTop"]))
                print(f"{size[0]}x{size[1]}: {seen} pages wheeled over the main area; not reaching the end or main area moved: {bad or 'none'}; errors {errors[:2] or 'none'}")
                ctx.close()

            print("== PR panel and PR column on short windows (timeline)")
            for size in ((1400, 300), (1400, 500), (1000, 800), (1000, 500), (812, 375), (375, 812), (375, 500)):
                ctx = context(browser, size)
                page = ctx.new_page()
                open_tab(page, url, "timeline")
                if page.locator(".prtoggle").count():
                    page.click(".prtoggle")
                    page.wait_for_timeout(300)
                    print(f"{size[0]}x{size[1]} panel open", page.evaluate(PANEL), "end", page.evaluate(END))
                    page.evaluate("[...document.querySelectorAll('.prbody .card')].slice(1).forEach((c) => c.remove())")
                    page.wait_for_timeout(200)
                    print(f"{size[0]}x{size[1]} one card left", page.evaluate(PANEL))
                else:
                    print(f"{size[0]}x{size[1]} column beside", page.evaluate(PANEL), "end", page.evaluate(END))
                ctx.close()

            print("== phone Kanban, finger swipes from the first column")
            ctx = context(browser, PHONE)
            page = ctx.new_page()
            open_tab(page, url, "kanban")
            sel = SEL["kanban"]
            cdp = ctx.new_cdp_session(page)
            box = page.locator(sel).bounding_box()
            for y_name, y in (("middle", box["y"] + box["height"] / 2), ("low", box["y"] + box["height"] - 20)):
                for start in (0,):
                    page.evaluate("([s, v]) => document.querySelector(s).scrollTo({left: v, behavior: 'instant'})", [sel, start])
                    page.wait_for_timeout(400)
                    for by in (-150, -150, +150):
                        a = page.evaluate("(s) => Math.round(document.querySelector(s).scrollLeft)", sel)
                        x = 300 if by < 0 else 80
                        cdp.send("Input.dispatchTouchEvent", {"type": "touchStart", "touchPoints": [{"x": x, "y": y}]})
                        for i in range(1, 11):
                            cdp.send("Input.dispatchTouchEvent", {"type": "touchMove", "touchPoints": [{"x": x + by * i / 10, "y": y}]})
                            page.wait_for_timeout(16)
                        cdp.send("Input.dispatchTouchEvent", {"type": "touchEnd", "touchPoints": []})
                        page.wait_for_timeout(1500)
                        b = page.evaluate("(s) => Math.round(document.querySelector(s).scrollLeft)", sel)
                        opened = page.locator('[data-key^="file-"]').count()
                        print(f"swipe {y_name} finger {by:+}: {a}->{b}, panel files {opened}")
            ctx.close()
        browser.close()


if __name__ == "__main__":
    main()
