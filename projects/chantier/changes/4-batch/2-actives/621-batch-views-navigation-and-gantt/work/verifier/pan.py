# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""Every way of panning the three views, from a place that can move; drag against click."""

import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from board import PC, PHONE, SEL, board, context, open_tab  # noqa: E402

OWN = 'a, button, input, select, textarea, label, .card, .blk, .lhead, [data-nav], [data-open], [role="link"], [role="button"]'

BG = """([sel, own, fx]) => {
  const box = document.querySelector(sel), r = box.getBoundingClientRect();
  for (let y = r.bottom - 16; y > r.top + 20; y -= 6) {
    const x = r.left + box.clientWidth * fx;
    const e = document.elementFromPoint(x, y);
    if (!e || !box.contains(e)) continue;
    const o = e.closest(own);
    if (o && box.contains(o)) continue;
    return [Math.round(x), Math.round(y)];
  }
  return null;
}"""

WHEEL_LOG = """() => { window.__w = []; window.addEventListener('wheel', (e) => window.__w.push(
  { shift: e.shiftKey, ctrl: e.ctrlKey, dx: e.deltaX, dy: e.deltaY, prevented: e.defaultPrevented }), { passive: true });
  window.__clicks = 0; document.addEventListener('click', () => window.__clicks++); }"""


def left(page, sel):
    return page.evaluate("(s) => Math.round(document.querySelector(s).scrollLeft)", sel)


def put(page, sel, value):
    page.evaluate("([s, v]) => document.querySelector(s).scrollTo({left: v, behavior: 'instant'})", [sel, value])
    page.wait_for_timeout(250)
    return left(page, sel)


def settle(page):
    page.wait_for_timeout(500)


def main_top(page):
    return page.evaluate("document.querySelector('.main').scrollTop")


def keys(page, sel, start):
    out = {}
    for name, key in (("ArrowLeft", "ArrowLeft"), ("ArrowRight", "ArrowRight")):
        a = put(page, sel, start)
        page.focus(sel)
        page.keyboard.press(key)
        settle(page)
        out[name] = f"{a}->{left(page, sel)}"
    return out


def buttons(page, sel, start):
    out = {}
    for way in ("left", "right"):
        a = put(page, sel, start)
        b = page.locator(f'.vctl [data-pan="{way}"]')
        if not (b.is_visible() and b.is_enabled()):
            out["button " + way] = "hidden" if not b.is_visible() else "disabled"
            continue
        b.click()
        settle(page)
        out["button " + way] = f"{a}->{left(page, sel)}"
    return out


def wheels(page, sel, start, point):
    out = {}
    for name, mods, dx, dy in (
        ("shift wheel up -100", "Shift", 0, -100),
        ("shift wheel down +100", "Shift", 0, 100),
        ("bare wheel up -100", None, 0, -100),
        ("bare wheel down +100", None, 0, 100),
        ("horizontal wheel -80", None, -80, 0),
    ):
        a = put(page, sel, start)
        page.evaluate("(s) => { const b = document.querySelector(s); b.scrollTop = 0; window.__w = []; }", sel)
        page.mouse.move(*point)
        if mods:
            page.keyboard.down(mods)
        page.mouse.wheel(dx, dy)
        settle(page)
        if mods:
            page.keyboard.up(mods)
        top = page.evaluate("(s) => Math.round(document.querySelector(s).scrollTop)", sel)
        out[name] = f"left {a}->{left(page, sel)}, top 0->{top}, event {page.evaluate('window.__w')}"
    return out


def drag(page, sel, start, point, by):
    a = put(page, sel, start)
    page.evaluate("window.__clicks = 0")
    page.mouse.move(*point)
    cursor = page.evaluate("([s]) => getComputedStyle(document.querySelector(s)).cursor", [sel])
    page.mouse.down()
    page.mouse.move(point[0] + by, point[1], steps=8)
    during = page.evaluate("([s]) => [document.querySelector(s).classList.contains('panning'), getComputedStyle(document.querySelector(s)).cursor]", [sel])
    page.mouse.up()
    settle(page)
    files = page.locator('[data-key^="file-"]').count()
    return f"drag {by:+}: {a}->{left(page, sel)}, cursor {cursor} then panning/{during}, clicks heard {page.evaluate('window.__clicks')}, panel files {files}"


