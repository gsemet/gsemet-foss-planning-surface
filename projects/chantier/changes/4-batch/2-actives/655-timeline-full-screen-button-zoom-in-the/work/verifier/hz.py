# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
import json, sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).parent))
from vlib import serve, ctx
Q = """() => { const lab = document.querySelector('.gt-labels').getBoundingClientRect(); const box = document.querySelector('[data-scroll=gantt]').getBoundingClientRect();
 return {sl: Math.round(document.querySelector('[data-scroll=gantt]').scrollLeft), labRight: Math.round(lab.right), boxRight: Math.round(box.right),
  pills: [...document.querySelectorAll('.gt-pill')].filter(p => !p.hidden).map(p => { const r = p.getBoundingClientRect(); return p.dataset.from + '>' + p.dataset.to + ' L' + Math.round(r.left) + ' R' + Math.round(r.right); }),
  hidden: [...document.querySelectorAll('.gt-pill')].filter(p => p.hidden).map(p => p.dataset.from + '>' + p.dataset.to),
  arrowsX: [...document.querySelectorAll('svg.gt-svg path[data-from]')].map(p => p.dataset.from+'>'+p.dataset.to+' x='+Math.round(p.getBoundingClientRect().left))}; }"""
def scenario(ds, b, url):
    c = ctx(ds, b, 1400, 860, clock=False); page = c.new_page()
    ds.goto(page, url, "batch&t=gantt&z=4", "shop-api"); ds.settle(page); page.wait_for_timeout(500)
    for sl in (0, 150, 300, 500, 1000, 1400):
        page.evaluate("(s) => document.querySelector('[data-scroll=gantt]').scrollLeft = s", sl); page.wait_for_timeout(350)
        d = page.evaluate(Q); print(sl, json.dumps(d))
    c.close()
serve(sys.argv[1], scenario)
