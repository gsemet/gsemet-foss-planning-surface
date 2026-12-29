"""CR-704: what the card's top row holds and shows at 761 to 800px and wider (the priority chip)."""

import json

J = r"""() => {
  const R = (e) => e.getBoundingClientRect();
  const node = [...document.querySelectorAll('.batches .node')].find((n) => n.dataset.id === 'CR-314') ;
  const row = node.querySelector('.card-top');
  const r = R(row);
  return { box: document.querySelector('.batches .gbox').clientWidth, card: Math.round(R(node).width), row: [Math.round(r.width), Math.round(r.height), getComputedStyle(row).overflow],
    kids: [...row.children].map((e) => { const k = R(e), s = getComputedStyle(e); return `${e.className} x=${Math.round(k.left - r.left)} y=${Math.round(k.top - r.top)} w=${Math.round(k.width)} h=${Math.round(k.height)} ${s.display} vis=${s.visibility} '${e.textContent.trim().slice(0, 12)}'`; }) };
}"""


def probe(r):
    for w in (761, 780, 800, 801, 900, 1001, 1024, 1040):
        ctx = r.context(w, 800)
        page = ctx.new_page()
        r.open(page)
        for step in ("124", "180", "260", "400"):
            page.evaluate("v => localStorage.setItem('chantier.batchGraphWidthMany', v)", step)
            r.open(page)
            print(json.dumps({f"{w} step {step}": page.evaluate(J)}), flush=True)
        ctx.close()
