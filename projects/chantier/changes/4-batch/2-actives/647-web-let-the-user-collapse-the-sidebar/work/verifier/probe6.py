# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""Verifier probe 6 (CR-647, r4): #side-fold click works; PR fold buttons collapsed at 1400 (kanban, graph)."""
import json, shutil, sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(sys.argv[1]) / "scripts"))
import docs_screenshots as ds
from playwright.sync_api import sync_playwright
ds.Cfg.root = Path(sys.argv[1]).resolve(); ds.Cfg.demo = ds.Cfg.root / "docs" / "demo"
def U(url, q):
    b = url.split("#")[0]; return f"{b}{'&' if '?' in b else '?'}{q}"
work = Path(tempfile.mkdtemp(prefix="chantier-verif-")); proc = None; out = {}
try:
    surface = ds.make_surface(work); home = work / "home"; home.mkdir()
    proc, url = ds.start_board(surface, home)
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        ctx = br.new_context(viewport={"width": 1400, "height": 860})
        page = ctx.new_page()
        page.goto(U(url, "p=shop-api&v=batch&t=kanban&lang=en")); page.wait_for_selector("[data-key]", state="attached"); ds.settle(page)
        box = lambda s: page.evaluate("s=>[...document.querySelectorAll(s)].map(e=>{const r=e.getBoundingClientRect();return [Math.round(r.width),Math.round(r.height)]})", s)
        out["side-fold expanded"] = box("#side-fold"); out["sidebar w"] = page.evaluate("document.querySelector('aside.side').getBoundingClientRect().width")
        out["pr folds exp"] = box("[data-key^='fold-open-c:']")
        page.click("#side-fold"); page.wait_for_timeout(400)
        out["sidebar w after click"] = page.evaluate("document.querySelector('aside.side').getBoundingClientRect().width")
        out["side-fold collapsed"] = box("#side-fold"); out["pr folds collapsed kanban"] = box("[data-key^='fold-open-c:']")
        page.goto(U(url, "p=shop-api&v=batch&t=graph&lang=en")); page.wait_for_selector("[data-key]", state="attached"); ds.settle(page); page.wait_for_timeout(400)
        out["pr folds collapsed graph"] = box("[data-key^='fold-open-c:']")
        page.click("#side-fold"); page.wait_for_timeout(400)
        out["sidebar w re-expanded"] = page.evaluate("document.querySelector('aside.side').getBoundingClientRect().width")
        out["pr folds graph exp"] = box("[data-key^='fold-open-c:']")
        br.close()
finally:
    if proc: ds.stop(proc)
    shutil.rmtree(work, ignore_errors=True)
(Path(sys.argv[2])).write_text(json.dumps(out, indent=1))
print(json.dumps(out))
