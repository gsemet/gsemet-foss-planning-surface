# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""The Verifier's own probe of the Gantt's mouse drag in Chromium, on the scratch demo board.
Usage: uv run --script probe.py <file holding the board's printed address> <scratch data folder>.
Prints one line per case; never prints the address or the key."""

import json
import re
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

URL = re.search(r"board on (\S+) over", Path(sys.argv[1]).read_text(encoding="utf-8"))[1]
DATA = Path(sys.argv[2])
BOX = ".gscroll[data-pan-box]"
BATCH = {"running": ("shop-api", "batch&t=gantt"), "closed": ("mobile-app", "batch&b=batch-01&t=gantt")}

FIND = """(start) => {
  const box = document.querySelector('.gscroll[data-pan-box]');
  const r = box.getBoundingClientRect();
  const lab = box.querySelector('.gt-labels').getBoundingClientRect();
  const left = start === 'row' ? r.left : lab.right;
  const clip = { l: Math.max(left, 0) + 2, t: Math.max(r.top, 0) + 2,
    r: Math.min(r.right, innerWidth) - 3, b: Math.min(r.top + box.clientHeight, innerHeight) - 3 };
  const hit = (x, y, ok) => x >= clip.l && x <= clip.r && y >= clip.t && y <= clip.b
    && ok(document.elementFromPoint(x, y));
  const scan = (b, ok) => {
    for (const fy of [0.5, 0.25, 0.75]) for (const fx of [0.5, 0.25, 0.75, 0.1, 0.9]) {
      const x = b.left + b.width * fx, y = b.top + b.height * fy;
      if (hit(x, y, ok)) return [x, y];
    }
    return null;
  };
  if (start === 'background') {
    for (let y = clip.b; y > clip.t; y -= 9) for (let x = (clip.l + clip.r) / 2; x < clip.r; x += 13)
      if (hit(x, y, (e) => e?.matches('.gt-area'))) return [x, y];
    return null;
  }
  if (start === 'arrow') {
    for (const p of box.querySelectorAll('svg.gt-svg path[data-from]')) {
      const n = p.getTotalLength(), m = p.getScreenCTM();
      for (let i = 1; i < 20; i++) {
        const q = p.getPointAtLength((n * i) / 20).matrixTransform(m);
        if (hit(q.x, q.y, (e) => e?.matches('.gt-area'))) return [q.x, q.y];
      }
    }
    return null;
  }
  const sel = { bar: 'svg.gt-svg rect.seg', pill: '.gt-pill:not([hidden])', row: '.gt-row .tag.cr' }[start];
  for (const el of box.querySelectorAll(sel)) {
    const at = scan(el.getBoundingClientRect(), (e) => e && (e === el || el.contains(e)));
    if (at) return at;
  }
  return null;
}"""

SPY = """window.addEventListener('pointerdown', (e) => {
  const t = e.target;
  window.__press = t.tagName.toLowerCase() + (t.id ? '#' + t.id : '')
    + [...t.classList].map((c) => '.' + c).join('');
}, true);"""


def size(page):
    return page.eval_on_selector(BOX, "b => [b.scrollWidth, b.clientWidth]")


def left(page):
    return page.eval_on_selector(BOX, "b => Math.round(b.scrollLeft)")


def put(page, x):
    page.eval_on_selector(BOX, "(b, x) => { b.scrollLeft = x; }", x)
    page.wait_for_timeout(120)


def open_gantt(browser, batch, width, zoom=1, height=800, view=None):
    ctx = browser.new_context(
        viewport={"width": width, "height": height}, locale="en-US", timezone_id="UTC",
        reduced_motion="reduce",
    )
    ctx.clock.set_fixed_time("2026-06-18T10:30:00Z")
    ctx.add_init_script(SPY)
    page = ctx.new_page()
    project, v = BATCH[batch]
    base = URL.split("#", 1)[0]
    page.goto(f"{base}&p={project}&v={view or v}&lang=en")
    page.wait_for_selector(".tl .blk" if view else ".gt-svg rect.seg", state="attached")
    page.wait_for_timeout(700)
    if zoom > 1:
        button = page.locator('[data-zoom="in"]')
        presses = 0
        while presses < {2: 2, 4: 8}[zoom] and button.is_enabled():
            button.click()
            presses += 1
            page.wait_for_timeout(150)
    page.wait_for_timeout(300)
    return ctx, page


def target(page, start):
    sw, cw = size(page)
    top = sw - cw
    for pos in (top // 2, 0, top, top // 4, 3 * top // 4):
        put(page, pos)
        at = page.evaluate(FIND, start)
        if at:
            return at
    return None


def drag(page, at, dx, dy=0):
    page.evaluate("getSelection().removeAllRanges(); window.__press = null")
    page.mouse.move(*at)
    page.mouse.down()
    page.mouse.move(at[0] + dx, at[1] + dy, steps=10)
    page.wait_for_timeout(100)
    page.mouse.up()
    page.wait_for_timeout(200)


def attempt(page, at, distance=100):
    sw, cw = size(page)
    before = left(page)
    way = -1 if sw - cw - before >= before else 1  # the pointer's direction
    drag(page, at, way * distance)
    after = left(page)
    want = max(0, min(sw - cw, before - way * distance))
    return sw, cw, before, after, want, "left" if way < 0 else "right"


def matrix(browser):
    print("== matrix sample (file panel closed)")
    for batch in BATCH:
        for width in (420, 600, 1400):
            for zoom in (1, 4):
                ctx, page = open_gantt(browser, batch, width, zoom)
                for start in ("background", "bar", "pill", "arrow", "row"):
                    at = target(page, start)
                    if not at:
                        print(batch, width, zoom, start, "- not on screen")
                        continue
                    sw, cw, b, a, want, way = attempt(page, at)
                    press = page.evaluate("window.__press")
                    if sw <= cw:
                        res = "nothing to scroll" if a == b else "MOVED with nothing to scroll"
                    else:
                        res = "moved" if abs(a - want) <= 1 else "DID NOT FOLLOW"
                    print(batch, width, zoom, start, f"sw={sw} cw={cw} {b}->{a} want {want} {way}",
                          press, res)
                ctx.close()


def panel(browser):
    print("== file panel open (running; opened by a CR row)")
    for width in (600, 1400):
        ctx, page = open_gantt(browser, "running", width, 4)
        sw, cw = size(page)
        put(page, (sw - cw) // 2)
        points = {s: page.evaluate(FIND, s) for s in ("background", "bar", "pill")}
        page.locator(".gt-row").first.click()
        page.wait_for_selector("#backdrop.open", state="attached")
        page.wait_for_timeout(500)
        for start, at in points.items():
            if not at:
                print(width, start, "- not on screen")
                continue
            b = left(page)
            drag(page, at, -100)
            still_open = page.locator("#backdrop.open").count()
            print(width, start, f"{b}->{left(page)}", page.evaluate("window.__press"),
                  f"panel open after={bool(still_open)}")
            if not still_open:
                page.locator(".gt-row").first.click()
                page.wait_for_selector("#backdrop.open", state="attached")
                page.wait_for_timeout(500)
        ctx.close()
    ctx, page = open_gantt(browser, "closed", 1400, 4)
    opens = page.eval_on_selector_all(
        "[data-open]", "els => els.filter(e => e.offsetParent !== null).map(e => e.className)"
    )
    arrows = page.locator("svg.gt-svg path[data-from]").count()
    print("closed batch: visible [data-open] elements:", len(opens), opens[:6], "arrows:", arrows)
    ctx.close()


def rows(browser):
    print("== drag from a CR row")
    for batch, width, zoom in (("running", 420, 1), ("running", 600, 4), ("running", 1400, 4),
                               ("running", 1400, 1), ("closed", 1400, 4)):
        for guard in (False, True):
            ctx, page = open_gantt(browser, batch, width, zoom)
            if guard:  # control: no text selection possible, to test the cause the PR body names
                page.evaluate(
                    "() => { const s = new CSSStyleSheet(); s.replaceSync('*{user-select:none"
                    "!important}'); document.adoptedStyleSheets = [...document.adoptedStyleSheets, s]; }"
                )
            for distance, way in ((100, -1), (200, -1), (100, 1)):
                sw, cw = size(page)
                put(page, (sw - cw) // 2)
                at = page.evaluate(FIND, "row")
                b = left(page)
                drag(page, at, way * distance)
                chars = page.evaluate("getSelection().toString().length")
                print(batch, width, zoom, "user-select:none" if guard else "as shipped",
                      f"pointer {way * distance} sw={sw} cw={cw} {b}->{left(page)} selected={chars}",
                      "panel opened" if page.locator("#backdrop.open").count() else "")
            ctx.close()


def widths(browser):
    print("== zoom 1, window width sweep (height 800): widths where the box overflows sideways")
    for batch in BATCH:
        ctx, page = open_gantt(browser, batch, 2000, 1)
        over, tried = [], []
        for width in range(360, 2001, 10):
            page.set_viewport_size({"width": width, "height": 800})
            page.wait_for_timeout(150)
            sw, cw = size(page)
            tried.append(width)
            if sw > cw + 1:
                col = page.eval_on_selector(".gt-labels", "e => e.offsetWidth")
                over.append((width, sw, cw, col))
        print(batch, f"tried {len(tried)} widths 360..2000 step 10; overflow at {len(over)}:")
        for row in over:
            print("   width=%d sw=%d cw=%d col=%d" % row)
        ctx.close()
    ctx, page = open_gantt(browser, "running", 1280, 1)
    at = target(page, "background")
    sw, cw, b, a, want, way = attempt(page, at)
    print(f"running 1280 zoom 1 background sw={sw} cw={cw} {b}->{a} want {want} {way}")
    ctx.close()


def repaint(browser):
    print("== drag held across a repaint (running)")
    changed = 10
    for width, zoom, start in ((900, 2, "background"), (1400, 4, "bar"), (1400, 4, "pill")):
        ctx, page = open_gantt(browser, "running", width, zoom)
        at = target(page, start)
        old = page.query_selector(BOX)
        b = left(page)
        page.mouse.move(*at)
        page.mouse.down()
        page.mouse.move(at[0] - 40, at[1], steps=5)
        page.wait_for_timeout(100)
        half = left(page)
        changed += 1
        title = f"Repainted title {changed}"
        record = DATA / "s/projects/shop-api/changes/4-batch/batch.json"
        data = json.loads(record.read_text(encoding="utf-8"))
        next(c for c in data["crs"] if c["id"] == "CR-143")["title"] = title
        record.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8", newline="\n")
        page.wait_for_function(
            "t => document.querySelector('.gt-row[data-id=\\'CR-143\\'] .gt-name')?.textContent.includes(t)",
            arg=title, timeout=30000,
        )  # the page has repainted with the new title, the mouse still down
        replaced = not old.evaluate("e => e.isConnected")
        page.wait_for_timeout(300)
        painted = left(page)
        page.mouse.move(at[0] - 100, at[1], steps=5)
        page.wait_for_timeout(100)
        page.mouse.up()
        page.wait_for_timeout(200)
        print(width, zoom, start, f"before={b} half={half} repainted={painted} end={left(page)}",
              f"repaint seen={title!r} box element replaced={replaced}")
        ctx.close()


def timeline(browser):
    print("== Timeline lane head drag (running)")
    ctx, page = open_gantt(browser, "running", 900, 1, view="batch&t=timeline")
    for _ in range(3):
        page.locator('[data-zoom="in"]').click()
        page.wait_for_timeout(150)
    box = page.locator("[data-pan-box]")
    box.evaluate("b => { b.scrollLeft = 100; }")
    page.wait_for_timeout(200)
    head = page.locator(".lhead").first.bounding_box()
    at = (head["x"] + head["width"] / 2, head["y"] + head["height"] / 2)
    b = box.evaluate("b => [b.scrollLeft, b.scrollWidth, b.clientWidth]")
    drag(page, at, -80)
    print("lane head", f"{b[0]}->{box.evaluate('b => b.scrollLeft')} sw={b[1]} cw={b[2]}",
          page.evaluate("window.__press"))
    ctx.close()


with sync_playwright() as pw:
    chromium = pw.chromium.launch()
    print("chromium", chromium.version)
    for step in sys.argv[3].split(","):
        {"matrix": matrix, "panel": panel, "rows": rows, "widths": widths, "repaint": repaint,
         "timeline": timeline}[step](chromium)
    chromium.close()
