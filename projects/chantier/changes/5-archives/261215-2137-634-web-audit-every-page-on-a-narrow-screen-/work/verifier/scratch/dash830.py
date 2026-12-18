# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""Verifier probe: Costs, not-finished batch, 830px: are the controls whole and do they work."""
import shutil, sys, tempfile
from pathlib import Path
sys.path.insert(0, sys.argv[1])
import docs_screenshots as ds
ds.Cfg.widths = [int(w) for w in sys.argv[3].split(",")]
ds.Cfg.only = {"dashboard"}
ds.Cfg.write = False
if len(sys.argv) > 4:
    ds.Cfg.root = Path(sys.argv[4]).resolve(); ds.Cfg.demo = ds.Cfg.root / "docs" / "demo"
EVID = Path(sys.argv[2])

def hook(page, name, size):
    print(page.evaluate("""() => { const d=document.querySelector('.dash'); const t=document.createElement('table'); t.style.width='30px'; t.style.tableLayout='fixed'; t.innerHTML='<tr><td><b>CR-144</b> a long title that wraps here</td></tr>'; d.appendChild(t); const b=t.querySelector('b'); const r=document.createRange(); r.selectNodeContents(b); const rs=[...r.getClientRects()]; return [rs.length, getComputedStyle(b).whiteSpace]; }"""))
    page.wait_for_timeout(300)
    page.screenshot(path=str(EVID / f'{name}-{size}-bottom.png'))
    print(page.evaluate("() => [...document.querySelectorAll('.home *')].filter(e => e.children.length==0 && /^CR-\\d+\$/.test(e.textContent.trim()) && e.getBoundingClientRect().height > 30).map(e => e.textContent)"))

ds.Cfg.hook = hook
ds.run(sys.executable, "-m", "playwright", "install", "chromium")
work = Path(tempfile.mkdtemp(prefix="chantier-verif-"))
proc = None
try:
    ds.set_scrub(work)
    surface = ds.make_surface(work)
    home = work / "home"; home.mkdir()
    proc, url = ds.start_board(surface, home)
    ds.capture(url)
finally:
    if proc is not None: ds.stop(proc)
    shutil.rmtree(work, ignore_errors=True)
