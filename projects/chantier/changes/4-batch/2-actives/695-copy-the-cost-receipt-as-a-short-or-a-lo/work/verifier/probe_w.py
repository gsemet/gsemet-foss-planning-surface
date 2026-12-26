# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49", "pillow"]
# ///
"""The narrow cases where the menu reaches the window's edge: capture them and measure.
Usage: probe_w.py <head checkout> <scratch folder>"""

import sys
from pathlib import Path

HEAD, SCRATCH = (Path(a).resolve() for a in sys.argv[1:3])
here = Path(__file__).resolve().parent
src = (here / "probe.py").read_text(encoding="utf-8").replace("\nmain()\n", "\n")
sys.argv = ["probe.py", str(HEAD), str(HEAD), str(SCRATCH), str(here / "evidence"), "none"]
exec(compile(src, "probe.py", "exec"))

MEASURE = """() => { const m = document.querySelector('.copy-menu').getBoundingClientRect();
  const v = document.querySelector('#view').getBoundingClientRect();
  const wide = [...document.querySelectorAll('.app, .main, #view, .costs')].map(e =>
    `${e.id || e.className}:${e.scrollWidth}/${e.clientWidth}`);
  return {menu: [m.left, m.right], view: [v.left, v.right], win: innerWidth, doc: document.documentElement.scrollWidth, wide}; }"""

work = SCRATCH / "v"
proc, url = board(HEAD, work)
try:
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for lang, width in (("en", 320), ("en", 360), ("fr", 375)):
            ctx = context(browser, work, width, 700, phone=True, lang=lang)
            page = open_page(ctx, url, "mobile-app", lang)
            page.locator(".age").evaluate("e => e.scrollIntoView({block: 'center'})")
            before = page.evaluate("[...document.querySelectorAll('.app, .main, #view, .costs')].map(e => e.scrollWidth)")
            page.click(BTN)
            page.wait_for_timeout(300)
            g = page.evaluate(MEASURE)
            after = page.evaluate("[...document.querySelectorAll('.app, .main, #view, .costs')].map(e => e.scrollWidth)")
            ok = g["menu"][0] >= 0 and g["menu"][1] <= g["win"] + 0.5 and g["doc"] <= g["win"] and before == after
            check("C5-width", f"{lang} mobile-app {width}: menu within the window, nothing scrolls sideways", ok, f"{g} scrollWidth before {before}")
            check("privacy", f"{lang} {width}", not private(page))
            page.screenshot(path=str(here / "evidence" / f"menu-edge-{lang}-{width}.png"), animations="disabled")
            ctx.close()
        browser.close()
finally:
    ds.stop(proc)
    print("board stopped, pid", proc.pid, "exit", proc.poll())
    remove(work)
    print("removed", not work.exists())
