# /// script
# dependencies = ["playwright>=1.49"]
# ///
from vlib import *
with sync_playwright() as pw:
    b = pw.chromium.launch()
    c = ctx(b, 1400, 860); p = c.new_page()
    goto(p, "batch&b=batch-01&t=graph", "mobile-app"); p.wait_for_timeout(5000)
    print(p.url[-80:]); print(p.inner_text("main")[:600])
    print(p.evaluate("""(()=>{const bx=document.querySelector('.gbox');
     return {gview:[...document.querySelectorAll('.gview')].map(g=>g.className),
     cards:[...document.querySelectorAll('.card')].map(c=>c.innerText.split('\\n')[0]),
     arrows:[...document.querySelectorAll('svg.edges path[data-from]')].map(a=>[a.dataset.from,a.dataset.to,a.classList.contains('met'), getComputedStyle(a).strokeDasharray, a.getAttribute('class')]),
     scrollTop:(bx||{}).scrollTop}})()"""))
    u=p.url; card=p.query_selector('.card')
    if card: card.click(); p.wait_for_timeout(800)
    print("url same after card click:", p.url==u, "overlay:", p.query_selector('dialog[open],.drawer,.modal') is not None)
    c.close()
