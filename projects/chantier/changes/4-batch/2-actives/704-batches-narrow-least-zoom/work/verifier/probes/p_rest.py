"""Where the page rests on opening, several loads in a row, before and after a screenshot, and later."""

import json

JS = r"""() => {
  const box = document.querySelector('.batches .gbox');
  const R = (e) => e.getBoundingClientRect();
  const headBottom = Math.max(...[...box.querySelectorAll('.bhd')].map((h) => R(h).bottom));
  const bottom = R(box).bottom;
  const left = R(box).left, right = R(box).right;
  const p = R(box.querySelector('.band[data-band="progress"]'));
  const cols = [...box.querySelectorAll('.bcol')].filter((c) => R(c).left < right - 2 && R(c).right > left + 2);
  return { scrollTop: Math.round(box.scrollTop), head: Math.round(headBottom), bottom: Math.round(bottom),
    progress: [Math.round(p.top), Math.round(p.bottom)],
    seen: cols.map((c) => c.dataset.col.slice(0, 8) + ':' + [...c.querySelectorAll('.node')]
      .filter((x) => R(x).bottom > headBottom + 1 && R(x).top < bottom - 1).map((x) => x.dataset.id.replace('CR-', '')).join(',')),
    under: [...box.querySelectorAll('.node')].filter((x) => R(x).top < headBottom - 0.5 && R(x).bottom > headBottom + 0.5).map((x) => x.dataset.id) };
}"""


def probe(r):
    for w, h in ((375, 812), (360, 800), (500, 800), (700, 900)):
        for i in range(4):
            ctx = r.context(w, h)
            page = ctx.new_page()
            r.open(page)
            first = page.evaluate(JS)
            page.screenshot(path=str(r.out / f"rest-{w}-{i}.png"), animations="disabled", caret="hide")
            after = page.evaluate(JS)
            page.wait_for_timeout(2500)
            later = page.evaluate(JS)
            print(json.dumps({"w": w, "load": i, "first": first}))
            if after != first:
                print(json.dumps({"w": w, "load": i, "after_screenshot": after}))
            if later != after:
                print(json.dumps({"w": w, "load": i, "later": later}))
            ctx.close()
