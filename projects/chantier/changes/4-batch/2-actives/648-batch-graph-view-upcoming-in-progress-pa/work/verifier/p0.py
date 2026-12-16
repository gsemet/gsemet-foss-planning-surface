# /// script
# dependencies = ["playwright>=1.49"]
# ///
from vlib import *
with sync_playwright() as pw:
    b = pw.chromium.launch()
    c = ctx(b); p = c.new_page()
    goto(p, "batches", "*")
    for i in range(6):
        print(i, p.evaluate("[...document.querySelectorAll('.bcol')].map(c=>c.dataset.col+':'+c.querySelectorAll('.card').length+':'+(c.querySelector('.band[data-band=progress]')?.innerText||'').slice(0,60).replace(/\\n/g,'|')).join(' ; ')"))
        p.wait_for_timeout(1500)
    p.screenshot(path=str(HERE/"p0.png"))
    b.close()
