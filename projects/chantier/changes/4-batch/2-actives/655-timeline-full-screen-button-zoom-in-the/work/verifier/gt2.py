# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
import json, sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).parent))
from vlib import serve, ctx
INFO = """() => {
 const box = document.querySelector('[data-scroll=gantt]'); const bb = box.getBoundingClientRect();
 const lab = document.querySelector('.gt-labels'); const lr = lab ? lab.getBoundingClientRect() : null;
 const R = e => { const r = e.getBoundingClientRect(); return {l:r.left,r:r.right,t:r.top,b:r.bottom}; };
 const ov = (a,b) => a.l < b.r && b.l < a.r && a.t < b.b && b.t < a.b;
 const pills = [...document.querySelectorAll('.gt-pill')].filter(p => !p.hidden).map(p => ({text:p.textContent.trim(), to:p.dataset.to, r:R(p)}));
 const labels = [...document.querySelectorAll('.gt-t, .gt-now-t')].map(e => ({text:e.textContent.trim(), r:R(e)})).filter(l => l.r.r > bb.left && l.r.l < bb.right && l.r.b > bb.top && l.r.t < bb.bottom);
 const pp = []; for (let i=0;i<pills.length;i++) for (let j=i+1;j<pills.length;j++) if (ov(pills[i].r,pills[j].r)) pp.push(pills[i].text+'>'+pills[i].to+' x '+pills[j].text+'>'+pills[j].to);
 const pl = []; for (const p of pills) for (const l of labels) if (ov(p.r,l.r)) pl.push(p.text+'>'+p.to+' on '+l.text);
 const out = pills.filter(p => p.r.t < bb.top-1 || p.r.b > bb.bottom+1 || p.r.r > bb.right+1).map(p=>p.text+'>'+p.to);
 const under = lr ? pills.filter(p => p.r.l < lr.right-0.5).map(p=>p.text+'>'+p.to) : [];
 return {st: box.scrollTop, shown: pills.length, total: document.querySelectorAll('.gt-pill').length, pillPill: pp, pillLabel: pl, outsideBox: out, underColumn: under, pos: pills.map(p=>`${p.text}>${p.to}@${Math.round(p.r.l)},${Math.round(p.r.t)}`)};
}"""
def scenario(ds, b, url):
    for (w,h) in ((1400,600),(1400,860)):
        c = ctx(ds, b, w, h); page = c.new_page()
        ds.goto(page, url, "batch&t=gantt", "shop-api"); ds.settle(page)
        for st in (0, 120, 200, "bottom"):
            page.evaluate("(st) => { const b = document.querySelector('[data-scroll=gantt]'); b.scrollTop = st === 'bottom' ? b.scrollHeight : st; }", st)
            page.wait_for_timeout(500)
            print(w, h, st, json.dumps(page.evaluate(INFO)))
        c.close()
serve(sys.argv[1], scenario)
