# /// script
# dependencies = ["playwright>=1.49"]
# ///
from vlib import *
import sys
cfg = {"phone375": dict(w=375, h=812, touch=True), "desk900": dict(w=900, h=800, touch=False), "desk1100": dict(w=1100, h=800, touch=False), "desk1200": dict(w=1200, h=800, touch=False)}
INFO = """() => { const q = s => document.querySelector(s); const r = e => e ? e.getBoundingClientRect() : null;
  const box = q('.gbox'), view = q('.gview'), batch = q('.batch');
  const prs = q('.prs, .prcol, .bprs, [data-key=prs]') ; const prsEl = [...document.querySelectorAll('.batch *')].find(e => /prs?(block|col|list|panel)?$/i.test(e.className && e.className.toString().split(' ').find(c=>/^prs|^prblock|^prcol/.test(c))||''));
  return { fill: batch.classList.contains('fill'), classes: batch.className, vframe: !!q('.vframe'), thin: !!q('.vthin, .vbar-thin, [data-leave]'), snap: getComputedStyle(document.scrollingElement).scrollSnapType + '/' + getComputedStyle(box).scrollSnapType,
   boxH: Math.round(box.getBoundingClientRect().height), contentH: box.scrollHeight, paged: view.classList.contains('paged'), viewH: Math.round(r(view).height), winH: innerHeight,
   scrollY: Math.round(document.scrollingElement.scrollTop), maxY: document.scrollingElement.scrollHeight - innerHeight, prtoggle: !!q('.prtoggle'), docX: document.documentElement.scrollWidth - document.documentElement.clientWidth,
   boxTop: Math.round(r(box).top), headBottom: Math.round(r(q('.main > .head')).bottom), hasShadeShown: q('.gframe').dataset.shade }; }"""
PRS = """() => { const el = [...document.querySelectorAll('.batch [data-key]')].map(e=>e.dataset.key).filter(k=>/pr/i.test(k)); const g = document.querySelector('.gview').getBoundingClientRect(); const p = document.querySelector('.prsblock, .prblock, .prs'); return {keys: el.slice(0,8), graphBottom: Math.round(g.bottom + scrollY), prTop: p ? Math.round(p.getBoundingClientRect().top + scrollY) : null, prClass: p && p.className}; }"""
with sync_playwright() as pw:
    b = pw.chromium.launch()
    for name in (sys.argv[2:] or cfg):
        k = cfg[name]
        c = ctx(b, k["w"], k["h"], touch=k["touch"]); p = c.new_page()
        goto(p, "batch&t=graph", "shop-api"); p.wait_for_timeout(2500)
        info = p.evaluate(INFO); print("==", name, json.dumps(info)); print("  ", p.evaluate(PRS))
        me = m(p); print("   centre delta", round(me["delta"], 1), "region", me["region"], "scrollY", me["scrollTop"], "/", me["max"])
        p.screenshot(path=str(HERE / f"p10-{name}.png"))
        c.close()
    b.close()
