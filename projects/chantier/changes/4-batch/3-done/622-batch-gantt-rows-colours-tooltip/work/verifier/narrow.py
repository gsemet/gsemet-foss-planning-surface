# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""Row line 1 with long ids and every state word, EN and FR, 375x812 and 1400x860; then a real
render from an edited snapshot, and a tap/click on its row. `narrow.py <url> <evidence folder>`."""

import sys

sys.dont_write_bytecode = True
from pathlib import Path

import common as c
from playwright.sync_api import sync_playwright

URL, OUT = sys.argv[1], Path(sys.argv[2])
WORDS = {
    "en": ["working", "queued", "blocked", "ready to merge", "PR in draft", "ready locally", "merged",
           "findings ready", "done", "cancelled", "closed", "waits", "abandoned"],
    "fr": ["en cours", "en file", "bloqué", "prête à merger", "PR en draft", "prête localement", "mergé",
           "constats prêts", "terminé", "clos", "annulé", "attend", "abandonné"],
}
MEASURE = """([ids, words]) => {
  const out = [];
  for (const r of [...document.querySelectorAll('.gt-row')].filter((e) => e.querySelector('.gt-pr'))) {
    const h = r.querySelector('.gt-head'), chip = h.querySelector('.tag.cr'), sb = h.querySelector('.sb'),
      w = h.querySelector('.sbw'), pr = h.querySelector('.gt-pr'), icon = sb.querySelector('svg, .si, .ic');
    const was = [chip.textContent, w.textContent, pr.textContent];
    const icon0 = icon ? Math.round(icon.getBoundingClientRect().width * 10) / 10 : null;
    for (const [id, n] of ids) for (const word of words) {
      chip.textContent = id; pr.textContent = n; w.textContent = word;
      const box = (e) => e.getBoundingClientRect();
      const text = (e) => { const g = document.createRange(); g.selectNodeContents(e); return g.getBoundingClientRect(); };
      out.push({ row: r.dataset.id, id, word,
        chipCut: Math.round((Math.max(chip.scrollWidth - chip.clientWidth, text(chip).right - box(chip).right)) * 10) / 10,
        prCut: Math.round((Math.max(pr.scrollWidth - pr.clientWidth, text(pr).right - box(pr).right)) * 10) / 10,
        overlap: Math.round(Math.max(box(chip).right - box(sb).left, box(sb).right - box(pr).left, 0) * 10) / 10,
        wordOver: Math.round(Math.max(box(w).right - box(sb).right, 0) * 10) / 10,
        prPast: Math.round(Math.max(box(pr).right - box(h).right, 0) * 10) / 10,
        ell: w.scrollWidth - w.clientWidth, wordW: w.clientWidth, te: getComputedStyle(w).textOverflow,
        headH: Math.round(box(h).height), rowH: Math.round(box(r).height), headOver: h.scrollWidth - h.clientWidth,
        icon0, icon: icon ? Math.round(box(icon).width * 10) / 10 : null,
        page: document.documentElement.scrollWidth - innerWidth });
    }
    [chip.textContent, w.textContent, pr.textContent] = was;
  }
  return out; }"""
REAL = """els => els.map(r => { const h = r.querySelector('.gt-head'), chip = h.querySelector('.tag'), sb = h.querySelector('.sb'),
  w = h.querySelector('.sbw'), pr = h.querySelector('.gt-pr');
  return [r.dataset.id, 'chip=' + chip.textContent, 'chipCut=' + (chip.scrollWidth - chip.clientWidth), 'word=' + w.textContent,
    'title=' + sb.title, 'ellipsised=' + (w.scrollWidth - w.clientWidth), pr ? 'pr=' + pr.textContent + ' cut=' + (pr.scrollWidth - pr.clientWidth) : '-',
    'h=' + Math.round(r.getBoundingClientRect().height)] })"""


def long_ids(batch):
    for cr in batch["crs"]:
        if cr["cr"] == "CR-142":
            cr.update(cr="CR-1234", pr=cr["pr"].rsplit("/", 1)[0] + "/1234", state="ready", readiness="ready locally")
    for lane in batch["timeline"]["lanes"]:
        if lane["unit"] == "CR-142":
            lane["unit"] = "CR-1234"


with sync_playwright() as pw:
    browser = pw.chromium.launch()
    for size, name in ((c.PHONE, "375x812"), (c.PC, "1400x860")):
        for lang in ("en", "fr"):
            ctx, page = c.open_page(browser, URL, size=size, lang=lang)
            got = page.evaluate(MEASURE, [[["CR-622", "#648"], ["CR-1234", "#1234"]], WORDS[lang]])
            rows = {g["row"] for g in got}
            worst = lambda k: max(g[k] for g in got)
            print(f"== {name} {lang}: {len(got)} cases over {len(rows)} rows with a PR; col",
                  page.evaluate("getComputedStyle(document.querySelector('.gt')).gridTemplateColumns.split(' ')[0]"))
            print("  max chipCut", worst("chipCut"), "max prCut", worst("prCut"), "max overlap", worst("overlap"),
                  "max wordOver", worst("wordOver"), "max prPast", worst("prPast"), "max headOver", worst("headOver"),
                  "page overflow", worst("page"))
            print("  headH", sorted({g["headH"] for g in got}), "rowH", sorted({g["rowH"] for g in got}),
                  "text-overflow", sorted({g["te"] for g in got}), "icon width (before, after)",
                  sorted({(g["icon0"], g["icon"]) for g in got}, key=str))
            ell = [g for g in got if g["ell"] > 0]
            print("  ellipsised cases", len(ell), "max px", max((g["ell"] for g in ell), default=0),
                  "min word width left", min(g["wordW"] for g in got))
            for g in sorted(ell, key=lambda g: -g["ell"])[:3]:
                print("    e.g.", g["row"], g["id"], g["word"], "ell", g["ell"], "left", g["wordW"])
            ctx.close()

            ctx, page = c.open_page(browser, URL, size=size, lang=lang, edit=long_ids)
            for row in page.eval_on_selector_all(".gt-row", REAL):
                print("  real", row)
            if lang == "fr" and size == c.PHONE:
                page.screenshot(path=str(OUT / "after" / "batch-gantt-phone-long-id-fr.png"), animations="disabled")
            if lang == "en":
                ctx.close()
                continue
            ctx.close()

    # the real render takes a tap (phone) and a click (laptop): the row opens the folder, the PR does not
    for size, name in ((c.PHONE, "375x812"), (c.PC, "1400x860")):
        for target in (".gt-name", ".sbw", ".tag.cr", "a.gt-pr"):
            ctx, page = c.open_page(browser, URL, size=size)
            loc = page.locator('.gt-row[data-id="CR-142"] ' + target)
            loc.tap() if size == c.PHONE else loc.click()
            page.wait_for_timeout(1200)
            print(" ", name, "tap" if size == c.PHONE else "click", target,
                  "panel", page.locator('[data-key^="file-"]').count() > 0, "new tabs", len(ctx.pages) - 1)
            ctx.close()
    print("errors", c.errors)
    browser.close()
