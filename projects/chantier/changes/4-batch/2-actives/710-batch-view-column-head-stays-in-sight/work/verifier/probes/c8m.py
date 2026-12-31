# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49", "pillow"]
# ///
"""C8: base (o) against head (a): the same pixels and the same scroll places."""
import io
import sys

from PIL import Image, ImageChops
from playwright.sync_api import sync_playwright

sys.path.insert(0, __file__.rsplit("\\", 1)[0])
from lib import *  # noqa: E402,F403

CASES = [("1400", "graph"), ("1400", "dag"), ("375t", "batches"), ("1400", "batches"), ("375t", "kanban"), ("900", "kanban"),
         ("375t", "timeline"), ("900", "timeline"), ("375t", "gantt"), ("900", "cards"), ("1400", "kanban"), ("1400", "timeline")]
GEO = """() => ['.main', '.titlerow', '.batch', '.batch .tabs', '.batch .vbar', '.gbox', '.batch .prs', '.glegend'].map((s) => { const e = document.querySelector(s); if (!e) return null;
  const r = e.getBoundingClientRect(); return [s, Math.round(r.left), Math.round(r.top), Math.round(r.width), Math.round(r.height), e.scrollTop, e.scrollHeight]; })"""

with sync_playwright() as pw:
    br = pw.chromium.launch()
    for size, tab in CASES:
        got = {}
        for side in ("o", "a"):
            with page_of(br, size, side) as page:
                if tab == "batches":
                    ds.goto(page, URLS[side], "batches", None)
                    ds.settle(page); page.wait_for_timeout(600)
                else:
                    open_tab(page, tab, side)
                    page.wait_for_timeout(300)
                page.mouse.move(1, 1)
                shot = lambda: Image.open(io.BytesIO(page.screenshot(animations="disabled", caret="hide"))).convert("RGB")
                first, geo1 = shot(), page.evaluate(GEO)
                # read on to the middle and the end, as a reader
                page.evaluate("(() => { for (const e of [document.querySelector('.main'), document.querySelector('.gbox')]) if (e) e.scrollTop = e.scrollHeight; })()")
                page.wait_for_timeout(400)
                second, geo2 = shot(), page.evaluate(GEO)
                got[side] = (first, geo1, second, geo2)
                pass
        o, a = got["o"], got["a"]
        out = []
        for i, j, name in ((0, 1, "open"), (2, 3, "scrolled")):
            diff = ImageChops.difference(o[i], a[i])
            w = o[i].width
            diff.paste((0, 0, 0), (0, 735, 250, 830) if w == 1400 else (160, 8, 200, 45))
            box = diff.getbbox()
            n = sum(1 for p in diff.get_flattened_data() if max(p) > 2) if box else 0
            out.append(f"{name}: pixels differing {n}" + (f" in {box} max {max(b[1] for b in diff.getextrema())}" if box else "") + f", geometry {'same' if o[j] == a[j] else 'DIFFERS'}")
            if o[j] != a[j]:
                out.append(str([(x, y) for x, y in zip(o[j], a[j]) if x != y]))
        print(size, tab, " | ".join(out))
    br.close()