def swipe(page, cdp, sel, start, point, by):
    a = put(page, sel, start)
    x, y = point
    cdp.send("Input.dispatchTouchEvent", {"type": "touchStart", "touchPoints": [{"x": x, "y": y}]})
    for i in range(1, 11):
        cdp.send("Input.dispatchTouchEvent", {"type": "touchMove", "touchPoints": [{"x": x + by * i / 10, "y": y}]})
        page.wait_for_timeout(16)
    cdp.send("Input.dispatchTouchEvent", {"type": "touchEnd", "touchPoints": []})
    page.wait_for_timeout(1200)
    return f"touch swipe finger {by:+}: {a}->{left(page, sel)}, page scrollTop {main_top(page)}, panel files {page.locator('[data-key^=\"file-\"]').count()}"


def show(name, value):
    if isinstance(value, dict):
        for k, v in value.items():
            print(f"  {name} {k}: {v}")
    else:
        print(f"  {value}")


def main():
  with sync_playwright() as pw:
    browser = pw.chromium.launch()
    with board() as (url, _):
        for size, tab in ((PC, "timeline"), (PC, "gantt"), (PC, "kanban"), (PHONE, "timeline"), (PHONE, "gantt"), (PHONE, "kanban")):
            ctx = context(browser, size)
            page = ctx.new_page()
            errors = []
            page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
            page.on("pageerror", lambda e: errors.append(str(e)))
            open_tab(page, url, tab)
            page.evaluate(WHEEL_LOG)
            sel = SEL[tab]
            if tab == "gantt" and size == PC:
                page.click('.vctl [data-zoom="in"]')
                page.click('.vctl [data-zoom="in"]')
                settle(page)
            width = page.evaluate("(s) => { const b = document.querySelector(s); return [b.clientWidth, b.scrollWidth]; }", sel)
            now = left(page, sel)
            print(f"== {size[0]} {tab}: client/scroll width {width}, scrollLeft as opened {now}, tabindex {page.get_attribute(sel, 'tabindex')}, label {page.get_attribute(sel, 'aria-label')!r}")
            if width[1] <= width[0]:
                print("  nothing to scroll sideways; buttons", page.evaluate("[...document.querySelectorAll('[data-pan]')].map(b => b.hidden)"))
                point = page.evaluate(BG, [sel, OWN, 0.5])
                if point:
                    show("w", wheels(page, sel, 0, point))
                ctx.close()
                continue
            room = width[1] - width[0]
            if tab == "timeline":
                start = room  # "now"
                right = page.locator('.vctl [data-pan="right"]')
                put(page, sel, start)
                print("  at now: right button disabled", right.is_disabled(), "left disabled", page.locator('.vctl [data-pan="left"]').is_disabled())
            elif tab == "kanban":
                start = 0
            else:
                start = room // 2
            point = page.evaluate(BG, [sel, OWN, 0.5])
            print("  background point", point, "from", start)
            if size == PC:
                show("d", drag(page, sel, start, point, +90))
                if start < room:
                    show("d", drag(page, sel, start, point, -90))
            else:
                if tab == "kanban":
                    show("d", drag(page, sel, room // 2, point, +60))
                    show("d", drag(page, sel, room // 2, point, -60))
                cdp = ctx.new_cdp_session(page)
                if start > 0:
                    show("s", swipe(page, cdp, sel, start, point, +150))
                if start < room:
                    show("s", swipe(page, cdp, sel, start, point, -150))
            show("b", buttons(page, sel, start if tab != "kanban" else room // 2))
            if tab == "kanban":
                show("b-from-0", buttons(page, sel, 0))
                show("b-from-end", buttons(page, sel, room))
            show("k", keys(page, sel, start if tab != "kanban" else room // 2))
            show("w", wheels(page, sel, start if tab != "kanban" else room // 2, point))
            print("  page scrollTop after all:", main_top(page), "console errors:", errors)
            ctx.close()
    browser.close()


if __name__ == "__main__":
    main()
