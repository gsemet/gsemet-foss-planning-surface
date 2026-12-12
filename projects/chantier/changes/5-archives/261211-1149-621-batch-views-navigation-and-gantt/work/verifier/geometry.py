# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""Box ends, page scroll, nothing under the box, the line above, the PR panel; and the Graph and
time cards tabs at head against the base."""

import json
from pathlib import Path

from playwright.sync_api import sync_playwright

import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from board import BASE, MID, PC, PHONE, SEL, WT, board, context, open_tab  # noqa: E402

GEO = """(sel) => {
  const q = (s) => document.querySelector(s);
  const r = (e) => { if (!e) return null; const b = e.getBoundingClientRect();
    return [Math.round(b.left), Math.round(b.top), Math.round(b.right), Math.round(b.bottom)]; };
  const box = q(sel), main = q('.main'), nav = q('.bnav');
  const navShown = nav && getComputedStyle(nav).display !== 'none' && nav.offsetHeight > 0;
  main.scrollTop = 5000; const mainTop = main.scrollTop;
  window.scrollTo(0, 5000); const winY = window.scrollY;
  const bb = box.getBoundingClientRect().bottom;
  const under = [...q('.view').querySelectorAll('*')].filter((e) => {
    const b = e.getBoundingClientRect();
    return b.height > 0 && b.width > 0 && !box.contains(e) && getComputedStyle(e).visibility !== 'hidden' && b.top >= bb - 1; })
    .map((e) => e.tagName + '.' + e.getAttribute('class')).slice(0, 5);
  const frame = box.closest('.vframe'), bar = frame && frame.querySelector('.vbar'),
    line = frame && frame.querySelector('.vline'), ro = frame && frame.querySelector('.readout'),
    hint = frame && frame.querySelector('.vhint'), tab = q('[role="tabpanel"]'), pp = q('.prpanel'),
    prs = q('.prs');
  return {
    window: [innerWidth, innerHeight], barTop: navShown ? r(nav)[1] : null,
    box: r(box), frame: r(frame), tabpanel: r(tab), tabs: r(q('.batch .tabs')),
    main: { scrollTopAfterPush: mainTop, client: main.clientHeight, scroll: main.scrollHeight },
    winScrollY: winY, doc: document.documentElement.scrollHeight,
    under, vbar: bar && getComputedStyle(bar).display !== 'none' ? r(bar) : 'none',
    vline: r(line), readoutInFrame: !!ro && frame.contains(ro), readoutLive: ro && ro.getAttribute('aria-live'),
    hint: hint && hint.textContent.slice(0, 40), oldNotes: tab.querySelectorAll('p.note').length,
    prpanel: r(pp), expanded: pp && q('.prtoggle').getAttribute('aria-expanded'),
    prbodyHidden: pp && q('.prbody').hidden, prcount: pp && q('.prtoggle .c').textContent,
    prs: r(prs), prsInPanel: !!(prs && pp && pp.contains(prs)),
    columns: [...document.querySelectorAll('.bkanban .column')].length,
    colOverflow: getComputedStyle(box).overflowX + '/' + getComputedStyle(box).overflowY,
    buttons: [...document.querySelectorAll('.vctl button')].map((b) => (b.dataset.pan || 'z' + b.dataset.zoom) + ':' + (b.hidden ? 'hidden' : b.disabled ? 'disabled' : 'on')).join(' '),
    size: [box.clientWidth, box.scrollWidth, box.clientHeight, box.scrollHeight, Math.round(box.scrollLeft)],
  };
}"""

OTHER = """() => {
  const q = (s) => document.querySelector(s);
  const r = (e) => { if (!e) return null; const b = e.getBoundingClientRect();
    return [Math.round(b.left), Math.round(b.top), Math.round(b.right), Math.round(b.bottom)]; };
  const main = q('.main');
  const note = q('[role="tabpanel"] p.note');
  return { batchClass: q('.batch').className, main: [main.clientHeight, main.scrollHeight], panel: r(q('[role="tabpanel"]')),
    prs: r(q('.prs')), prpanel: !!q('.prpanel'), note: note && note.textContent };
}"""

with sync_playwright() as pw:
    browser = pw.chromium.launch()
    other = {}
    for checkout, name in ((WT, "head"), (BASE, "base")):
        with board(checkout) as (url, _):
            for size in (PC, MID, PHONE):
                ctx = context(browser, size)
                page = ctx.new_page()
                errors = []
                page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
                page.on("pageerror", lambda e: errors.append(str(e)))
                for tab in ("graph", "cards"):
                    open_tab(page, url, tab)
                    other[(name, size, tab)] = page.evaluate(OTHER)
                if name == "head":
                    for tab in ("timeline", "gantt", "kanban"):
                        open_tab(page, url, tab)
                        geo = page.evaluate(GEO, SEL[tab])
                        print(f"== head {size[0]}x{size[1]} {tab}\n{json.dumps(geo)}")
                        if geo["prpanel"]:
                            page.click(".prtoggle")
                            page.wait_for_timeout(200)
                            print(f"-- panel open: {json.dumps(page.evaluate(GEO, SEL[tab]))}")
                            other_tab = "gantt" if tab != "gantt" else "kanban"
                            page.click(f'[data-key$="{other_tab}"][role="tab"]')
                            page.wait_for_timeout(600)
                            print("-- kept open on tab", other_tab, page.evaluate("document.querySelector('.prtoggle').getAttribute('aria-expanded')"))
                            page.click(".prtoggle")
                            page.wait_for_timeout(200)
                            print("-- closed again", page.evaluate("[document.querySelector('.prtoggle').getAttribute('aria-expanded'), document.querySelector('.prbody').hidden]"))
                print(f"console errors {name} {size[0]}:", errors)
                ctx.close()
    print("== graph and cards, head vs base")
    for (name, size, tab), value in other.items():
        if name == "head":
            base = other[("base", size, tab)]
            print(size[0], tab, "SAME" if value == base else "DIFF", json.dumps(value), "" if value == base else "base=" + json.dumps(base))
    browser.close()
