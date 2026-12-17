# /// script
# dependencies = ["playwright>=1.49"]
# ///
from vlib import *
import json
E = HERE / "evidence" / "after"
f = SURFACE / "projects" / "docs-portal" / "changes" / "4-batch" / "batch.json"
orig = f.read_text(encoding="utf-8")
BANDS = "[...document.querySelectorAll('.bcol')].map(c=>c.dataset.col+': '+[...c.querySelectorAll('.band')].map(b=>b.dataset.band+'['+(b.querySelector('.bandh,.bhead,h3,h4')||b).innerText.replace(/\\n/g,' ').slice(0,60)+']').join(' | '))"
with sync_playwright() as pw:
    b = pw.chromium.launch()
    c = ctx(b, 1400, 860, clock=True); p = c.new_page()
    try:
        r = json.loads(orig); r["crs"] = []; r["status"] = "paused"; f.write_text(json.dumps(r, indent=2) + "\n", encoding="utf-8")
        goto(p, "batches", "*"); p.wait_for_timeout(5000)
        print("EMPTY batches page:", p.evaluate(BANDS)); print("spread", tops(m(p)))
        p.screenshot(path=str(E / "r4-batches-empty-column.png"))
        goto(p, "batch&t=graph", "docs-portal"); p.wait_for_timeout(4000)
        print("EMPTY batch page:", p.inner_text("main")[:400].replace("\n"," | "), "bands:", p.evaluate("document.querySelectorAll('.band').length")); p.screenshot(path=str(E / "r4-batch-empty.png"))
        f.unlink()
        goto(p, "batches", "*"); p.wait_for_timeout(5000)
        print("BROKEN batches page:", p.evaluate(BANDS)); print(p.inner_text(".gbox")[:600].replace("\n"," | "))
        p.screenshot(path=str(E / "r4-batches-broken-column.png"))
    finally:
        f.write_text(orig, encoding="utf-8")
    b.close()
