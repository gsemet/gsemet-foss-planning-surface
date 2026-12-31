# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""Widths around the breakpoints: which layout, the block through a scroll, where the PR column is and its end."""
import sys

from playwright.sync_api import sync_playwright

sys.path.insert(0, __file__.rsplit("\\", 1)[0])
from lib import *  # noqa: E402,F403

PARTS = [".titlerow", ".batch .tabs", ".batch .vbar", ".batch .bhd"]
INFO = """() => { const q = (s) => document.querySelector(s); const g = q('.gunder'); const p = q('.batch .prs'); const c = q('.batch .prcol'); const box = q('.batch .gbox'); const nav = q('.bnav')?.getBoundingClientRect(); const floor = nav && nav.height ? nav.top : innerHeight;
  const pr = p?.getBoundingClientRect(); const b = box.getBoundingClientRect();
  return { stay: !!q('.batch.stay'), heads: document.querySelectorAll('.batch .bhd').length, low: q('.main').hasAttribute('data-low'), under: !!g,
    pr: pr ? (pr.left >= b.right - 2 ? 'beside' : pr.top >= b.bottom - 2 ? 'below' : 'other') : 'none', prBottomOverFloor: pr && Math.round(pr.bottom - floor),
    prScroll: c && [c.scrollTop, c.scrollHeight - c.clientHeight], wider: q('.main').scrollWidth > q('.main').clientWidth }; }"""
END = """() => { const c = document.querySelector('.batch .prcol'); if (!c) return null; const all = [...document.querySelectorAll('.batch .prcol, .batch .prcol *')].filter((e) => e.scrollHeight > e.clientHeight + 1 && /auto|scroll/.test(getComputedStyle(e).overflowY));
  all.forEach((e) => { e.scrollTop = e.scrollHeight; }); const leaf = [...c.querySelectorAll('*')].filter((e) => !e.children.length && e.textContent.trim() && e.getClientRects().length).pop(); const r = leaf.getBoundingClientRect();
  const at = document.elementFromPoint(r.left + 3, r.top + r.height / 2); return { text: leaf.textContent.trim().slice(0, 40), bottom: Math.round(r.bottom), inner: all.map((e) => e.className), seen: leaf === at || leaf.contains(at) || at?.contains(leaf) }; }"""

with sync_playwright() as pw:
    br = pw.chromium.launch()
    for size in ((1024, 768, True), (1100, 800, True), (768, 1024, True), (960, 700, False), (1000, 700, False), (1001, 700, False), (1100, 700, False), (1200, 700, False), (320, 568, True)):
        for tab in ("graph", "dag"):
            with page_of(br, size) as page:
                open_tab(page, tab)
                info = page.evaluate(INFO)
                moved = []
                if info["stay"] and not info["low"]:
                    base = rects(page, PARTS)
                    for f in (0, 0.5, 1):
                        set_scroll(page, f)
                        now = rects(page, PARTS)
                        moved += [(f, k) for k in PARTS if base[k] and any(abs(a - b) > 1 for a, b in zip(base[k], now[k]))]
                else:
                    set_scroll(page, 1)
                page.evaluate("(() => { const g = document.querySelector('.gunder'); if (g) g.scrollTop = g.scrollHeight; })()")
                end = page.evaluate(END)
                print(size, tab, info, "moved", moved or "none", "\n      prs end", end)
                if tab == "graph":
                    page.screenshot(path=str(SHOTS / f"bp-{size[0]}x{size[1]}.png"), animations="disabled", caret="hide")
    br.close()
