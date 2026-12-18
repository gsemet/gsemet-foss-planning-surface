# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""Verifier probe for CR-646: the Kanban scroll shadow in a real browser, on the demo data.
usage: probe.py <checkout> <mode> [outdir]   mode: explore | checks | shots
"""

import json
import shutil
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(sys.argv[1]).resolve() / "scripts"))
import docs_screenshots as ds  # noqa: E402
from playwright.sync_api import sync_playwright  # noqa: E402

root = Path(sys.argv[1]).resolve()
mode = sys.argv[2]
out = Path(sys.argv[3]).resolve() if len(sys.argv) > 3 else None
ds.Cfg.root = root
ds.Cfg.demo = root / "docs" / "demo"

STATE = """() => [...document.querySelectorAll('.bkanban .column-body')].map(b => ({
  shade: b.dataset.shade ?? null, top: b.scrollTop, h: b.clientHeight, len: b.scrollHeight,
  cards: b.children.length,
  before: getComputedStyle(b, '::before').opacity, after: getComputedStyle(b, '::after').opacity,
  pe: getComputedStyle(b, '::after').pointerEvents}))"""


def new_page(pw, browser, url, size="pc", errors=None, touch=False):
    vp = ds.SIZES[size]
    ctx = browser.new_context(
        viewport=vp, locale="en-US", timezone_id="UTC", color_scheme="light",
        reduced_motion="reduce", device_scale_factor=1,
        is_mobile=touch, has_touch=touch,
    )
    ctx.clock.set_fixed_time(ds.CLOCK)
    ctx.route_web_socket("**/api/v1/ws", ds.fix_board_socket)
    ctx.route("**/api/v1/call/board.get", ds.fix_board_call)
    page = ctx.new_page()
    if errors is not None:
        page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
        page.on("pageerror", lambda e: errors.append(str(e)))
    return ctx, page


def kanban(page, url, extra=""):
    ds.goto(page, url, "batch&t=kanban" + extra, "shop-api")
    page.wait_for_selector(".bkanban .column-body")
    ds.settle(page)


def st(page):
    return page.evaluate(STATE)


def show(label, page):
    print(label, json.dumps(st(page)))


def scroll(page, i, to):
    page.evaluate(
        "([i, to]) => { const b = document.querySelectorAll('.bkanban .column-body')[i];"
        " b.scrollTop = to === 'end' ? b.scrollHeight : to; }", [i, to])
    page.wait_for_timeout(250)


def checks(page, url, browser, pw):
    show("1 initial", page)
    for to in (0, "mid", "end"):
        v = to
        if to == "mid":
            v = page.evaluate("() => { const b=document.querySelectorAll('.bkanban .column-body')[1]; return (b.scrollHeight-b.clientHeight)/2 }")
        scroll(page, 1, v)
        show(f"1 col2 scroll={to}", page)
    # 1px from each end
    mx = page.evaluate("() => { const b=document.querySelectorAll('.bkanban .column-body')[1]; return b.scrollHeight-b.clientHeight }")
    scroll(page, 1, mx - 1)
    show("1 col2 1px from end", page)
    scroll(page, 1, 1)
    show("1 col2 1px from top", page)
    scroll(page, 1, 0)
    # 2 window taller / shorter
    page.set_viewport_size({"width": 1400, "height": 3000}); page.wait_for_timeout(500)
    show("2 tall 3000", page)
    page.set_viewport_size({"width": 1400, "height": 860}); page.wait_for_timeout(500)
    show("2 back 860 (no scroll)", page)
    page.set_viewport_size({"width": 1400, "height": 500}); page.wait_for_timeout(500)
    show("2 short 500", page)
    page.set_viewport_size({"width": 1400, "height": 860}); page.wait_for_timeout(300)
    # 4 zoom and compact
    print("zoom controls:", page.evaluate("() => [...document.querySelectorAll('.bkanban button, .bkanban [data-zoom], .bkanban [data-compact], .bkanban input')].map(e => e.outerHTML.slice(0,140))"))


with sync_playwright() as pw:
    work = Path(tempfile.mkdtemp(prefix="chantier-docs-"))
    ds.set_scrub(work)
    surface = ds.make_surface(work)
    home = work / "home"; home.mkdir()
    proc, url = ds.start_board(surface, home)
    try:
        browser = pw.chromium.launch()
        errors = []
        ctx, page = new_page(pw, browser, url, errors=errors)
        kanban(page, url)
        if mode == "explore":
            show("initial", page)
            print(page.evaluate("() => document.querySelector('.bkanban').outerHTML.slice(0,1500)"))
        elif mode == "checks":
            exec(open(Path(__file__).with_name("checks_more.py")).read())
        elif mode == "x":
            exec(open(Path(__file__).with_name("checks_x.py")).read())
        elif mode == "shots":
            out.mkdir(parents=True, exist_ok=True)
            show("top", page)
            page.screenshot(path=str(out / "kanban-top.png"), animations="disabled", caret="hide")
            mid = page.evaluate("() => { const b=document.querySelectorAll('.bkanban .column-body')[1]; return (b.scrollHeight-b.clientHeight)/2 }")
            scroll(page, 1, mid)
            show("mid", page)
            page.screenshot(path=str(out / "kanban-middle.png"), animations="disabled", caret="hide")
        print("console errors:", errors)
        browser.close()
    finally:
        ds.stop(proc)
        shutil.rmtree(work, ignore_errors=True)
