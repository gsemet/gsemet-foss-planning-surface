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
    print("--- repaint keeps place")
    for size in ("375t", "900", "900low"):
        for side, tab in (("a", "graph"), ("a", "dag"), ("o", "graph")):
            try:
                RUN = Path(__file__).parent / side / "surface" / "projects" / "shop-api" / "changes" / "4-batch" / "batch.json"
                keep = RUN.read_bytes()
                with page_of(br, size, side) as page:
                    open_tab(page, tab, side)
                    read_on(page, 200, page.viewport_size["height"] - 120)
                    before = (page.evaluate(STATE), page.evaluate(HEADTEXT))
                    d = json.loads(keep)
                    d["spent_usd"] = 71.5
                    RUN.write_text(json.dumps(d), encoding="utf-8")
                    for _ in range(100):
                        if "71.5" in page.inner_text(".main"):
                            break
                        page.wait_for_timeout(200)
                    print(size, tab, "head shows new spend:", "71.5" in page.inner_text(".main"))
                    page.wait_for_timeout(600)
                    print(size, tab, "before", before, "\n   after data change", page.evaluate(STATE), page.evaluate(HEADTEXT), page.evaluate(HIT, ".batch .bhd"), side)
            except Exception as error:  # noqa
                print(size, tab, "repaint:", str(error).splitlines()[0])
            finally:
                RUN.write_bytes(keep)

    br.close()
