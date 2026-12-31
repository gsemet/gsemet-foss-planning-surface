# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49", "pillow"]
# ///
"""C1, C2, C5 (through), C14, C15, C16. argv: cases of the form size:tab[:closed]"""
import io
import sys

from PIL import Image, ImageChops
from playwright.sync_api import sync_playwright

sys.path.insert(0, __file__.rsplit("\\", 1)[0])
from lib import *  # noqa: E402,F403

PARTS = [".main > .head", ".titlerow", ".batch > .bhead", ".pbanner", ".batch .note",
         ".batch .tabs", ".batch .vbar", ".batch .bhd"]
HIT = """(s) => { const e = document.querySelector(s); if (!e) return 'absent';
  const r = e.getBoundingClientRect(); const at = document.elementFromPoint(r.left + r.width/2, r.top + r.height/2);
  return e === at || e.contains(at) ? 'ok' : 'hit ' + (at && (at.tagName + '.' + at.className)); }"""
# grid over the block, pointer events forced on: anything of the drawing, legend or PR column there?
GRID = """() => {
  const st = new CSSStyleSheet(); st.replaceSync('.gunder, .gunder * { pointer-events: auto !important }');
  document.adoptedStyleSheets = [...document.adoptedStyleSheets, st];
  const bar = document.querySelector('.main > .head').getBoundingClientRect();
  const main = document.querySelector('.main').getBoundingClientRect();
  const end = document.querySelector('.batch .bhd').getBoundingClientRect().bottom;
  const under = document.querySelector('.gunder'); let bad = 0, n = 0; const what = new Set();
  for (let y = Math.max(bar.bottom, main.top) + 1; y < end - 0.5; y += 2)
    for (let x = main.left + 3; x < main.right - 14; x += 5) {
      const at = document.elementFromPoint(x, y); n++;
      if (at && under.contains(at)) { bad++; what.add(at.tagName + '.' + (at.getAttribute('class') || '')); }
    }
  document.adoptedStyleSheets = document.adoptedStyleSheets.filter((x) => x !== st); return [bad, n, [...what].slice(0, 4)];
}"""
LAST = """() => {
  const nav = document.querySelector('.bnav').getBoundingClientRect();
  const floor = nav.height ? nav.top : innerHeight;
  const one = (s) => { const els = [...document.querySelectorAll(s)].filter((e) => e.getClientRects().length);
    if (!els.length) return null; const e = els[els.length - 1]; const r = e.getBoundingClientRect();
    const at = document.elementFromPoint(r.left + Math.min(r.width/2, 40), r.bottom - 2);
    return { top: Math.round(r.top), bottom: Math.round(r.bottom), above: Math.round(floor - r.bottom),
             seen: e.contains(at), text: e.innerText.trim().replace(/\\s+/g, ' ').slice(-50) }; };
  const g = document.querySelector('.gbox').getBoundingClientRect();
  const l = document.querySelector('.batch .glegend')?.getBoundingClientRect();
  const p = document.querySelector('.batch .prs')?.getBoundingClientRect();
  return { gboxBottom: Math.round(g.bottom), legendTop: l && Math.round(l.top), prsTop: p && Math.round(p.top),
    legendLast: one('.batch .glegend > *'), prsLast: one('.batch .prs li, .batch .prs a, .batch .prs .prrow'),
    prs: one('.batch .prs'), drawing: one('.gbox') };
}"""


def shot_region(page, box):
    img = Image.open(io.BytesIO(page.screenshot(animations="disabled", caret="hide"))).convert("RGB")
    return img, img.crop(box)


