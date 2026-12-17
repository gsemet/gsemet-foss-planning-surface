# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""Verifier probe 5 (CR-647): item 14, the geometry of every [data-key] element at 375 and 1400 (expanded).
usage: probe5.py <checkout> <label>"""
import json, shutil, sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(sys.argv[1]) / "scripts"))
import docs_screenshots as ds
from playwright.sync_api import sync_playwright
ds.Cfg.root = Path(sys.argv[1]).resolve()
ds.Cfg.demo = ds.Cfg.root / "docs" / "demo"
EV = Path(__file__).parent / "evidence"
def U(url, q):
    b = url.split("#")[0]
    return f"{b}{'&' if '?' in b else '?'}{q}"
VIEWS = ["home", "inbox", "triage", "batch&t=kanban", "batch&t=graph", "prs", "history", "costs", "dashboard", "config", "help"]
GEO = """() => { const out = {}; const seen = {}; for (const e of document.querySelectorAll('[data-key]')) { const k = e.dataset.key; seen[k] = (seen[k]||0)+1; const r = e.getBoundingClientRect(); out[k + '#' + seen[k]] = [Math.round(r.left), Math.round(r.top), Math.round(r.width), Math.round(r.height)]; } const m = document.querySelector('.main').getBoundingClientRect(); out['__main'] = [Math.round(m.left), Math.round(m.top), Math.round(m.width), Math.round(m.height)]; out['__scroll'] = [document.querySelector('.main').scrollHeight, document.querySelector('.app').scrollHeight]; return out; }"""
work = Path(tempfile.mkdtemp(prefix="chantier-verif-"))
proc = None
res = {}
try:
    surface = ds.make_surface(work); home = work / "home"; home.mkdir()
    proc, url = ds.start_board(surface, home)
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        for w, h in ((375, 812), (1400, 860), (761, 800)):
            ctx = br.new_context(viewport={"width": w, "height": h}, color_scheme="light", reduced_motion="reduce")
            for v in VIEWS:
                page = ctx.new_page()
                page.goto(U(url, f"p=shop-api&v={v}&lang=en"))
                page.wait_for_selector("[data-key]", state="attached")
                ds.settle(page)
                page.wait_for_timeout(500)
                res[f"{w}|{v}"] = page.evaluate(GEO)
                page.close()
            ctx.close()
        br.close()
finally:
    if proc: ds.stop(proc)
    shutil.rmtree(work, ignore_errors=True)
(EV / f"geo-{sys.argv[2]}.json").write_text(json.dumps(res), encoding="utf-8")
print("done", sys.argv[2], len(res))
