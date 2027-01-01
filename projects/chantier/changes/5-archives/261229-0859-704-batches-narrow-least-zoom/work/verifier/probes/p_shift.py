"""CR-704: how far the opening rest is from the plain centred one, and what a screen shows (head and base)."""

import json

J = r"""() => {
  const box = document.querySelector('.batches .gbox');
  const R = (e) => e.getBoundingClientRect();
  const b = R(box), L = b.left + box.clientLeft, Rr = L + box.clientWidth;
  const head = box.querySelector('.bhd').offsetHeight;
  const top = b.top + box.clientTop + head, bottom = b.top + box.clientTop + box.clientHeight;
  const p = R(box.querySelector('.band[data-band="progress"]'));
  const at = (y) => Math.round(y - top + box.scrollTop);
  const cols = [...box.querySelectorAll('.bcol')].filter((c) => R(c).left < Rr - 2 && R(c).right > L + 2);
  const centred = Math.round(box.scrollTop + (p.top + p.bottom) / 2 - (top + bottom) / 2);
  return { rest: Math.round(box.scrollTop), centred, view: Math.round(bottom - top), progressBand: [at(p.top), at(p.bottom)],
    seen: cols.map((c) => c.dataset.col.slice(0, 9) + ':' + [...c.querySelectorAll('.node')].filter((x) => R(x).bottom > top + 4 && R(x).top < bottom - 4).map((x) => x.dataset.id.slice(3)).join(',')) };
}"""


def probe(r):
    ctx = r.context(375, 812)
    page = ctx.new_page()
    r.open(page)
    ctx.close()
    for w, h in ((375, 812), (320, 568), (700, 900)):
        ctx = r.context(w, h)
        page = ctx.new_page()
        r.open(page)
        if r.out.name == "base":
            page.evaluate("() => localStorage.setItem('chantier.batchGraphWidthMany', '124')")
            r.open(page)
        print(json.dumps({f"{w}x{h}": page.evaluate(J)}), flush=True)
        page.screenshot(path=str(r.out / f"open-{w}.png"), animations="disabled", caret="hide")
        ctx.close()
