# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""C16 (paused), closed batch made long enough to scroll, repaint, tab change, resize, full page head hit."""
import json
import shutil
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

sys.path.insert(0, __file__.rsplit("\\", 1)[0])
from lib import *  # noqa: E402,F403

P = Path(__file__).parent / "a" / "surface" / "projects"
RUN = P / "shop-api" / "changes" / "4-batch" / "batch.json"
ARCH = P / "mobile-app" / "changes" / "5-archives"
REC = ARCH / "batches" / "batch-01.json"
PARTS = [".main > .head", ".titlerow", "#notice", ".pbanner", ".batch .note", ".batch .tabs", ".batch .vbar", ".batch .bhd"]
HIT = """(s) => { const e = document.querySelector(s); if (!e) return 'absent'; const r = e.getBoundingClientRect();
  const at = document.elementFromPoint(r.left + r.width/2, r.top + r.height/2); return e === at || e.contains(at) ? 'ok' : 'hit ' + at?.tagName + '.' + at?.getAttribute('class'); }"""
HEADTEXT = "[...document.querySelectorAll('.batch .bhd')].map((e) => e.innerText.replace(/\\s+/g, ' ').trim())"
STATE = """(() => { const g = document.querySelector('.gunder'); const m = document.querySelector('.main'); return {
  under: g && [Math.round(g.scrollTop), g.scrollHeight - g.clientHeight], main: [Math.round(m.scrollTop), m.scrollHeight - m.clientHeight],
  low: m.hasAttribute('data-low'), heads: document.querySelectorAll('.batch .bhd').length, stay: !!document.querySelector('.batch.stay') }; })()"""


def through(page, label):
    out, moved = [], []
    base = rects(page, PARTS)
    vh = page.viewport_size["height"]
    for name, f in (("top", None), ("middle", 0.5), ("end", 1.0)):
        if f is not None:
            left = vs(page, f"(e.scrollHeight - e.clientHeight) * {f} - e.scrollTop")
            if left > 0:
                read_on(page, left, vh - 120)
        now = rects(page, PARTS)
        moved += [(name, k, base[k], now[k]) for k in PARTS if base[k] and (not now[k] or any(abs(a - b) > 1 for a, b in zip(base[k], now[k])))]
        hits = [page.evaluate(HIT, s) for s in (".titlerow h1", ".pbanner", ".batch .bhd") if page.query_selector(s)]
        out.append((name, vs(page, "[e.className, Math.round(e.scrollTop), e.scrollHeight - e.clientHeight]"), hits))
    print(label, "moved", moved or "none", "\n   ", out, "\n    parts", {k: v for k, v in base.items() if v})


