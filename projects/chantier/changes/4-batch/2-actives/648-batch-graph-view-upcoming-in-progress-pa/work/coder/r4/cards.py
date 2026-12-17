# /// script
# dependencies = ["playwright>=1.49"]
# ///
# The Batches page's cards at each column width: any part of a card past its edge, the top row's
# lines, the title's lines; the arrows' class and dash. Usage: uv run --script cards.py [shot]
import sys
from vlib import *

CARDS = """
() => {
  const out = {cut: [], tops: {}, titles: {}, n: 0, widths: []};
  for (const col of document.querySelectorAll('.gbox .bcol')) {
    out.widths.push(Math.round(col.getBoundingClientRect().width));
    for (const n of col.querySelectorAll('.node')) {
      out.n++;
      const r = n.getBoundingClientRect();
      for (const el of n.querySelectorAll('.card-top > *')) {
        const er = el.getBoundingClientRect();
        if (!er.width || !er.height) continue;
        if (er.right > r.right - 1 || er.left < r.left + 1) out.cut.push([n.dataset.id, el.className, Math.round(er.right - r.right)]);
      }
      const kids = [...n.querySelectorAll('.card-top > *')].filter((e) => e.getBoundingClientRect().width && e.getBoundingClientRect().height);
      const lb = n.querySelector('.lbl'); if (lb) { const q = lb.getBoundingClientRect(); out.lbl = out.lbl || new Set(); out.lbl.add(`${Math.round(q.width)}x${Math.round(q.height)}`); }
      const lines = new Set(kids.map((e) => Math.round(e.getBoundingClientRect().top))).size;
      out.tops[lines] = (out.tops[lines] || 0) + 1;
      const t = n.querySelector('.card-title');
      if (t) { const lh = parseFloat(getComputedStyle(t).lineHeight); const k = Math.round(t.getBoundingClientRect().height / lh); out.titles[k] = (out.titles[k] || 0) + 1; }
    }
  }
  if (out.lbl) out.lbl = [...out.lbl];
  return out;
}
"""
ARROWS = "[...document.querySelectorAll('svg.edges:not(.top) path[data-from]')].map(a=>[a.dataset.from+'>'+a.dataset.to,a.getAttribute('class'),getComputedStyle(a).strokeDasharray])"

with sync_playwright() as pw:
    b = pw.chromium.launch()
    for w in (540, 400, 260, 180, 124):
        c = ctx(b, 1400, 860)
        c.add_init_script(f"localStorage.setItem('chantier.batchGraphWidthMany', '{w}')")
        p = c.new_page()
        goto(p, "batches", "*"); p.wait_for_selector(".gbox .node", timeout=20000); p.wait_for_timeout(2500)
        print(w, p.evaluate(CARDS))
        if len(sys.argv) > 1 and sys.argv[1] == "shot":
            p.screenshot(path=f"shot-{w}.png")
        c.close()
    c = ctx(b, 1400, 860); p = c.new_page()
    for proj, v in (("*", "batches")):
        goto(p, v, proj); p.wait_for_selector("svg.edges path[data-from]", state="attached", timeout=20000); p.wait_for_timeout(1500)
        print(proj, v, p.evaluate(ARROWS))
    b.close()
