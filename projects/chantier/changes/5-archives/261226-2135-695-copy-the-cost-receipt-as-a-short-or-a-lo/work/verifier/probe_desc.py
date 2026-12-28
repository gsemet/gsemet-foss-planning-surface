# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49", "pillow"]
# ///
"""CR-695 description pass: proves two statements of the PR body.
Usage: probe_desc.py <head checkout> <scratch folder>

The "without" variant of costs.js is served by request interception; no file of the checkout
is edited. probe.py's helpers are reused; its board is stopped by its own process id."""

import sys
from pathlib import Path

HEAD, SCRATCH = (Path(a).resolve() for a in sys.argv[1:3])
sys.argv = [sys.argv[0], str(HEAD), str(HEAD), str(SCRATCH), str(SCRATCH), "desc"]
source = Path(__file__).with_name("probe.py").read_text(encoding="utf-8")
exec(compile(source.rsplit("\nmain()", 1)[0], "probe.py", "exec"))

JS = HEAD / "skills/chantier/scripts/cli/src/chantier/clients/web/js/views/costs.js"
DROPPED = ("  document.activeElement?.blur();\n", "  if (document.activeElement === document.body) focusCopy(root);\n")
FOCUS = """() => { const e = document.activeElement;
  return `${e.tagName} key=${e.dataset?.key ?? '-'} text=${(e.textContent || '').trim().slice(0, 40)}`; }"""
SHIFT = """() => { const m = document.querySelector('.copy-menu'); const r = m.getBoundingClientRect();
  return `shift=${m.style.getPropertyValue('--shift')} left=${Math.round(r.left)} right=${Math.round(r.right)} window=${innerWidth}`; }"""


def focus_after_copy(browser, url, work, project, without):
    ctx = context(browser, work)
    served = []
    if without:
        text = JS.read_text(encoding="utf-8").replace("\r\n", "\n")
        for line in DROPPED:
            assert text.count(line) == 1, line
            text = text.replace(line, "")
        ctx.route("**/js/views/costs.js*", lambda route: (served.append(1), route.fulfill(
            body=text, content_type="text/javascript; charset=utf-8")))
    page = open_page(ctx, url, project)
    for version in ("short", "long"):
        copy(page, version)
        page.wait_for_timeout(300)
        tag = "without the two focus lines" if without else "head"
        print(f"focus {tag} {project} {version}: {page.evaluate(FOCUS)} served-variant={bool(served)}")
    ctx.close()


def resize(browser, url, work):
    ctx = context(browser, work, 320, 800)
    page = open_page(ctx, url, "mobile-app")
    page.click(BTN)
    page.wait_for_timeout(300)
    print("resize opened at 320:", page.evaluate(SHIFT))
    page.set_viewport_size({"width": 1400, "height": 800})
    page.wait_for_timeout(1000)
    print("resize then 1400, no redraw:", page.evaluate(SHIFT))
    page.evaluate("""async () => { const s = await import(new URL('js/core/store.js', document.baseURI));
        s.update({now: '2026-06-18T12:00:00Z'}); }""")
    page.wait_for_timeout(500)
    print("resize after a redraw:", page.evaluate(SHIFT))
    ctx.close()


work = SCRATCH / "d"
proc = None
try:
    proc, url = board(HEAD, work)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for project in ("mobile-app", "shop-api"):
            for without in (False, True):
                focus_after_copy(browser, url, work, project, without)
        resize(browser, url, work)
        browser.close()
finally:
    if proc is not None:
        ds.stop(proc)
        print("board stopped, pid", proc.pid, "exit", proc.poll())
    remove(work)
    print("removed", work.name, not work.exists())
