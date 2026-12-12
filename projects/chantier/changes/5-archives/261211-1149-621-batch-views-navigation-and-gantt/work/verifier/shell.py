# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""Second pass. The shell is shared by every page: head against base at several sizes. For each page:
what scrolls, whether the end of the page and the end of the sidebar can be reached by real wheel
turns, whether the shell gained a sideways scroll."""

import json
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
from board import BASE, WT, board, context, ds  # noqa: E402

PAGES = [
    ("home", "*"), ("home", "shop-api"), ("inbox", "shop-api"), ("triage", "shop-api"),
    ("batch&t=graph", "shop-api"), ("batch&t=cards", "shop-api"), ("batch&t=timeline", "shop-api"),
    ("batch&t=gantt", "shop-api"), ("batch&t=kanban", "shop-api"), ("prs", "shop-api"),
    ("history", "shop-api"), ("costs", "mobile-app"), ("dashboard", "shop-api"),
    ("config", "shop-api"), ("help", "shop-api"),
]
SIZES = [(1400, 860), (1400, 500), (1000, 400), (812, 375), (667, 375), (375, 812), (761, 600)]

GEO = """() => {
  const q = (s) => document.querySelector(s), app = q('.app'), main = q('.main'), side = q('.side'), view = q('.view');
  const h = (e) => e ? [e.clientHeight, e.scrollHeight] : null;
  const r = view.getBoundingClientRect(), tri = q('.tri');
  return { app: h(app), appX: app.scrollWidth - app.clientWidth, mainBox: [Math.round(main.getBoundingClientRect().top), Math.round(main.getBoundingClientRect().height)],
    main: h(main), mainX: main.scrollWidth - main.clientWidth, view: [Math.round(r.left), Math.round(r.top), Math.round(r.width), Math.round(r.height)],
    side: side && Math.round(side.getBoundingClientRect().height), tri: tri && Math.round(tri.getBoundingClientRect().height) };
}"""

# the lowest drawn element of the main area and of the sidebar, and where it is now
ENDS = """() => {
  const low = (root) => { if (!root || !root.offsetHeight) return null; let best = null;
    for (const e of root.querySelectorAll('*')) { if (e.children.length || !e.getClientRects().length) continue;
      const b = e.getBoundingClientRect(); if (b.height === 0 || b.width === 0) continue;
      let inScroller = false;
      for (let p = e.parentElement; p && p !== root; p = p.parentElement) {
        const o = getComputedStyle(p).overflowY; if ((o === 'auto' || o === 'scroll' || o === 'hidden') && p.scrollHeight > p.clientHeight + 1) { inScroller = true; break; } }
      if (!inScroller && (!best || b.bottom > best.b)) best = { b: b.bottom, e: e.tagName + '.' + (e.getAttribute('class') || '') }; }
    return best && { bottom: Math.round(best.b), e: best.e }; };
  const bar = document.querySelector('.bnav');
  const floor = bar && bar.offsetHeight ? bar.getBoundingClientRect().top : innerHeight;
  const m = document.querySelector('.main'), a = document.querySelector('.app');
  return { floor: Math.round(floor), main: low(m), side: low(document.querySelector('.side')),
    mainTop: Math.round(m.getBoundingClientRect().top), appTop: a.scrollTop, mainScroll: Math.round(m.scrollTop) };
}"""


def turns(page, x, y, n=14):
    page.mouse.move(x, y)
    for _ in range(n):
        page.mouse.wheel(0, 400)
        page.wait_for_timeout(40)
    page.wait_for_timeout(500)


def run():
    out = {}
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        for name, checkout in (("base", BASE), ("head", WT)):
            with board(checkout) as (url, _):
                root = url.split("#", 1)[0]
                sep = "&" if "?" in root else "?"
                for size in SIZES:
                    ctx = context(browser, size)
                    page = ctx.new_page()
                    errors = []
                    page.on("pageerror", lambda e: errors.append(str(e)))
                    page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
                    for view, project in PAGES:
                        page.goto(f"{root}{sep}p={project}&v={view}&lang=en")
                        page.wait_for_selector(".view > *", state="attached")
                        ds.settle(page)
                        page.wait_for_timeout(250)
                        page.evaluate("for (const s of ['.app', '.main']) document.querySelector(s).scrollTop = 0")
                        geo = page.evaluate(GEO)
                        # the sidebar's end by wheel over the sidebar
                        side_end = None
                        if size[0] > 760:
                            turns(page, 100, size[1] - 40, 6)
                            e = page.evaluate(ENDS)
                            side_end = [e["side"]["bottom"] if e["side"] else None, e["floor"], e["mainTop"], e["appTop"], e["mainScroll"]]
                        page.evaluate("for (const s of ['.app', '.main']) document.querySelector(s).scrollTop = 0")
                        # the page's end by wheel over the main area (its left margin)
                        left = 244 if size[0] > 760 else 4
                        turns(page, left, size[1] // 2 if size[0] > 760 else size[1] - 90)
                        e = page.evaluate(ENDS)
                        main_end = [e["main"]["bottom"], e["floor"], e["main"]["e"], e["appTop"], e["mainScroll"]]
                        out[(name, size, view, project)] = {"geo": geo, "sideEnd": side_end, "mainEnd": main_end}
                    if errors:
                        print("errors", name, size, errors[:3])
                    ctx.close()
        browser.close()
    return out


if __name__ == "__main__":
    out = run()
    for size in SIZES:
        print(f"== {size[0]}x{size[1]}")
        for view, project in PAGES:
            b, h = out[("base", size, view, project)], out[("head", size, view, project)]
            same = b["geo"] == h["geo"]
            flags = []
            if h["geo"]["appX"] > 0:
                flags.append(f"shell sideways {h['geo']['appX']}")
            if h["mainEnd"][0] > h["mainEnd"][1] + 1:
                flags.append(f"page end below floor {h['mainEnd']}")
            if h["sideEnd"] and h["sideEnd"][0] and h["sideEnd"][0] > h["sideEnd"][1] + 1:
                flags.append(f"sidebar end below floor {h['sideEnd']}")
            if h["sideEnd"] and h["sideEnd"][2] != 0:
                flags.append(f"main area moved from the top {h['sideEnd']}")
            print(f"{view:18} {project:9} {'same' if same else 'DIFF'} head={json.dumps(h['geo'])}"
                  + ("" if same else f"\n{'':28}base={json.dumps(b['geo'])}")
                  + f"\n{'':28}mainEnd head={h['mainEnd']} base={b['mainEnd']}\n{'':28}sideEnd head={h['sideEnd']} base={b['sideEnd']}"
                  + ("\n" + " " * 28 + "FLAG " + "; ".join(flags) if flags else ""))
