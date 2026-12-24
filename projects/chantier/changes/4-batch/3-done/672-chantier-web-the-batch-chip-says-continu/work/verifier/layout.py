# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""Verifier layout probe: the shipped index.html and CSS, the title row's slot filled by the shipped
`batch-head.js`, in Chromium. No board, no planning folder, no server: requests are answered from the
web folder. It measures only and takes no picture. Usage: layout.py <label> <web folder>."""

import json
import mimetypes
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

label, web = sys.argv[1], Path(sys.argv[2]).resolve()
ORIGIN = "http://probe.invalid/"


def serve(route):
    path = route.request.url[len(ORIGIN):].split("?")[0] or "index.html"
    file = web / path
    if path == "js/main.js":
        return route.fulfill(status=200, content_type="text/javascript", body="")
    if not file.is_file():
        return route.fulfill(status=404, body="")
    kind = "text/javascript" if file.suffix == ".js" else mimetypes.guess_type(file.name)[0]
    return route.fulfill(status=200, content_type=kind or "application/octet-stream",
                         body=file.read_bytes())


DRAW = """async ([lang, batch, record, limit]) => {
  const { textOf } = await import('/js/core/dom.js');
  const { update } = await import('/js/core/store.js');
  const { setLanguage } = await import('/js/model/words.js');
  const { batchMode } = await import('/js/views/batch-head.js');
  setLanguage(lang);
  const live = { id: 'batch-3', state: 'running', steering: 'foreman', crs_total: 1, crs: [],
                 mode: 'stack', ...batch };
  if (limit) live.surface = limit;
  const data = { batch: live, history: record ? [record] : [] };
  update({ data });
  const slot = document.querySelector('#batch-mode');
  slot.innerHTML = textOf(batchMode({ project: 'p', view: 'batch', data,
                                      batchId: record ? record.batch : null }));
  slot.hidden = false;
  document.querySelector('#title').textContent = 'batch-3';
  await document.fonts.ready;
  const box = (e) => { const r = e.getBoundingClientRect();
    return [Math.round(r.left), Math.round(r.top), Math.round(r.right), Math.round(r.bottom)]; };
  const own = (e) => [...e.childNodes].filter((n) => !(n.classList && n.classList.contains('tip')))
    .map((n) => n.textContent).join('').trim();
  const items = [...slot.querySelectorAll('.mpill, .lgpill, .lghint, .ms')]
    .filter((e) => e.getBoundingClientRect().width > 0)
    .map((e) => ({ cls: e.className.split(' ')[0], text: own(e).slice(0, 40), box: box(e) }));
  const overlap = [];
  items.forEach((a, i) => items.slice(i + 1).forEach((c) => {
    if (a.box[0] < c.box[2] && c.box[0] < a.box[2] && a.box[1] < c.box[3] && c.box[1] < a.box[3])
      overlap.push(a.cls + '/' + c.cls);
  }));
  const pill = slot.querySelector('.mpill');
  pill.focus();
  const tip = slot.querySelector('#mtip');
  const tipBox = box(tip);
  return { chip: own(pill), tip: tip.textContent, tipBox,
    tipInside: tipBox[0] >= 0 && tipBox[2] <= innerWidth,
    switch: [...(slot.querySelector('.ms')?.children ?? [])].map((c) => c.childNodes[0].textContent),
    items, overlap,
    outside: items.filter((i) => i.box[0] < 0 || i.box[2] > innerWidth).map((i) => i.cls),
    innerWidth, scrollWidth: document.documentElement.scrollWidth };
}"""

CASES = [
    ("continuous", {"delivery": "continuous-stack"}, None),
    ("final", {"delivery": "final"}, None),
    ("no-delivery", {"delivery": None}, None),
    ("series+final", {"mode": "series", "delivery": "final"}, None),
    ("parallel+continuous", {"mode": "parallel", "delivery": "continuous-stack"}, None),
    ("direct+final", {"steering": "direct", "delivery": "final"}, None),
    ("closed", {"delivery": "final"},
     {"batch": "batch-1", "state": "closed", "mode": "stack", "steering": "foreman", "crs": []}),
]

with sync_playwright() as pw:
    browser = pw.chromium.launch()
    for width, height in ((1400, 860), (375, 812), (320, 700)):
        ctx = browser.new_context(viewport={"width": width, "height": height},
                                  is_mobile=width < 760, has_touch=width < 760)
        page = ctx.new_page()
        page.route(ORIGIN + "**", serve)
        page.goto(ORIGIN + "index.html")
        for lang in ("en", "fr"):
            for name, batch, record in CASES:
                got = page.evaluate(DRAW, [lang, batch, record, None])
                print(json.dumps({"side": label, "w": width, "lang": lang, "case": name, **got},
                                 ensure_ascii=False))
        ctx.close()
    browser.close()
