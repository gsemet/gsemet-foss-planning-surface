# /// script
# dependencies = ["playwright>=1.49"]
# ///
from vlib import *
STATE = """() => { const o = {}; for (const col of document.querySelectorAll('.bcol')) { const id = col.dataset.col;
  o[id] = { nodes: [...col.querySelectorAll('.node')].map(n => n.dataset.id + ':' + ([...n.classList].filter(c=>/dim|high|lit|hover|focus/.test(c)).join('+')||'-')).join(' '),
   arrows: [...col.querySelectorAll('svg.edges:not(.top) path[data-from]')].map(e => e.dataset.from + '>' + e.dataset.to + ':' + (e.classList.contains('hl') ? 'HL' : e.classList.contains('dim') ? 'dim' : '-')).join(' '),
   top: col.querySelectorAll('svg.edges.top > *').length }; }
  o.text = /before|after|avant|apr/i.test(document.querySelector('.gview').innerText); o.words = (document.querySelector('.gview').innerText.match(/\\b(before|after)\\b/gi)||[]); return o; }"""
with sync_playwright() as pw:
    b = pw.chromium.launch()
    c = ctx(b, 1400, 860); p = c.new_page()
    goto(p, "batches", "*"); p.wait_for_timeout(3000)
    # hover shop-api CR-143 (waits for CR-142, CR-145 waits for 143, CR-148 waits for many)
    n = p.locator('.bcol[data-col=shop-api] .node[data-id="CR-143"]')
    n.scroll_into_view_if_needed(); n.hover(); p.wait_for_timeout(300)
    for k, v_ in p.evaluate(STATE).items(): print(k, v_)
    p.screenshot(path=str(HERE / "p8-hover.png"))
    p.mouse.move(1250, 300); p.wait_for_timeout(300)
    print("after leave:", {k: v_ for k, v_ in p.evaluate(STATE).items() if k in ("shop-api",)}["shop-api"]["arrows"][:80])
    # focus
    n.focus(); p.wait_for_timeout(300)
    s = p.evaluate(STATE); print("focus shop-api nodes:", s["shop-api"]["nodes"], "| docs-portal:", s["docs-portal"]["nodes"])
    # same CR number in the other column: docs-portal has CR-142 too; hovering shop-api's does not light it
    print(p.evaluate("(()=>{const t=document.querySelector('.gview').innerText; const i=t.search(/after/i); return t.slice(Math.max(0,i-60), i+40)})()"))
    b.close()
