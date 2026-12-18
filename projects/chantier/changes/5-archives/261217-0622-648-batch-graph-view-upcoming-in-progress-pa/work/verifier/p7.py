# /// script
# dependencies = ["playwright>=1.49"]
# ///
from vlib import *
JS = """() => [...document.querySelectorAll('.gbox .node')].map(n => { const r = n.getBoundingClientRect(); const f = s => { const e = n.querySelector(s); if (!e) return 'absent'; const q = e.getBoundingClientRect(); if (!q.width) return 'zero'; return (q.left >= r.left-1 && q.right <= r.right+1) ? 'in' : 'CUT(' + Math.round(q.right - r.right) + ')'; };
  const top = [...n.querySelectorAll('.card-top > *, .card-head > *')]; return n.dataset.id + ' ' + [ 'tag.cr', '.sb', '.lbl', '.card-title'].map(s => s + '=' + f(s.replace('tag.cr','.tag.cr'))).join(' ') + ' title-lines=' + Math.round(n.querySelector('.card-title').getBoundingClientRect().height / parseFloat(getComputedStyle(n.querySelector('.card-title')).lineHeight)) + ' tooltip=' + (n.title||n.querySelector('.card-title')?.title||'').slice(0,40) }) """
with sync_playwright() as pw:
    b = pw.chromium.launch()
    c = ctx(b, 1400, 860); p = c.new_page()
    goto(p, "batches", "*"); p.wait_for_timeout(3000)
    print(p.evaluate("document.querySelector('.gbox .node').outerHTML")[:1500])
    for step in (260, 240, 180, 124):
        # set width via pref+reload is heavy; use buttons
        pass
    p.click('[data-zoom=out]'); p.wait_for_timeout(500)
    for w in (260, 180, 124):
        print("== width", w, p.evaluate("[...document.querySelectorAll('.bcol')].map(c=>c.offsetWidth)"))
        for line in p.evaluate(JS)[:12]: print(line)
        if w != 124:
            p.click('[data-zoom=out]'); p.wait_for_timeout(500)
    b.close()
