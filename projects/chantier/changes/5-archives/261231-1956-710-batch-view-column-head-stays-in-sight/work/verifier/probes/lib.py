import os
import sys
from contextlib import contextmanager
from pathlib import Path

W = Path(os.environ["CHECKOUT"])  # the checkout under test
S = Path(__file__).resolve().parent
sys.path.insert(0, str(W / "scripts"))
import docs_screenshots as ds  # noqa: E402

URLS = {}
for line in (S / "urls.txt").read_text().split():
    name, url = line.split("=", 1)
    URLS[name] = url
SIZES = {"375t": (375, 812, True), "700": (700, 800, False), "900": (900, 700, False),
         "900low": (900, 400, False), "375low": (375, 560, True), "1400": (1400, 860, False),
         "375p": (375, 812, True), "900t": (900, 700, True)}
SHOTS = S / "shots"
SHOTS.mkdir(exist_ok=True)


@contextmanager
def page_of(browser, size, side="a", lang="en"):
    width, height, touch = SIZES[size] if isinstance(size, str) else size
    ds.Cfg.lang = lang
    ds.set_scrub(S / side)
    ctx = browser.new_context(viewport={"width": width, "height": height},
                              locale="fr-FR" if lang == "fr" else "en-US", timezone_id="UTC",
                              color_scheme="light", reduced_motion="reduce",
                              device_scale_factor=1, is_mobile=touch, has_touch=touch)
    ctx.clock.set_fixed_time(ds.CLOCK)
    ctx.route_web_socket("**/api/v1/ws", ds.fix_board_socket)
    ctx.route("**/api/v1/call/board.get", ds.fix_board_call)
    page = ctx.new_page()
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("console", lambda m: m.type == "error" and errors.append(m.text))
    page._touch = touch
    try:
        yield page
    finally:
        if errors:
            print("  PAGE ERRORS", errors[:5])
        ctx.close()


def open_tab(page, tab, side="a", project="shop-api", batch=None):
    q = f"batch&t={tab}" + (f"&b={batch}" if batch else "")
    ds.goto(page, URLS[side], q, project)
    if tab == "graph":
        page.wait_for_selector(".graph .node", state="attached")
    if tab == "dag":
        page.wait_for_selector(".dagnode", state="attached")
    ds.settle(page)
    page.wait_for_timeout(400)


# every element that scrolls vertically now (and the document)
SCROLLERS = """() => {
  const out = [];
  for (const e of [document.scrollingElement, ...document.querySelectorAll('.app, .app *')]) {
    const o = getComputedStyle(e).overflowY;
    const can = e === document.scrollingElement ? true : /auto|scroll/.test(o);
    if (can && e.clientHeight > 0 && e.scrollHeight > e.clientHeight + 1)
      out.push([e.tagName.toLowerCase() + (e.classList.length ? '.' + [...e.classList].join('.') : ''),
        e.clientHeight, e.scrollHeight, Math.round(e.scrollTop)]);
  }
  return out;
}"""
# the one the view scrolls with: the nearest ancestor-or-self of the drawing's box that scrolls
VS = """(() => { for (let e = document.querySelector('.gbox'); e; e = e.parentElement) {
  const o = getComputedStyle(e).overflowY;
  if (/auto|scroll/.test(o) && e.scrollHeight > e.clientHeight + 1) return e; }
  return document.scrollingElement; })()"""
RECT = """(sels) => sels.map((s) => { const e = document.querySelector(s);
  if (!e || !e.getClientRects().length) return null; const r = e.getBoundingClientRect();
  return [r.left, r.top, r.width, r.height].map((n) => Math.round(n * 10) / 10); })"""


def rects(page, sels):
    return dict(zip(sels, page.evaluate(RECT, sels)))


def vs(page, expr):
    return page.evaluate(f"(() => {{ const e = {VS}; return {expr}; }})()")


def set_scroll(page, f):
    page.evaluate(f"(f) => {{ const e = {VS}; e.scrollTop = f * (e.scrollHeight - e.clientHeight); }}", f)
    page.wait_for_timeout(200)


def gesture(page, dy, x=None, y=None):
    """A real scroll gesture (finger or wheel): dy > 0 scrolls the content up (reads further)."""
    cdp = page.context.new_cdp_session(page)
    w, h = page.viewport_size["width"], page.viewport_size["height"]
    cdp.send("Input.synthesizeScrollGesture", {
        "x": x if x is not None else int(w / 2), "y": y if y is not None else int(h - 110),
        "yDistance": -dy, "xDistance": 0, "speed": 3000,
        "gestureSourceType": "touch" if page._touch else "mouse"})
    cdp.detach()
    page.wait_for_timeout(350)


def swipe(page, x, y, dy):
    cdp = page.context.new_cdp_session(page)
    cdp.send("Input.dispatchTouchEvent", {"type": "touchStart", "touchPoints": [{"x": x, "y": y}]})
    for i in range(1, 16):
        cdp.send("Input.dispatchTouchEvent", {"type": "touchMove", "touchPoints": [{"x": x, "y": y - dy * i / 15}]})
        page.wait_for_timeout(16)
    cdp.send("Input.dispatchTouchEvent", {"type": "touchEnd", "touchPoints": []})
    cdp.detach()
    page.wait_for_timeout(500)


def read_on(page, dist, y):
    """Scroll about `dist` further with the pointer at height y: wheel, or finger swipes."""
    x = int(page.viewport_size["width"] / 2)
    if not page._touch:
        gesture(page, dist, x=x, y=y)
        return
    start = vs(page, "e.scrollTop")
    for _ in range(40):
        if vs(page, "e.scrollTop") - start >= dist - 2 or vs(page, "e.scrollHeight - e.clientHeight - e.scrollTop") < 1:
            break
        swipe(page, x, y, 90)
