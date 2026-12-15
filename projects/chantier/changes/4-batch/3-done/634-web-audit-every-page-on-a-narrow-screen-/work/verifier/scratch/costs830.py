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
ds.Cfg.only = {"costs-open"}
ds.Cfg.write = False
if len(sys.argv) > 4:
    ds.Cfg.root = Path(sys.argv[4]).resolve(); ds.Cfg.demo = ds.Cfg.root / "docs" / "demo"
EVID = Path(sys.argv[2])

def hook(page, name, size):
    r = page.evaluate("""() => {
      const main = document.querySelector('.main').getBoundingClientRect();
      const q = (s) => [...document.querySelectorAll(s)].filter(e => e.offsetParent !== null);
      const box = (e) => { const b = e.getBoundingClientRect(); return {l: Math.round(b.left), r: Math.round(b.right), w: Math.round(b.width), h: Math.round(b.height), text: e.textContent.trim().slice(0,40)}; };
      return {main: [Math.round(main.left), Math.round(main.right)],
        recompute: q('[data-recompute]').map(box), copy: q('[data-copy-receipt]').map(box),
        seg: q('.seg button').map(box), kpi: q('.kpi').map(box), ticket: q('.ticket').map(box)};
    }""")
    print(size, r)
    # copy as image and the switch really work
    sw = page.locator('.seg button')
    n = sw.count()
    before = page.locator('.seg button[aria-pressed="true"], .seg button.on, .seg button[aria-selected="true"]').first.inner_text() if page.locator('.seg button.on, .seg button[aria-pressed="true"]').count() else '?'
    sw.nth(1).scroll_into_view_if_needed(); sw.nth(1).click(); ds.settle(page)
    after = page.locator('.seg button.on, .seg button[aria-pressed="true"]').first.inner_text()
    print("switch before/after:", before, "->", after)
    cp = page.locator('[data-copy-receipt]').first
    print("copy disabled:", cp.is_disabled(), "label:", cp.inner_text())
    rc = page.locator('[data-recompute]').first
    print("recompute disabled:", rc.is_disabled(), "label:", rc.inner_text())
    rc.scroll_into_view_if_needed(); rc.click(); ds.settle(page)
    page.wait_for_timeout(1500)
    print("after recompute click:", page.locator('[data-recompute]').first.inner_text())
    page.locator('.cside').first.scroll_into_view_if_needed() if page.locator('.cside').count() else None
    page.screenshot(path=str(EVID / f"costs-open-{size}-controls.png"))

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
