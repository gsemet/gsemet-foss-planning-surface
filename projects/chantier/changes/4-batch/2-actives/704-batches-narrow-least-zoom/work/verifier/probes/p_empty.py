"""CR-704: which side columns are empty on opening, and would they be at the plain centred scroll."""

import json

J = r"""(at) => {
  const box = document.querySelector('.batches .gbox');
  const R = (e) => e.getBoundingClientRect();
  if (at !== null) box.scrollTop = at;
  const b = R(box), L = b.left + box.clientLeft, Rr = L + box.clientWidth;
  const head = box.querySelector('.bhd').offsetHeight;
  const top = b.top + box.clientTop + head, bottom = b.top + box.clientTop + box.clientHeight;
  const p = R(box.querySelector('.band[data-band="progress"]'));
  const cols = [...box.querySelectorAll('.bcol')].filter((c) => R(c).left < Rr - 2 && R(c).right > L + 2);
  return { scroll: Math.round(box.scrollTop), centred: Math.round(box.scrollTop + (p.top + p.bottom) / 2 - (top + bottom) / 2),
    seen: cols.map((c) => c.dataset.col.slice(0, 9) + ':' + [...c.querySelectorAll('.node')].filter((x) => R(x).bottom > top + 4 && R(x).top < bottom - 4).map((x) => x.dataset.id.slice(3)).join(',')) };
}"""


def probe(r):
    ctx = r.context(375, 812)
    page = ctx.new_page()
    r.open(page)
    ctx.close()
    for w, h in ((320, 640), (344, 740), (360, 640), (360, 740), (360, 800), (375, 667), (375, 812), (390, 844), (412, 915), (430, 932)):
        ctx = r.context(w, h)
        page = ctx.new_page()
        r.open(page)
        opened = page.evaluate(J, None)
        centred = page.evaluate(J, opened["centred"])
        print(json.dumps({f"{w}x{h}": {"rest": opened["scroll"], "opened": opened["seen"], "centred": centred["scroll"], "at_centred": centred["seen"]}}), flush=True)
        ctx.close()
