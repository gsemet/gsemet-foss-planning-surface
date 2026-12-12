# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""Phone 375x812 and French. `phone.py <head url> <base url> <evidence folder>`."""

import sys

sys.dont_write_bytecode = True
from pathlib import Path

import common as c
from playwright.sync_api import sync_playwright

URL, BASE, OUT = sys.argv[1], sys.argv[2], Path(sys.argv[3])
(OUT / "after").mkdir(parents=True, exist_ok=True)
(OUT / "before").mkdir(parents=True, exist_ok=True)
TIP = """() => { const t = document.querySelector('.gt-tip');
  if (t.hidden) return null;
  const r = t.getBoundingClientRect(), box = document.querySelector('[data-scroll="gantt"]').getBoundingClientRect();
  return { lines: [...t.children].map((e) => e.textContent),
    inWindow: r.left >= 0 && r.top >= 0 && r.right <= innerWidth && r.bottom <= innerHeight,
    inBox: r.left >= box.left - .5 && r.right <= box.right + .5 && r.top >= box.top - .5 && r.bottom <= box.bottom + .5,
    rect: [r.left, r.top, r.right, r.bottom].map(Math.round) }; }"""
# Scrolls the part right of the sticky labels, then a point where it is the topmost thing.
POINT = """(part) => { const el = document.querySelector(`[data-part="${part}"]`);
  const box = document.querySelector('[data-scroll="gantt"]');
  el.scrollIntoView({ block: 'center', inline: 'nearest' });
  const edge = document.querySelector('.gt-labels').getBoundingClientRect().right;
  let r = el.getBoundingClientRect();
  if (r.left < edge + 4) box.scrollLeft -= edge + 4 - r.left;
  else if (r.right > box.getBoundingClientRect().right) box.scrollLeft += r.right - box.getBoundingClientRect().right + 2;
  r = el.getBoundingClientRect();
  for (const fx of [.5, .75, .25, .9, .1]) for (const fy of [.5, .75, .25]) {
    const x = r.left + r.width * fx, y = r.top + r.height * fy;
    if (x < innerWidth && document.elementFromPoint(x, y)?.closest('[data-part]') === el) return { x, y };
  }
  return null; }"""
LAYOUT = """() => ({ pageOverflow: document.documentElement.scrollWidth - innerWidth,
  col: getComputedStyle(document.querySelector('.gt')).gridTemplateColumns.split(' ')[0],
  labels: Math.round(document.querySelector('.gt-labels').getBoundingClientRect().width),
  box: Math.round(document.querySelector('[data-scroll="gantt"]').clientWidth) })"""
ROWS = """els => els.map(r => { const h = r.querySelector('.gt-head'), chip = h.querySelector('.tag'),
    sb = h.querySelector('.sb'), w = h.querySelector('.sbw'), pr = h.querySelector('.gt-pr'), n = r.querySelector('.gt-name');
  const hr = h.getBoundingClientRect(), rr = r.getBoundingClientRect();
  return [r.dataset.id, Math.round(rr.height), w.textContent, getComputedStyle(w).display,
    'two=' + (n.getBoundingClientRect().top >= hr.bottom), 'chipCut=' + (chip.scrollWidth - chip.clientWidth),
    'headOver=' + (h.scrollWidth - h.clientWidth), 'sbH=' + Math.round(sb.getBoundingClientRect().height),
    pr ? 'prInside=' + (pr.getBoundingClientRect().right <= hr.right + .5) : '-'] })"""
# Each French state word in the first row that has a PR, with a four digit CR and PR.
STRESS = """(words) => { const r = [...document.querySelectorAll('.gt-row')].find((e) => e.querySelector('.gt-pr'));
  const h = r.querySelector('.gt-head'), chip = h.querySelector('.tag'), w = h.querySelector('.sbw'),
    sb = h.querySelector('.sb'), pr = h.querySelector('.gt-pr');
  const was = [chip.textContent, w.textContent, pr.textContent];
  chip.textContent = 'CR-1234'; pr.textContent = '#1234';
  const out = words.map((word) => { w.textContent = word;
    return [word, 'chipCut=' + (chip.scrollWidth - chip.clientWidth), 'headOver=' + (h.scrollWidth - h.clientWidth),
      'sbH=' + Math.round(sb.getBoundingClientRect().height), 'rowH=' + Math.round(r.getBoundingClientRect().height),
      'prInside=' + (pr.getBoundingClientRect().right <= h.getBoundingClientRect().right + .5)].join(' '); });
  [chip.textContent, w.textContent, pr.textContent] = was;
  return out; }"""
FRENCH = ["en cours", "en file", "bloqué", "prête à merger", "PR en draft", "prête localement", "mergé",
          "constats prêts", "terminé", "clos", "annulé", "attend", "abandonné"]


