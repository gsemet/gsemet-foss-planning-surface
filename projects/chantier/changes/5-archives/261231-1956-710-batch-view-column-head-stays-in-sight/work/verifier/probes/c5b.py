# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
import sys
from playwright.sync_api import sync_playwright
sys.path.insert(0, __file__.rsplit("\\", 1)[0])
from lib import *  # noqa
# every popup now visible: positioned, not part of the page before the gesture
COVER = """(before) => { const h = document.querySelector('.batch .bhd').getBoundingClientRect(); const out = [];
  for (const e of document.querySelectorAll('body *')) { if (e.dataset.seen) continue; const s = getComputedStyle(e); if (!['absolute','fixed'].includes(s.position) || s.visibility === 'hidden' || s.display === 'none' || +s.opacity < 0.5) continue;
    const r = e.getBoundingClientRect(); if (r.width < 60 || r.height < 30 || r.bottom <= 0 || r.top >= innerHeight || r.right <= 0 || r.left >= innerWidth) continue;
    let n = 0, bad = 0; const by = new Set(); for (let y = Math.max(r.top,0) + 4; y < Math.min(r.bottom, innerHeight) - 4; y += 7) for (let x = Math.max(r.left,0) + 6; x < Math.min(r.right, innerWidth) - 6; x += 9) { const at = document.elementFromPoint(x, y); n++; if (!e.contains(at)) { bad++; by.add(at && at.tagName + '.' + at.getAttribute('class')); } }
    out.push({ cls: e.tagName + '.' + e.getAttribute('class'), box: [r.left, r.top, r.width, r.height].map(Math.round), overHead: r.top < h.bottom && r.bottom > h.top && r.left < h.right && r.right > h.left, n, bad, by: [...by].slice(0, 3) }); e.querySelectorAll('*').forEach((c) => c.dataset.seen = '1'); }
  document.querySelectorAll('[data-seen]').forEach((c) => delete c.dataset.seen); return out; }"""
VISIBLE_BUTTONS = """() => [...document.querySelectorAll('header button, header [data-menu], .head button, .titlerow button, .titlerow [aria-describedby], .batch .vbar button, .batch .vbar [aria-describedby], .batch .bhd [aria-describedby], .batch .glegend [aria-describedby]')]
  .filter((e) => { const r = e.getBoundingClientRect(); return r.width && r.height && getComputedStyle(e).visibility !== 'hidden'; })
  .map((e, i) => { e.dataset.probe = i; return [i, (e.getAttribute('aria-label') || e.textContent).trim().slice(0, 30), e.getAttribute('aria-describedby'), e.dataset.menu || '']; })"""

with sync_playwright() as pw:
    br = pw.chromium.launch()
    for size in sys.argv[1:]:
        with page_of(br, size) as page:
            open_tab(page, "graph")
            items = page.evaluate(VISIBLE_BUTTONS)
            print(size, "buttons", [(i, t, d, m) for i, t, d, m in items])
        for i, text, describedby, menu in items:
            if not (menu == "toggle" or describedby or "sync" in text.lower() or "?" in text):
                continue
            for where in (0, 0.5):
                with page_of(br, size) as page:
                    open_tab(page, "graph")
                    set_scroll(page, where)
                    page.evaluate(VISIBLE_BUTTONS)
                    el = page.locator(f'[data-probe="{i}"]')
                    if not el.count() or not el.first.is_visible():
                        continue
                    pos = el.first.bounding_box()
                    if pos["y"] < 0 or pos["y"] > page.viewport_size["height"] - 5:
                        continue
                    before = page.evaluate(COVER, None)
                    known = {(b["cls"], tuple(b["box"])) for b in before}
                    try:
                        if describedby:
                            el.first.hover(timeout=4000)
                        else:
                            el.first.click(timeout=4000)
                    except Exception as error:  # noqa
                        print(" ", text, where, "not actionable:", str(error).splitlines()[0]); continue
                    page.wait_for_timeout(700)
                    new = [p for p in page.evaluate(COVER, None) if (p["cls"], tuple(p["box"])) not in known]
                    print(" ", size, repr(text), "scroll", where, [{k: p[k] for k in ("cls", "box", "overHead", "n", "bad", "by")} for p in new][:4])
                    if any(p["overHead"] for p in new):
                        page.screenshot(path=str(SHOTS / f"pop-{size}-{i}-{int(where*10)}.png"), animations="disabled", caret="hide")
    br.close()
