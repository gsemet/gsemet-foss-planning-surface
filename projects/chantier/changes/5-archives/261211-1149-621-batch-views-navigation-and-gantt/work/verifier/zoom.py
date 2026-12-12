# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""Zoom: Ctrl + wheel and buttons, anchor, bounds, kept through tab change, redraw and live redraw,
reload; none on the Kanban."""

import json
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from board import PC, PHONE, SEL, board, context, open_tab  # noqa: E402

LOG = """() => { window.__w = []; window.addEventListener('wheel', (e) => window.__w.push(
  { ctrl: e.ctrlKey, prevented: e.defaultPrevented }), { passive: true }); }"""

# what is measured: the time canvas's width, and the viewport x of some fixed instants
MEASURE = """(tab) => {
  const q = (s) => document.querySelector(s);
  if (tab === 'timeline') {
    const box = q('[data-scroll="timeline"]');
    return { canvas: q('.tl-canvas').offsetWidth, view: [box.clientWidth, box.scrollWidth], left: Math.round(box.scrollLeft),
      zoomBtns: [...document.querySelectorAll('[data-zoom]')].map((b) => b.dataset.zoom + (b.disabled ? ':off' : ':on')).join(' ') };
  }
  const box = q('.gscroll[data-scroll="gantt"]');
  return { canvas: Math.round(q('.gt-area').getBoundingClientRect().width), view: [box.clientWidth, box.scrollWidth], left: Math.round(box.scrollLeft),
    labels: q('.gt-labels').offsetWidth,
    zoomBtns: [...document.querySelectorAll('[data-zoom]')].map((b) => b.dataset.zoom + (b.disabled ? ':off' : ':on')).join(' ') };
}"""

# the marks: elements that stand for an instant, by a key stable through a redraw
MARKS = """(tab) => {
  if (tab === 'timeline')
    return [...document.querySelectorAll('.tl .blk')].map((e) => [e.dataset.key, e.getBoundingClientRect().left, e.getBoundingClientRect().top + e.offsetHeight / 2]);
  return [...document.querySelectorAll('.gt-svg rect')].map((e, i) => [String(i), e.getBoundingClientRect().left, e.getBoundingClientRect().top + e.getBoundingClientRect().height / 2]);
}"""


def m(page, tab):
    return page.evaluate(MEASURE, tab)


def wait(page):
    page.wait_for_timeout(400)


def pick(page, tab, x_target):
    """The mark nearest a viewport x."""
    return min(page.evaluate(MARKS, tab), key=lambda k: abs(k[1] - x_target))


def x_of(page, tab, key):
    return next(k[1] for k in page.evaluate(MARKS, tab) if k[0] == key)


def ctrl_wheel(page, x, y, dy):
    page.evaluate("window.__w = []")
    page.mouse.move(x, y)
    page.keyboard.down("Control")
    page.mouse.wheel(0, dy)
    wait(page)
    page.keyboard.up("Control")
    return page.evaluate("window.__w")


def until_off(page, way):
    n = 0
    button = page.locator(f'[data-zoom="{way}"]')
    while button.is_enabled() and n < 30:
        button.click()
        wait(page)
        n += 1
    return n


with sync_playwright() as pw:
    browser = pw.chromium.launch()
    with board() as (url, surface):
        for size, tab in ((PC, "timeline"), (PC, "gantt"), (PHONE, "timeline"), (PHONE, "gantt")):
            ctx = context(browser, size)
            page = ctx.new_page()
            errors = []
            page.on("console", lambda x: errors.append(x.text) if x.type == "error" else None)
            page.on("pageerror", lambda e: errors.append(str(e)))
            open_tab(page, url, tab)
            page.evaluate(LOG)
            sel = SEL[tab]
            one = m(page, tab)
            print(f"== {size[0]} {tab} zoom 1: {json.dumps(one)}")
            rect = page.locator(sel).bounding_box()
            mid = rect["x"] + rect["width"] / 2
            if size == PC:
                # put a mark in the middle of the box, with room both sides
                page.locator('[data-zoom="in"]').click()
                wait(page)
                key, x, y = pick(page, tab, mid)
                page.evaluate("([s, d]) => document.querySelector(s).scrollLeft += d", [sel, x - (mid + 40)])
                wait(page)
                for dy in (-100, -100, 100):
                    x = x_of(page, tab, key)
                    y = next(k[2] for k in page.evaluate(MARKS, tab) if k[0] == key)
                    before = m(page, tab)
                    events = ctrl_wheel(page, x, y, dy)
                    after = m(page, tab)
                    print(f"  ctrl wheel {dy:+} at mark x={x:.1f}: events {events}, canvas {before['canvas']}->{after['canvas']}, scrollLeft {before['left']}->{after['left']}, mark x now {x_of(page, tab, key):.1f}")
                for way in ("in", "out"):
                    key, x, y = pick(page, tab, mid)
                    page.evaluate("([s, d]) => document.querySelector(s).scrollLeft += d", [sel, x - mid])
                    wait(page)
                    x, before = x_of(page, tab, key), m(page, tab)
                    page.locator(f'[data-zoom="{way}"]').click()
                    wait(page)
                    after = m(page, tab)
                    print(f"  button {way} with mark at box middle ({mid:.0f}) x={x:.1f}: canvas {before['canvas']}->{after['canvas']}, mark x now {x_of(page, tab, key):.1f}")
            print("  zoom in until off:", until_off(page, "in"), json.dumps(m(page, tab)))
            top = m(page, tab)
            marks_top = {k: v for k, v, _ in page.evaluate(MARKS, tab)}
            print("  ctrl wheel at max:", ctrl_wheel(page, mid, rect["y"] + 100, -100), json.dumps(m(page, tab)))
            print("  zoom out until off:", until_off(page, "out"), json.dumps(m(page, tab)))
            print("  ctrl wheel at min:", ctrl_wheel(page, mid, rect["y"] + 100, 100), json.dumps(m(page, tab)))
            low = m(page, tab)
            marks_low = {k: v for k, v, _ in page.evaluate(MARKS, tab)}
            if size == PC:
                # time scale ratio max/zoom1, from the two marks farthest apart
                page.locator('[data-zoom="in"]').click()
                wait(page)
                until = 0
                page.reload()
                page.wait_for_selector(".tl .blk" if tab == "timeline" else ".gt-svg *", state="attached")
                wait(page)
                page.wait_for_timeout(600)
                page.evaluate(LOG)
                print("  after reload:", json.dumps(m(page, tab)), "(zoom 1 canvas was", one["canvas"], ")")
                marks_one = {k: v for k, v, _ in page.evaluate(MARKS, tab)}
                keys = sorted(marks_one, key=marks_one.get)
                a, b = keys[0], keys[-1]
                print(f"  distance between first and last mark: zoom1 {marks_one[b]-marks_one[a]:.1f}, max {marks_top[b]-marks_top[a]:.1f} (x{(marks_top[b]-marks_top[a])/(marks_one[b]-marks_one[a]):.3f}), min {marks_low[b]-marks_low[a]:.1f}")
                # kept through a tab change, a media redraw and a live redraw
                page.locator('[data-zoom="in"]').click()
                wait(page)
                z = m(page, tab)
                page.click('[role="tab"][data-key$="kanban"]')
                wait(page)
                page.click(f'[role="tab"][data-key$="{tab}"]')
                page.wait_for_timeout(800)
                print("  zoomed", z["canvas"], "; after tab change", m(page, tab)["canvas"])
                page.set_viewport_size({"width": 1000, "height": 860})
                page.wait_for_timeout(600)
                narrow = m(page, tab)["canvas"]
                page.set_viewport_size({"width": 1400, "height": 860})
                page.wait_for_timeout(600)
                print("  after 1000px and back (redraw): at 1000", narrow, "back at 1400", m(page, tab)["canvas"])
                page.evaluate("([s]) => document.querySelector(s).scrollLeft = 300", [sel])
                wait(page)
                before = m(page, tab)
                before_html = page.evaluate("document.querySelector('[role=tabpanel]').innerHTML.length")
                phase = "verifier" if tab == "timeline" else "coder"
                with (surface / "projects/shop-api/changes/4-batch/events.jsonl").open("a", encoding="utf-8", newline="\n") as f:
                    f.write(json.dumps({"t": "2026-06-18T10:29:00Z", "actor": "driver", "kind": "phase", "cr": "CR-142", "phase": phase}) + "\n")
                page.wait_for_timeout(4000)
                after_html = page.evaluate("document.querySelector('[role=tabpanel]').innerHTML.length")
                print("  live redraw: panel markup length", before_html, "->", after_html, "canvas", before["canvas"], "->", m(page, tab)["canvas"], "scrollLeft", before["left"], "->", m(page, tab)["left"])
            else:
                print("  phone zoom 1 canvas", one["canvas"], "max", top["canvas"], "min", low["canvas"])
            print("  page scrollTop", page.evaluate("document.querySelector('.main').scrollTop"), "visual viewport scale", page.evaluate("visualViewport.scale"), "console errors", errors)
            ctx.close()
        ctx = context(browser, PC)
        page = ctx.new_page()
        open_tab(page, url, "kanban")
        page.evaluate(LOG)
        rect = page.locator(SEL["kanban"]).bounding_box()
        print("== kanban: zoom buttons", page.locator("[data-zoom]").count(), "ctrl wheel", ctrl_wheel(page, rect["x"] + 200, rect["y"] + 300, -100))
        ctx.close()
    browser.close()
