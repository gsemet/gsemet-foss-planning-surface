# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""A low wide touch window with the sidebar folded: is every line of the PR column reachable, head and base?"""
import sys

from playwright.sync_api import sync_playwright

sys.path.insert(0, __file__.rsplit("\\", 1)[0])
from lib import *  # noqa: E402,F403

SWEEP = """() => { const q = (s) => document.querySelector(s); const m = q('.main'); const c = q('.batch .prcol');
  if (!c) return 'no prcol';
  const leaves = [...c.querySelectorAll('*')].filter((e) => !e.children.length && e.textContent.trim() && e.getClientRects().length);
  const boxes = [c, ...c.querySelectorAll('*')].filter((e) => e.scrollHeight > e.clientHeight + 1 && /auto|scroll/.test(getComputedStyle(e).overflowY));
  const scrollers = [m, q('.gunder')].filter((e) => e && e.scrollHeight > e.clientHeight + 1 && /auto|scroll/.test(getComputedStyle(e).overflowY));
  const seen = new Set(); const at = (e) => { const r = e.getBoundingClientRect(); const h = document.elementFromPoint(r.left + 3, r.top + r.height / 2); return !!h && (e === h || e.contains(h) || h.contains(e) && h !== document.body); };
  for (const s of (scrollers.length ? scrollers : [document.scrollingElement])) {
    const max = s.scrollHeight - s.clientHeight;
    for (let y = 0; y <= max + 39; y += 40) { s.scrollTop = y;
      for (let k = 0; ; k += 20) { boxes.forEach((b) => { b.scrollTop = k; }); leaves.forEach((l, i) => { if (at(l)) seen.add(i); });
        if (k > Math.max(0, ...boxes.map((b) => b.scrollHeight - b.clientHeight))) break; } } }
  const r = c.getBoundingClientRect();
  return { leaves: leaves.length, unseen: leaves.filter((_, i) => !seen.has(i)).map((l) => l.textContent.trim().slice(0, 30)),
    prcolHeight: Math.round(r.height), window: innerHeight, inner: boxes.map((b) => [b.className, b.clientHeight, b.scrollHeight]),
    scrollers: scrollers.map((e) => [e.className, e.scrollHeight - e.clientHeight]), low: m.hasAttribute('data-low') }; }"""

with sync_playwright() as pw:
    br = pw.chromium.launch()
    for size in ((1100, 390, True), (1100, 800, True)):
        for side in ("a", "o"):
            for tab in ("graph", "dag"):
                with page_of(br, size, side=side) as page:
                    open_tab(page, tab, side=side)
                    page.locator("#side-fold").click(); page.wait_for_timeout(900)
                    print(side, size[:2], tab, page.evaluate(SWEEP))
                    if side == "a" and tab == "dag":
                        page.evaluate("(() => { document.querySelector('.main').scrollTop = 120; })()")
                        page.wait_for_timeout(300)
                        page.screenshot(path=str(SHOTS / f"bpd-{size[0]}x{size[1]}.png"), animations="disabled", caret="hide")
    br.close()