with sync_playwright() as pw:
    br = pw.chromium.launch()
    print("--- C16 paused")
    keep = RUN.read_bytes()
    try:
        d = json.loads(keep)
        d["status"] = "paused"
        RUN.write_text(json.dumps(d), encoding="utf-8")
        for size in ("900", "900t", "375t"):
            for tab in ("graph", "dag"):
                with page_of(br, size) as page:
                    open_tab(page, tab)
                    page.wait_for_selector(".pbanner", timeout=5000)
                    print(size, tab, "banner:", page.inner_text(".pbanner").replace("\n", " ")[:80], "| head:", page.evaluate(HEADTEXT), page.evaluate(STATE))
                    through(page, f"{size} {tab}")
                    page.screenshot(path=str(SHOTS / f"paused-{tab}-{size}.png"), animations="disabled", caret="hide")
    finally:
        RUN.write_bytes(keep)

    print("--- repaint keeps place")
    for size in ("375t", "900", "900low"):
        for tab in ("graph", "dag"):
            try:
                with page_of(br, size) as page:
                    open_tab(page, tab)
                    read_on(page, 200, page.viewport_size["height"] - 120)
                    before = (page.evaluate(STATE), page.evaluate(HEADTEXT))
                    d = json.loads(keep)
                    d["spent_usd"] = 71.5
                    RUN.write_text(json.dumps(d), encoding="utf-8")
                    page.wait_for_function("document.querySelector('.batch .bhd').innerText.includes('71.5')", timeout=20000)
                    page.wait_for_timeout(600)
                    print(size, tab, "before", before, "\n   after data change", page.evaluate(STATE), page.evaluate(HEADTEXT), page.evaluate(HIT, ".batch .bhd"))
            except Exception as error:  # noqa
                print(size, tab, "repaint:", str(error).splitlines()[0])
            finally:
                RUN.write_bytes(keep)

    print("--- tab change")
    for size in ("375t", "900", "900low"):
        for side in ("o", "a"):
            with page_of(br, size, side) as page:
                open_tab(page, "graph", side)
                read_on(page, 300, page.viewport_size["height"] - 120)
                seq = [("graph read", page.evaluate(STATE))]
                for t in ("Kanban", "DAG", "Timeline", "Graph"):
                    page.locator(".batch .tabs").get_by_text(t, exact=True).click(); page.wait_for_timeout(900)
                    r = rects(page, [".titlerow", ".batch .tabs", ".batch .bhd"])
                    seq.append((t, page.evaluate(STATE), [v and v[1] for v in r.values()]))
                print(side, size, "[title, tabs, head] tops:")
                for row in seq:
                    print("    ", row)

    print("--- resize")
    with page_of(br, "900") as page:
        open_tab(page, "graph")
        for w, h in ((900, 700), (1400, 860), (900, 700), (900, 400), (900, 700), (375, 812), (1400, 860), (375, 812)):
            page.set_viewport_size({"width": w, "height": h}); page.wait_for_timeout(1200)
            r = rects(page, [".batch .vbar", ".batch .bhd"])
            print((w, h), page.evaluate(STATE), r, page.evaluate(HIT, ".batch .bhd"), "page wider than window:", page.evaluate("document.documentElement.scrollWidth > innerWidth || document.querySelector('.main').scrollWidth > document.querySelector('.main').clientWidth"))

    print("--- full page head hit")
    for size in ("375t", "900"):
        for tab in ("graph", "dag"):
            with page_of(br, size) as page:
                open_tab(page, tab)
                page.locator(".batch .vbar [data-fullpage]").click(); page.wait_for_timeout(800)
                for f in (0, 0.5, 1):
                    page.evaluate(f"(() => {{ const b = document.querySelector('.batch .gbox'); b.scrollTop = (b.scrollHeight - b.clientHeight) * {f}; }})()"); page.wait_for_timeout(300)
                    print(size, tab, f, rects(page, [".batch .bhd"]), page.evaluate(HIT, ".batch .bhd"), page.evaluate(HIT, ".batch .vbar [data-fullpage]"))

    print("--- C2 closed batch with 12 more CRs")
    keep_rec = REC.read_bytes()
    added = []
    try:
        d = json.loads(keep_rec)
        src = ARCH / "260604-1410-31-tablet-layout"
        for n in range(41, 53):
            to = ARCH / f"260604-1430-{n}-copy"
            shutil.copytree(src, to)
            added.append(to)
            c = dict(d["crs"][0], cr=f"CR-{n}", title=f"Change Specification: Another tablet layout {n}", archive=f"5-archives/{to.name}", cost_usd=1.0)
            d["crs"].append(c)
        d["cost_usd"] = 27.95
        REC.write_text(json.dumps(d), encoding="utf-8")
        for size in ("375t", "900"):
            for tab in ("graph", "dag"):
                with page_of(br, size) as page:
                    open_tab(page, tab, project="mobile-app", batch="batch-01")
                    print(size, tab, "head:", page.evaluate(HEADTEXT), page.evaluate(STATE))
                    through(page, f"closed {size} {tab}")
                    page.screenshot(path=str(SHOTS / f"closedlong-{tab}-{size}.png"), animations="disabled", caret="hide")
    finally:
        REC.write_bytes(keep_rec)
        for folder in added:
            shutil.rmtree(folder)
    br.close()
