# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49", "pillow"]
# ///
"""C4: the first copy of a page, short or long, on head and base, at phone size and scale 3.
Usage: probe_c4b.py <head checkout> <base checkout> <scratch folder>"""

import sys
from pathlib import Path

HEAD, BASE, SCRATCH = (Path(a).resolve() for a in sys.argv[1:4])
here = Path(__file__).resolve().parent
src = (here / "probe.py").read_text(encoding="utf-8").replace("\nmain()\n", "\n")
sys.argv = ["probe.py", str(HEAD), str(BASE), str(SCRATCH), str(here / "evidence"), "none"]
exec(compile(src, "probe.py", "exec"))

from PIL import Image, ImageChops

WHERE = """() => { const t = document.querySelector('.ticket').getBoundingClientRect();
  const scrolls = [...document.querySelectorAll('*')].filter(e => e.scrollTop || e.scrollLeft)
    .map(e => `${e.tagName}.${e.className}:${e.scrollTop}`);
  return {x: t.x, y: t.y, w: t.width, h: t.height, scrollY, scrolls}; }"""


def diff(a, b):
    x, y = Image.open(a).convert("RGB"), Image.open(b).convert("RGB")
    if x.size != y.size:
        return f"size {x.size} {y.size}"
    d = ImageChops.difference(x, y)
    return f"bbox {d.getbbox()} max {max(c[1] for c in d.getextrema())}"


hw, bw = SCRATCH / "v", SCRATCH / "w"
hp = bp = None
try:
    hp, hurl = board(HEAD, hw)
    bp, burl = board(BASE, bw)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for size, width, height, dpr, phone in (("phone", 375, 812, 1, True), ("dpr3", 1100, 800, 3, False)):
            for side, url, work, version in (("head", hurl, hw, "short"), ("head", hurl, hw, "long"), ("base", burl, bw, None)):
                ctx = context(browser, work, width, height, dpr, phone)
                page = open_page(ctx, url, "mobile-app")
                html0 = page.inner_html(".ticket")

                def snap(name):
                    page.mouse.move(1, 1)
                    page.evaluate("document.activeElement?.blur()")
                    page.wait_for_timeout(400)
                    where = page.evaluate(WHERE)
                    page.locator(".ticket").screenshot(path=str(SCRATCH / name), animations="disabled", caret="hide")
                    return SCRATCH / name, where

                (c, wc) = snap(f"{size}-{side}-{version}-before.png")
                copy(page, version)
                (d, wd) = snap(f"{size}-{side}-{version}-after.png")
                print(size, side, "first copy", version or "long (base has no menu)", "|", diff(c, d), "| html same", page.inner_html(".ticket") == html0)
                print("   before", wc)
                print("   after ", wd)
                ctx.close()
        browser.close()
finally:
    for proc in (hp, bp):
        if proc is not None:
            ds.stop(proc)
            print("board stopped, pid", proc.pid, "exit", proc.poll())
    for w in (hw, bw):
        remove(w)
        print("removed", w.name, not w.exists())
