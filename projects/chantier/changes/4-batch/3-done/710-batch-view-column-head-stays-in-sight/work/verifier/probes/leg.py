# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
import sys
from playwright.sync_api import sync_playwright
sys.path.insert(0, __file__.rsplit("\\", 1)[0])
from lib import *  # noqa
Q = """() => { const l = document.querySelector('.batch .glegend'); const u = document.querySelector('.gunder');
  u.scrollTop += l.getBoundingClientRect().bottom - u.getBoundingClientRect().bottom + 8;
  const items = [...l.querySelectorAll('*')].filter((e) => !e.children.length && e.textContent.trim() && e.getClientRects().length);
  let seen = 0; for (const e of items) { const r = e.getBoundingClientRect(); const at = document.elementFromPoint(r.left + 2, r.top + r.height / 2); if (at === e || e.contains(at)) seen++; }
  const r = l.getBoundingClientRect(); const ur = u.getBoundingClientRect();
  return { legend: [Math.round(r.top), Math.round(r.bottom)], region: [Math.round(ur.top), Math.round(ur.bottom)], items: items.length, seen }; }"""
with sync_playwright() as pw:
    b = pw.chromium.launch()
    for size in ("375t", "700", "900"):
        for tab in ("graph", "dag"):
            with page_of(b, size) as page:
                open_tab(page, tab)
                page.wait_for_timeout(300)
                print(size, tab, page.evaluate(Q))
    b.close()