def shoot(page, path):
    page.screenshot(path=str(path), animations="disabled", caret="hide")
    print("   wrote", path.parent.name, path.name)


with sync_playwright() as pw:
    browser = pw.chromium.launch()
    for lang in ("en", "fr"):
        ctx, page = c.open_page(browser, URL, size=c.PHONE, lang=lang)
        print("== phone", lang)
        print("  layout", page.evaluate(LAYOUT))
        print("  hint", page.locator(".gt-frame .vhint").inner_text())
        for row in page.eval_on_selector_all(".gt-row", ROWS):
            print("  row", row)
        if lang == "en":
            shoot(page, OUT / "after" / "batch-gantt-phone.png")
        else:
            for line in page.evaluate(STRESS, FRENCH):
                print("  stress 220", line)
        for part in ("CR-142:0", "CR-142:1", "CR-141:end", "CR-147:cross", "CR-149:1"):
            pt = page.evaluate(POINT, part)
            if not pt:
                print("  ", part, "NO TOPMOST POINT")
                continue
            page.touchscreen.tap(pt["x"], pt["y"])
            page.wait_for_timeout(200)
            print("   tap", part, page.evaluate(TIP), "panel", page.locator('[data-key^="file-"]').count() > 0)
            if part == "CR-142:0":
                # a tap elsewhere: the hint line, then another part after it
                page.locator(".gt-frame .vline").tap()
                page.wait_for_timeout(200)
                print("   tap on the hint line:", page.evaluate(TIP))
                page.touchscreen.tap(pt["x"], pt["y"])
                page.touchscreen.tap(pt["x"], pt["y"] + 22)
                page.wait_for_timeout(200)
                print("   tap on the empty time area:", page.evaluate(TIP))
        if lang == "en":
            pt = page.evaluate(POINT, "CR-142:0")
            page.touchscreen.tap(pt["x"], pt["y"])
            page.wait_for_timeout(300)
            print("   shot tip", page.evaluate(TIP))
            shoot(page, OUT / "after" / "batch-gantt-phone-tooltip.png")
            before = page.evaluate(TIP)
            page.evaluate("document.querySelector('[data-scroll=gantt]').scrollLeft += 20")
            page.wait_for_timeout(300)
            print("   after a 20px box scroll: from", before["rect"], "to", page.evaluate(TIP))
            page.evaluate("document.querySelector('[data-scroll=gantt]').scrollLeft += 600")
            page.wait_for_timeout(300)
            print("   scrolled out of view:", page.evaluate(TIP))
        ctx.close()

    print("== French words, laptop 240px")
    ctx, page = c.open_page(browser, URL, lang="fr")
    print("  layout", page.evaluate(LAYOUT))
    print("  hint", page.locator(".gt-frame .vhint").inner_text())
    for line in page.evaluate(STRESS, FRENCH):
        print("  stress 240", line)
    for part in ("CR-142:1", "CR-141:end", "CR-147:cross"):
        r = page.locator(f'[data-part="{part}"]').bounding_box()
        page.mouse.move(r["x"] + r["width"] / 2, r["y"] + r["height"] / 2)
        print("   hover", part, page.evaluate(TIP))
    ctx.close()

    print("== laptop with the tooltip")
    ctx, page = c.open_page(browser, URL)
    r = page.locator('[data-part="CR-142:0"]').bounding_box()
    page.mouse.move(r["x"] + r["width"] / 2, r["y"] + r["height"] / 2)
    page.wait_for_timeout(300)
    print("  ", page.evaluate(TIP))
    shoot(page, OUT / "after" / "batch-gantt-pc-tooltip.png")
    page.locator(".gt-frame").screenshot(path=str(OUT / "after" / "batch-gantt-tooltip-frame.png"), animations="disabled")
    print("   wrote after batch-gantt-tooltip-frame.png", page.evaluate(TIP) is not None)
    ctx.close()

    print("== base (7fd0c72)" if BASE != "-" else "== base: not rerun")
    for size, name in ((c.PHONE, "phone"), (c.PC, "pc")) if BASE != "-" else ():
        ctx, page = c.open_page(browser, BASE, size=size)
        heights = page.eval_on_selector_all(".gt-labels [data-id]", "els => els.map(e => Math.round(e.getBoundingClientRect().height))")
        print(" ", name, "card heights", heights, "titles in svg", page.locator(".gt-svg title").count())
        print("  layout", page.evaluate(LAYOUT))
        if name == "phone":
            shoot(page, OUT / "before" / "batch-gantt-phone.png")
        ctx.close()
    print("errors", c.errors)
    browser.close()
