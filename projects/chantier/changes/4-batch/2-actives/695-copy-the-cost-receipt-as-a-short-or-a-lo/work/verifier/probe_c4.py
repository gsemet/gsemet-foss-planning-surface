# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49", "pillow"]
# ///
"""C4: which pixels of the on-page ticket differ around a short copy, with controls.
Usage: probe_c4.py <head checkout> <scratch folder>"""

import sys
from pathlib import Path

HEAD, SCRATCH = (Path(a).resolve() for a in sys.argv[1:3])
here = Path(__file__).resolve().parent
src = (here / "probe.py").read_text(encoding="utf-8").replace("\nmain()\n", "\n")
sys.argv = ["probe.py", str(HEAD), str(HEAD), str(SCRATCH), str(here / "evidence"), "none"]
exec(compile(src, "probe.py", "exec"))

from PIL import Image, ImageChops

REDRAW = """async () => { const s = await import(new URL('js/core/store.js', document.baseURI));
  s.update({copying: true}); await new Promise(r => setTimeout(r, 200)); s.update({copying: false}); }"""


def diff(page, a, b):
    x, y = Image.open(a).convert("RGB"), Image.open(b).convert("RGB")
    if x.size != y.size:
        return f"size {x.size} {y.size}"
    d = ImageChops.difference(x, y)
    return f"bbox {d.getbbox()} max {max(c[1] for c in d.getextrema())} of {x.size}"


work = SCRATCH / "v"
proc, url = board(HEAD, work)
try:
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for size, width, height, dpr, phone in (("pc", 1400, 4000, 1, False), ("phone", 375, 5000, 1, True), ("dpr3", 1100, 4000, 3, False)):
            for project in ("mobile-app", "shop-api"):
                ctx = context(browser, work, width, height, dpr, phone)
                page = open_page(ctx, url, project)

                def snap(name):
                    page.mouse.move(1, 1)
                    page.evaluate("document.activeElement?.blur()")
                    page.wait_for_timeout(400)
                    box = page.locator(".ticket").bounding_box()
                    page.screenshot(path=str(SCRATCH / name), clip=box, animations="disabled", caret="hide")
                    return SCRATCH / name

                a, b = snap("a.png"), snap("b.png")
                print(size, project, "no action at all:      ", diff(page, a, b))
                page.evaluate(REDRAW)
                c = snap("c.png")
                print(size, project, "redraw, no copy:       ", diff(page, b, c))
                copy(page, "short")
                d = snap("d.png")
                print(size, project, "after a short copy:    ", diff(page, c, d))
                copy(page, "short")
                e = snap("e.png")
                print(size, project, "after a second short:  ", diff(page, d, e))
                copy(page, "long")
                f = snap("f.png")
                print(size, project, "after a long copy:     ", diff(page, e, f))
                ctx.close()
        browser.close()
finally:
    ds.stop(proc)
    print("board stopped, pid", proc.pid, "exit", proc.poll())
    remove(work)
    for name in "abcdef":
        (SCRATCH / f"{name}.png").unlink(missing_ok=True)
    print("removed", not work.exists())
