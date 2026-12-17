# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
import json, sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).parent))
from vlib import serve, ctx
OUT = sys.argv[2]
INFO = """() => {
 const area = document.querySelector('.gt-area'); const ar = area.getBoundingClientRect();
 const box = document.querySelector('[data-scroll=gantt]'); const bb = box.getBoundingClientRect();
 const rows = [...document.querySelectorAll('.gt-labels > *')].filter(e => e.dataset.key && /gantt/.test(e.dataset.key)).map(e => ({k: e.dataset.key, mid: Math.round(e.getBoundingClientRect().top + e.getBoundingClientRect().height/2 - ar.top)}));
 const paths = [...document.querySelectorAll('svg.gt-svg path[data-from]')].map(p => p.dataset.from + '>' + p.dataset.to + ' ' + p.getAttribute('d'));
 const dots = [...document.querySelectorAll('svg.gt-svg circle.ring')].map(c => `${c.dataset.from}>${c.dataset.to} cx=${c.getAttribute('cx')} cy=${c.getAttribute('cy')}`);
 const pills = [...document.querySelectorAll('.gt-pill')].map(p => { const r = p.getBoundingClientRect(); return {text: p.textContent.trim(), from: p.dataset.from, to: p.dataset.to, hidden: p.hidden, title: p.title, y: Math.round(r.top + r.height/2 - ar.top), x: Math.round(r.left - ar.left), inBox: !p.hidden && r.top >= bb.top - 1 && r.bottom <= bb.bottom + 1 && r.left >= bb.left - 1 && r.right <= bb.right + 1, styleAttr: p.getAttribute('style')}; });
 return {rowsN: rows.length, rows: rows.slice(0, 40), paths, dots, pills, box: {st: box.scrollTop, sl: box.scrollLeft, ch: box.clientHeight, sh: box.scrollHeight, top: Math.round(bb.top - ar.top), cw: box.clientWidth}, areaTop: Math.round(ar.top)};
}"""
def scenario(ds, b, url):
    c = ctx(ds, b, 1400, 420); page = c.new_page()
    ds.goto(page, url, "batch&t=gantt", "shop-api"); ds.settle(page)
    d = page.evaluate(INFO)
    print("AT TOP", json.dumps(d, indent=0))
    # scroll to the bottom, then mid
    for st in (None, 200):
        page.evaluate("(st) => { const b = document.querySelector('[data-scroll=gantt]'); b.scrollTop = st === null ? b.scrollHeight : st; }", st)
        page.wait_for_timeout(400)
        d = page.evaluate(INFO)
        print("SCROLLED", st, json.dumps({"box": d["box"], "pills": d["pills"]}))
    c.close()
serve(sys.argv[1], scenario)
