# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""Drag against click, the keys that keep their meaning, one binding after tab changes, the live
redraw, and the facts the description states."""

import json
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from board import PC, PHONE, SEL, board, context, open_tab  # noqa: E402
from pan import BG, OWN, put, left  # noqa: E402

FILES = '[data-key^="file-"]'


def wait(page, ms=500):
    page.wait_for_timeout(ms)


def centre(page, selector, box_sel):
    """The centre of the first `selector` element wholly in the box's visible part."""
    return page.evaluate("""([s, b]) => { const r = document.querySelector(b).getBoundingClientRect();
      for (const e of document.querySelectorAll(s)) { const q = e.getBoundingClientRect();
        const x = q.left + q.width / 2, y = q.top + q.height / 2;
        if (x > r.left && x < r.right && y > r.top && y < r.bottom && e.contains(document.elementFromPoint(x, y))) return [x, y]; }
      return null; }""", [selector, box_sel])


def drag_over(page, sel, start, frm, to):
    put(page, sel, start)
    a = left(page, sel)
    page.evaluate("window.__clicks = 0")
    page.mouse.move(*frm)
    page.mouse.down()
    page.mouse.move(*to, steps=10)
    page.mouse.up()
    wait(page, 800)
    return f"{a}->{left(page, sel)}, clicks heard {page.evaluate('window.__clicks')}, panel files {page.locator(FILES).count()}"


def active(page):
    return page.evaluate("(() => { const e = document.activeElement; return e.getAttribute('data-key') || e.className || e.tagName; })()")