def case(browser, size, tab, kind, side="a"):
    name = f"{tab}-{size}" + (f"-{kind}" if kind else "")
    kw = {"project": "mobile-app", "batch": "batch-01"} if kind == "closed" else {}
    with page_of(browser, size, side) as page:
        open_tab(page, tab, side, **kw)
        set_scroll(page, 0)
        low = page.evaluate("document.querySelector('.main').hasAttribute('data-low')")
        H = page.viewport_size["height"]
        head = rects(page, [".batch .bhd", ".bnav", ".main > .head"])
        hb = head[".batch .bhd"][1] + head[".batch .bhd"][3]
        floor = head[".bnav"][1] if head[".bnav"] else H
        print(f"== {name}: data-low={low} head bottom={hb} bottom bar top={floor} visible under head={floor - hb}")
        print("  scrollers", page.evaluate(SCROLLERS))
        parts = [s for s in PARTS if page.evaluate(RECT, [s])[0]]
        kept = [s for s in parts if not low or s in (".main > .head", ".batch .vbar", ".batch .bhd")]
        seen, hits, grids, imgs = [], [], [], []
        gy = int((hb + floor) / 2) if floor - hb > 60 else int(floor - 30)
        # top, middle, end; the middle and the end by real gestures
        span = vs(page, "e.scrollHeight - e.clientHeight")
        for i, pos in enumerate(("top", "middle", "end")):
            if pos == "middle":
                read_on(page, span / 2, gy)
            if pos == "end":
                for _ in range(4):
                    read_on(page, span, gy)
            page.wait_for_timeout(300)
            at = vs(page, "[Math.round(e.scrollTop), Math.round(e.scrollHeight - e.clientHeight), e.className]")
            r = rects(page, kept)
            seen.append(r)
            targets = [s for s in (".titlerow h1", ".batch > .bhead > *", ".batch .bhd") if not low or "bhd" in s]
            hits.append([(s, page.evaluate(HIT, s)) for s in targets if page.evaluate("s => !!document.querySelector(s)", s)])
            grids.append(page.evaluate(GRID))
            img = Image.open(io.BytesIO(page.screenshot(animations="disabled", caret="hide"))).convert("RGB")
            img.save(SHOTS / f"{side}-{name}-{pos}.png")
            at.append(page.evaluate("document.querySelector('.gbox').matches('.x') || getComputedStyle(document.querySelector('.batch .bhd')).backgroundColor"))
            imgs.append(img)
            print(f"  {pos}: scroll {at}")
        moved = {s: [p[s] for p in seen] for s in kept
                 if any(p[s] is None or any(abs(a - b) > 1 for a, b in zip(p[s], seen[0][s])) for p in seen)}
        print("  kept:", [s for s in kept])
        print("  places:", seen[0])
        print("  moved:", moved or "none")
        print("  hits:", hits)
        print("  grid [drawing points, points, what]:", grids)
        # pixels of the block, the line of buttons left out (its follow button changes state)
        bar_b = head[".main > .head"][1] + head[".main > .head"][3]
        vbar = seen[0].get(".batch .vbar")
        diffs = []
        for img in imgs[1:]:
            d = ImageChops.difference(imgs[0], img).crop((0, int(bar_b) if not low else 0, img.width - 16, int(hb)))
            if low:
                d = ImageChops.difference(imgs[1], img).crop((0, 0, img.width - 16, int(hb)))
            if vbar:
                off = 0 if low else int(bar_b)
                top = int(vbar[1] if not low else rects(page, [".batch .vbar"])[".batch .vbar"][1]) - off
                d.paste((0, 0, 0), (0, max(top - 2, 0), d.width, max(top + int(vbar[3]) + 2, 0)))
            diffs.append((d.getbbox(), max(hi for _, hi in d.convert('RGB').getextrema())) if d.getbbox() else None)
        print("  block pixel diff bbox vs", "middle" if low else "top", ":", diffs)
        print("  end:", page.evaluate(LAST))


with sync_playwright() as pw:
    browser = pw.chromium.launch()
    for spec in sys.argv[1:]:
        size, tab, *kind = spec.split(":")
        case(browser, size, tab, kind[0] if kind else None)
    browser.close()
