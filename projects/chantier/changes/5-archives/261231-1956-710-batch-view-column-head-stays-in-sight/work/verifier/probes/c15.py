# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""C15: by real input to the end, the legend and the PR column under the drawing, last line whole."""
import sys
from playwright.sync_api import sync_playwright
sys.path.insert(0, __file__.rsplit("\\", 1)[0])
from lib import *  # noqa

END = """() => {
  const nav = document.querySelector('.bnav').getBoundingClientRect();
  const floor = nav.height ? nav.top : innerHeight;
  const g = document.querySelector('.gbox').getBoundingClientRect();
  const l = document.querySelector('.batch .glegend').getBoundingClientRect();
  const col = document.querySelector('.batch .prcol'); const p = document.querySelector('.batch .prs').getBoundingClientRect();
  const texts = (root) => { const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT); let low = null;
    for (let n = w.nextNode(); n; n = w.nextNode()) { if (!n.textContent.trim()) continue; const r = document.createRange(); r.selectNodeContents(n);
      for (const q of r.getClientRects()) if (q.height && (!low || q.bottom > low.b)) low = { b: q.bottom, t: q.top, x: q.left + 2, text: n.textContent.trim().slice(-40), el: n.parentElement }; }
    const at = document.elementFromPoint(low.x, (low.t + low.b) / 2);
    return { text: low.text, top: Math.round(low.t), bottom: Math.round(low.b), shown: low.el === at || low.el.contains(at) }; };
  return { floor, drawingEnd: Math.round(g.bottom), legend: [Math.round(l.top), Math.round(l.bottom)], prs: [Math.round(p.left), Math.round(p.top), Math.round(p.bottom)],
    legendLast: texts(document.querySelector('.batch .glegend')), prsLast: texts(document.querySelector('.batch .prs')),
    prcol: col && [col.clientHeight, col.scrollHeight, col.scrollTop] };
}"""

with sync_playwright() as pw:
    b = pw.chromium.launch()
    for size in sys.argv[1:]:
        for tab in ("graph", "dag"):
            with page_of(b, size) as page:
                open_tab(page, tab)
                y = int(page.evaluate("(() => { const n = document.querySelector('.bnav').getBoundingClientRect(); return (n.height ? n.top : innerHeight) - 40; })()"))
                for _ in range(5):
                    read_on(page, 3000, y)
                at = vs(page, "[Math.round(e.scrollTop), e.scrollHeight - e.clientHeight, e.className]")
                col = page.evaluate("(() => { const c = document.querySelector('.batch .prcol').getBoundingClientRect(); return [c.left + 40, c.top + 60]; })()")
                if page._touch:
                    for _ in range(12):
                        swipe(page, int(col[0]), int(col[1]) + 80, 90)
                else:
                    for _ in range(3):
                        gesture(page, 900, x=int(col[0]), y=int(col[1]))
                page.screenshot(path=str(SHOTS / f"end-{tab}-{size}.png"), animations="disabled", caret="hide")
                print(size, tab, "scroller", at, page.evaluate(END))
    b.close()
