# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""Verifier probe 3: storage refused, on the checkout given (head or base)."""
import json, shutil, sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(sys.argv[1]) / "scripts"))
import docs_screenshots as ds
from playwright.sync_api import sync_playwright
ds.Cfg.root = Path(sys.argv[1]).resolve()
ds.Cfg.demo = ds.Cfg.root / "docs" / "demo"
def U(url, q):
    b = url.split("#")[0]
    return f"{b}{'&' if '?' in b else '?'}{q}"
work = Path(tempfile.mkdtemp(prefix="chantier-verif-"))
proc = None
try:
    surface = ds.make_surface(work); home = work / "home"; home.mkdir()
    proc, url = ds.start_board(surface, home)
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        ctx = br.new_context(viewport={"width": 1400, "height": 860}, color_scheme="light")
        mode = sys.argv[2]
        script = {
            "set": "Storage.prototype.setItem = function () { throw new DOMException('full', 'QuotaExceededError'); };",
            "get": "Storage.prototype.getItem = function () { throw new DOMException('denied', 'SecurityError'); };",
            "all": "const boom = () => { throw new DOMException('denied', 'SecurityError'); }; Object.defineProperty(window, 'localStorage', { get: boom });",
        }[mode]
        ctx.add_init_script(script)
        page = ctx.new_page()
        errs = []
        page.on("pageerror", lambda e: errs.append(str(e)[:200]))
        page.goto(U(url, "p=shop-api&v=triage&lang=en"))
        page.wait_for_timeout(4000)
        print(json.dumps({"errors": errs[:5], "nav_buttons": page.locator("#side-nav button").count(), "main": page.inner_text(".main")[:100]}))
        fold = page.locator("#side-fold")
        if fold.count() and page.locator("#side-nav button").count():
            fold.click(); page.wait_for_timeout(800)
            print("folded after click:", page.locator(".app.folded").count(), errs[:5])
            fold.click(); page.wait_for_timeout(800)
            print("after second click:", page.locator(".app.folded").count(), errs[:5])
        br.close()
finally:
    if proc: ds.stop(proc)
    shutil.rmtree(work, ignore_errors=True)