with sync_playwright() as pw:
    browser = pw.chromium.launch()
    with board() as (url, surface):
        count = "window.__clicks = 0; document.addEventListener('click', () => window.__clicks++)"
        for size, tab, target in ((PC, "timeline", ".lhead[data-open]"), (PC, "gantt", ".gt-labels .card"), (PHONE, "kanban", ".bkanban .card")):
            ctx = context(browser, size)
            page = ctx.new_page()
            open_tab(page, url, tab)
            page.evaluate(count)
            sel = SEL[tab]
            if tab == "gantt":
                for _ in range(2):
                    page.click('.vctl [data-zoom="in"]')
                    wait(page)
            if tab == "timeline":
                put(page, sel, 0)
            start = {"timeline": 600, "gantt": 300, "kanban": 0}[tab]
            by = -200 if tab == "kanban" else 150
            put(page, sel, start)
            bg = page.evaluate(BG, [sel, OWN, 0.8 if tab == "kanban" else 0.5])
            over = centre(page, target, sel)
            print(f"== {size[0]} {tab}: background {bg}, target {over}")
            print("  drag from background by", by, drag_over(page, sel, start, bg, (bg[0] + by, bg[1])))
            if tab == "kanban":
                print("  drag from background by +200 from the end", drag_over(page, sel, 575, bg, (bg[0] + 200, bg[1])))
                cdp = ctx.new_cdp_session(page)
                a = put(page, sel, 575)
                cdp.send("Input.dispatchTouchEvent", {"type": "touchStart", "touchPoints": [{"x": 150, "y": bg[1]}]})
                for i in range(1, 11):
                    cdp.send("Input.dispatchTouchEvent", {"type": "touchMove", "touchPoints": [{"x": 150 + 15 * i, "y": bg[1]}]})
                    wait(page, 16)
                cdp.send("Input.dispatchTouchEvent", {"type": "touchEnd", "touchPoints": []})
                wait(page, 1200)
                print("  touch swipe finger +150 from", a, "->", left(page, sel), "panel files", page.locator(FILES).count())
                put(page, sel, start)
                over = centre(page, target, sel)
            put(page, sel, start)
            over = centre(page, target, sel) or over
            print("  drag released over the target", drag_over(page, sel, start, bg, over))
            put(page, sel, start)
            over = centre(page, target, sel)
            page.evaluate("window.__clicks = 0")
            page.mouse.click(*bg)
            wait(page)
            print("  plain click on background: clicks heard", page.evaluate("window.__clicks"), "panel files", page.locator(FILES).count())
            page.mouse.click(*over)
            wait(page, 1200)
            print("  plain click on target: panel files", page.locator(FILES).count())
            ctx.close()

        ctx = context(browser, PC)
        page = ctx.new_page()
        open_tab(page, url, "timeline")
        sel = SEL["timeline"]
        print("== timeline keys")
        put(page, sel, 0)
        page.focus('.vctl [data-zoom="in"]')
        page.keyboard.press("Tab")
        print("  Tab from the last control ->", active(page))
        page.keyboard.press("Tab")
        first = active(page)
        print("  Tab again ->", first)
        for key in ("ArrowRight", "ArrowRight", "ArrowLeft", "ArrowDown", "ArrowUp"):
            page.keyboard.press(key)
            wait(page, 300)
            print(f"  {key} on a head or block -> focus {active(page)}, scrollLeft {left(page, sel)}")
        page.focus('[role="tab"][aria-selected="true"]')
        page.keyboard.press("ArrowRight")
        wait(page, 900)
        print("  tab bar ArrowRight ->", page.get_attribute('[role="tab"][aria-selected="true"]', "data-key"))
        print("== read-out")
        open_tab(page, url, "timeline")
        top = page.locator(sel).bounding_box()
        pos = centre(page, ".tl .blk", sel)
        page.mouse.move(*pos)
        wait(page)
        print("  hovering a block:", json.dumps(page.evaluate("(() => ({ readout: document.querySelector('.readout').textContent, hintShown: getComputedStyle(document.querySelector('.vhint')).display }))()")), "box before", top["y"], "after", page.locator(sel).bounding_box()["y"])
        print("== the now chip")
        put(page, sel, 0)
        jump = page.locator(".tl-jump")
        print("  at 0 chip visible", jump.is_visible())
        jump.click()
        wait(page, 900)
        print("  after click scrollLeft", left(page, sel), "chip visible", jump.is_visible())
        print("== focus when a button goes disabled")
        put(page, sel, 100)
        page.focus('.vctl [data-pan="left"]')
        page.keyboard.press("Enter")
        wait(page, 900)
        print("  scrollLeft", left(page, sel), "focus", active(page))
        print("== one binding after tab changes")
        for _ in range(3):
            for name in ("gantt", "kanban", "timeline"):
                page.click(f'[role="tab"][data-key$="{name}"]')
                wait(page, 700)
        a = put(page, sel, 800)
        box = page.locator(sel).bounding_box()
        page.mouse.move(box["x"] + 300, box["y"] + 200)
        page.keyboard.down("Shift")
        page.mouse.wheel(0, -100)
        wait(page)
        page.keyboard.up("Shift")
        print("  shift wheel", a, "->", left(page, sel))
        a = put(page, sel, 800)
        page.click('.vctl [data-pan="left"]')
        wait(page, 900)
        print("  left button", a, "->", left(page, sel), "(0.8 of", page.evaluate("(s) => document.querySelector(s).clientWidth - document.querySelector('[data-pan-stuck]')?.offsetWidth || document.querySelector(s).clientWidth", sel), ")")
        page.click('[role="tab"][data-key$="gantt"]')
        wait(page, 700)
        g = ".gt-area"
        w = page.locator(g).bounding_box()["width"]
        page.click('.vctl [data-zoom="in"]')
        wait(page)
        print("  gantt zoom in once: area", w, "->", page.locator(g).bounding_box()["width"], "ratio", round(page.locator(g).bounding_box()["width"] / w, 3))
        print("== live redraw")
        batch = surface / "projects/shop-api/changes/4-batch/batch.json"
        for tab, ratio in (("timeline", None), ("gantt", None)):
            page.click(f'[role="tab"][data-key$="{tab}"]')
            wait(page, 900)
            page.click('.vctl [data-zoom="in"]')
            wait(page)
            box_sel = SEL[tab]
            canvas = ".tl-canvas" if tab == "timeline" else ".gt-area"
            put(page, box_sel, 100)
            before = (page.locator(canvas).bounding_box()["width"], left(page, box_sel))
            word = f"LIVE-{tab}"
            text = batch.read_text(encoding="utf-8")
            batch.write_text(text.replace('"title": "Change Specification: The cart', f'"title": "{word} The cart') if tab == "timeline" else text.replace("LIVE-timeline", word), encoding="utf-8", newline="\n")
            page.wait_for_function("(w) => document.querySelector('[role=tabpanel]').innerHTML.includes(w)", arg=word, timeout=20000)
            wait(page, 800)
            print(f"  {tab}: new title drawn; canvas, scrollLeft before {before} after {(page.locator(canvas).bounding_box()['width'], left(page, box_sel))}")
        print("== description facts")
        page.click('[role="tab"][data-key$="gantt"]')
        wait(page)
        open_tab(page, url, "gantt")
        sel = SEL["gantt"]
        info = page.evaluate("(s) => { const b = document.querySelector(s); return { overflowX: b.scrollWidth - b.clientWidth, overflowY: b.scrollHeight - b.clientHeight, cursor: getComputedStyle(b).cursor }; }", sel)
        bg = page.evaluate(BG, [sel, OWN, 0.8])
        page.mouse.move(*bg)
        page.mouse.down()
        page.mouse.move(bg[0], bg[1] - 80, steps=8)
        page.mouse.up()
        print("  gantt zoom 1 pc:", info, "drag up 80 -> scrollTop", page.evaluate("(s) => document.querySelector(s).scrollTop", sel))
        for _ in range(3):
            if page.locator('.vctl [data-zoom="in"]').is_enabled():
                page.click('.vctl [data-zoom="in"]')
                wait(page)
        ticks = page.evaluate("""(s) => { const box = document.querySelector(s), r = box.getBoundingClientRect(), l = document.querySelector('.gt-labels').getBoundingClientRect().right;
          const all = [...document.querySelectorAll('.gt-svg text')].map((t) => ({ t: t.textContent, x: Math.round(t.getBoundingClientRect().left) }));
          const out = []; for (let x = 0; x <= box.scrollWidth - box.clientWidth; x += 40) { box.scrollLeft = x;
            out.push([x, [...document.querySelectorAll('.gt-svg text')].filter((t) => { const q = t.getBoundingClientRect(); return q.left >= l && q.right <= r.right && /^\\d\\d:\\d\\d$/.test(t.textContent) && q.top < r.top + 40; }).length]); }
          return { texts: all.slice(0, 8), axisLabelsVisibleByScroll: out }; }""", sel)
        print("  gantt max zoom ticks:", json.dumps(ticks))
        for width in (780, 761, 900):
            page.set_viewport_size({"width": width, "height": 860})
            open_tab(page, url, "gantt")
            print(f"  {width}px gantt zoom 1: pan buttons hidden", page.evaluate("[...document.querySelectorAll('[data-pan]')].map(b => b.hidden)"), "box", page.evaluate("(s) => { const b = document.querySelector(s); return [b.clientWidth, b.scrollWidth]; }", sel))
        for width, height in ((1400, 420), (812, 375)):
            page.set_viewport_size({"width": width, "height": height})
            for tab in ("timeline", "kanban"):
                open_tab(page, url, tab)
                print(f"  low window {width}x{height} {tab}: tabpanel height", page.locator('[role="tabpanel"]').bounding_box()["height"], "main client/scroll", page.evaluate("[document.querySelector('.main').clientHeight, document.querySelector('.main').scrollHeight]"))
        page.set_viewport_size({"width": 1400, "height": 860})
        open_tab(page, url, "timeline", lang="fr")
        print("  fr labels:", page.evaluate("[...document.querySelectorAll('.vctl button'), document.querySelector('[data-pan-box]')].map(e => e.getAttribute('aria-label'))"))
        ctx.close()

        ctx = context(browser, PHONE)
        page = ctx.new_page()
        for tab in ("timeline", "gantt", "kanban"):
            open_tab(page, url, tab)
            print(f"  phone {tab}: hint scroll/client width", page.evaluate("(() => { const l = document.querySelector('.vline'); return l ? [l.scrollWidth, l.clientWidth] : null; })()"))
            page.click(".prtoggle")
            wait(page)
            print(f"  phone {tab} panel open: every element placed under the box is inside .prbody, clipped above the box:", page.evaluate("""(s) => { const box = document.querySelector(s), bb = box.getBoundingClientRect().bottom, body = document.querySelector('.prbody');
                const under = [...document.querySelector('.view').querySelectorAll('*')].filter((e) => e.getBoundingClientRect().height > 0 && !box.contains(e) && e.getBoundingClientRect().top >= bb - 1);
                return [under.length, under.every((e) => body.contains(e)), getComputedStyle(body).overflowY, Math.round(body.getBoundingClientRect().bottom), Math.round(box.getBoundingClientRect().top)]; }""", SEL[tab]))
            page.click(".prtoggle")
        ctx.close()

        ctx = context(browser, PC, )
        ctx2 = browser.new_context(viewport={"width": 1400, "height": 860}, reduced_motion="no-preference", locale="en-US", timezone_id="UTC")
        ctx.close()
        page = ctx2.new_page()
        open_tab(page, url, "timeline")
        a = left(page, SEL["timeline"])
        page.click('.vctl [data-pan="left"]')
        samples = []
        for _ in range(6):
            wait(page, 60)
            samples.append(left(page, SEL["timeline"]))
        print("== motion allowed: left button from", a, "samples", samples)
        ctx2.close()
    browser.close()
