# /// script
# dependencies = ["playwright>=1.49"]
# ///
from vlib import *
import json
E = HERE / "evidence" / "after"
ARR = """[...document.querySelectorAll('svg.edges:not(.top) path[data-from]')].map(a=>[a.dataset.from+'>'+a.dataset.to,a.getAttribute('class'),a.classList.contains('met'),getComputedStyle(a).strokeDasharray])"""
# closed batch: record a dependency in the throwaway surface copy
f = SURFACE / "projects" / "mobile-app" / "changes" / "5-archives" / "batches" / "batch-01.json"
r = json.loads(f.read_text(encoding="utf-8"))
for c in r["crs"]:
    if c["cr"] == "CR-32": c["after"] = ["CR-31"]
f.write_text(json.dumps(r, indent=2) + "\n", encoding="utf-8")
with sync_playwright() as pw:
    b = pw.chromium.launch()
    c = ctx(b, 1400, 860, clock=True); p = c.new_page()
    goto(p, "batches", "*"); p.wait_for_timeout(5000)
    print("batches page arrows", p.evaluate(ARR))
    goto(p, "batch&t=graph", "shop-api"); p.wait_for_timeout(4000)
    print("live graph arrows", p.evaluate(ARR))
    goto(p, "batch&b=batch-01&t=graph", "mobile-app"); p.wait_for_timeout(4000)
    print("closed arrows", p.evaluate(ARR))
    p.screenshot(path=str(E / "r4-batch-closed-dashed.png"))
    # narrow columns
    CHK = """() => [...document.querySelectorAll('.gbox .node')].map(n => { const r = n.getBoundingClientRect(); const g=n.closest('.graph').getBoundingClientRect(); const f = s => { const e = n.querySelector(s); if (!e) return 'absent'; const q = e.getBoundingClientRect(); if (!q.width) return 'zero'; return (q.left >= r.left-1 && q.right <= r.right+1 && q.right <= g.right+1) ? 'in' : 'CUT(' + Math.round(q.right - r.right) + ')'; };
      const t=n.querySelector('.card-title'); const lh=parseFloat(getComputedStyle(t).lineHeight);
      return {id:n.dataset.id, chip: !!n.querySelector('.card-drop'), cr:f('.tag.cr'), sb:f('.sb'), chipin:f('.card-drop'), title:f('.card-title'), lines:Math.round(t.getBoundingClientRect().height/lh), sw:n.scrollWidth-n.clientWidth, broke: t.scrollWidth>t.clientWidth+1}}) """
    def summarize(tag):
        rows = p.evaluate(CHK)
        bad = [x for x in rows if any(str(x[k]).startswith(("CUT","zero","absent")) for k in ("cr","sb","chipin" if x["chip"] else "cr","title")) or x["sw"]>1 or x["broke"]]
        print(tag, "cols", p.evaluate("[...document.querySelectorAll('.bcol')].map(c=>c.offsetWidth)"), "cards", len(rows), "with chip", sum(x["chip"] for x in rows), "bad", len(bad), bad[:3], "maxlines", max(x["lines"] for x in rows))
    goto(p, "batches", "*"); p.wait_for_timeout(5000)
    p.click('[data-zoom=out]'); p.wait_for_timeout(500)
    for w in (260, 180, 124):
        summarize(f"batches {w}")
        p.screenshot(path=str(E / f"r4-batches-{w}.png"))
        if w != 124: p.click('[data-zoom=out]'); p.wait_for_timeout(500)
    # mid-word breaks at 180: any word wider than its title box?
    for proj, view in (("shop-api","batch&t=graph"),):
        goto(p, view, proj); p.wait_for_timeout(4000)
        p.evaluate("localStorage.clear()")
        for i in range(6):
            p.click('[data-zoom=out]') if p.is_enabled('[data-zoom=out]') else None
            p.wait_for_timeout(400)
            print("one-project width", p.evaluate("document.querySelector('.bcol').offsetWidth"))
            summarize("one-project")
    p.screenshot(path=str(E / "r4-batch-graph-narrowest.png"))
    b.close()
