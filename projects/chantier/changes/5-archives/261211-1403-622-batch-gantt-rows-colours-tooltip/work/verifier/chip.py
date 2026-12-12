# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""The CR chip in a ready row, and a part scrolled out of view. `chip.py <url> <png folder>`."""

import sys

sys.dont_write_bytecode = True
from pathlib import Path

import common as c
from playwright.sync_api import sync_playwright

URL, OUT = sys.argv[1], Path(sys.argv[2])
# One row given an id, a state word and a PR number; the chip's cut and the row's picture.
SET = """([id, word, n]) => { const r = document.querySelector('.gt-row[data-id="CR-142"]');
  const chip = r.querySelector('.tag.cr'), w = r.querySelector('.sbw'), pr = r.querySelector('.gt-pr');
  chip.textContent = id; w.textContent = word; pr.textContent = n;
  return { chip: Math.round(chip.getBoundingClientRect().width), needs: chip.scrollWidth, cut: chip.scrollWidth - chip.clientWidth }; }"""

with sync_playwright() as pw:
    browser = pw.chromium.launch()
    # the cut cases, as pictures, with the chip's padding and the text's own width
    for lang, word, name in (("en", "ready to merge", "chip-en-ready"), ("fr", "prête localement", "chip-fr-local")):
        ctx, page = c.open_page(browser, URL, size=c.PHONE, lang=lang)
        print(word, page.evaluate(SET, ["CR-622", word, "#648"]), page.evaluate(
            """() => { const chip = document.querySelector('.gt-row[data-id="CR-142"] .tag.cr'); const r = document.createRange();
            r.selectNodeContents(chip); const t = r.getBoundingClientRect(), b = chip.getBoundingClientRect(), s = getComputedStyle(chip);
            return { textPastBox: Math.round((t.right - b.right) * 10) / 10, padding: s.paddingLeft + ' ' + s.paddingRight, overflow: s.overflow, textOverflow: s.textOverflow }; }"""))
        page.locator('.gt-row[data-id="CR-142"]').screenshot(path=str(OUT / (name + ".png")))
        ctx.close()

    ctx, page = c.open_page(browser, URL, size=c.PHONE)
    box = "document.querySelector('[data-scroll=gantt]')"
    part = page.locator('[data-part="CR-141:0"]').bounding_box()
    page.touchscreen.tap(part["x"] + 8, part["y"] + part["height"] / 2)
    page.wait_for_timeout(200)
    shown = lambda: page.evaluate("document.querySelector('.gt-tip').hidden ? null : document.querySelector('.gt-tip').textContent")
    print("tap CR-141:0 ->", shown())
    page.evaluate(f"{box}.scrollLeft = {box}.scrollWidth")
    page.wait_for_timeout(300)
    right = page.locator('[data-part="CR-141:0"]').bounding_box()
    edge = page.locator(".gt-labels").bounding_box()
    print("scrolled to the end: part right", round(right["x"] + right["width"]), "labels right", round(edge["x"] + edge["width"]), "tooltip", shown())
    page.evaluate(f"{box}.scrollLeft = 0")
    page.wait_for_timeout(300)
    print("scrolled back (closed stays closed):", shown())
    ctx.close()
    print("errors", c.errors)
    browser.close()
