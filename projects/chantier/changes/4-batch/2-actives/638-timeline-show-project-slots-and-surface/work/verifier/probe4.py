# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""Probe 4 (round 2): the wide-box text test at a given width, with the Surface line. Args: <checkout> <width> <limit>"""
import json, shutil, subprocess, sys, tempfile
from pathlib import Path
checkout = Path(sys.argv[1]).resolve(); WIDTH = int(sys.argv[2]); LIMIT = sys.argv[3]
sys.path.insert(0, str(checkout / "scripts"))
sys.path.insert(0, str(Path(__file__).parent))
import docs_screenshots as d
import importlib.util
spec = importlib.util.spec_from_file_location("p2", Path(__file__).parent / "probe2.py")
from playwright.sync_api import sync_playwright
d.Cfg.root = checkout; d.Cfg.demo = checkout / "docs" / "demo"
work = Path(tempfile.mkdtemp(prefix="chantier-vp-")); d.set_scrub(work); proc = None
src = (Path(__file__).parent / "probe2.py").read_text(encoding="utf-8")
ns = {}
exec(src[src.index("def mutate"):src.index("JS = ")], {"json": json, "Path": Path}, ns)
try:
    surface = d.make_surface(work); ns["mutate"](surface)
    (surface / 'chantier.yaml').write_text(f'surface:\n  slots: {LIMIT}\n', encoding='utf-8')
    home = work / "home"; home.mkdir()
    proc, url = d.start_board(surface, home)
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        ctx = br.new_context(viewport={"width": WIDTH, "height": 860 if WIDTH > 500 else 812}, has_touch=WIDTH < 500, is_mobile=WIDTH < 500, locale="en-US", timezone_id="UTC", reduced_motion="reduce")
        ctx.clock.set_fixed_time("2026-06-18T10:30:00Z")
        ctx.route_web_socket("**/api/v1/ws", d.fix_board_socket); ctx.route("**/api/v1/call/board.get", d.fix_board_call)
        page = ctx.new_page(); d.goto(page, url, "batch&t=timeline", "shop-api")
        page.wait_for_selector(".tl .blk", state="attached"); d.settle(page)
        for _ in range(12):
            if page.locator('[data-zoom="out"]').is_disabled(): break
            page.click('[data-zoom="out"]')
        print("ZOOM MIN")
        print(json.dumps(page.evaluate("() => [...document.querySelectorAll('.slotline.project .slot')].map(s => { const r = s.getBoundingClientRect(); const c = s.closest('.tl-canvas').getBoundingClientRect(); return [s.title.slice(15,60), +(r.left-c.left).toFixed(2), +(r.right-c.left).toFixed(2), s.style.cssText, s.dataset.vars]; })"), indent=0))
        print("PAUSE BANDS", page.evaluate("() => [...document.querySelectorAll('.tl-canvas .band, .tl-canvas [class*=pause], .tl-canvas [class*=fold]')].map(b => [b.className, b.getBoundingClientRect().left - b.closest('.tl-canvas').getBoundingClientRect().left, b.getBoundingClientRect().width])"))
        for _ in range(12):
            if page.locator('[data-zoom="in"]').is_disabled(): break
            page.click('[data-zoom="in"]')
        res = page.evaluate("""() => { const b = document.querySelector('.tl-scroll'); const out = []; const W = b.clientWidth;
          for (let p = 0; p <= 1.0001; p += 0.01) { b.scrollLeft = (b.scrollWidth - b.clientWidth) * p; const vb = b.getBoundingClientRect();
            for (const s of document.querySelectorAll('.slot')) { const r = s.getBoundingClientRect(); const sp = s.querySelector('span').getBoundingClientRect(); const vis = Math.min(r.right, vb.right) - Math.max(r.left, vb.left); if (r.width > W && vis >= sp.width + 12) { out.push([+p.toFixed(2), r.width|0, vis|0, Math.round(sp.left-vb.left), s.title.slice(0, 50), sp.width > 0 && sp.left >= vb.left - 1 && sp.right <= vb.right + 1]); } } }
          return out; }""")
        print("WIDE BOXES: rows", len(res), "not in view", [x for x in res if not x[-1]]); print("boxes seen", sorted({x[4] for x in res}))
        print('LABELS', page.evaluate("() => { const b = document.querySelector('.tl-scroll'); const o = []; for (const p of [0, .5, 1]) { b.scrollLeft = (b.scrollWidth - b.clientWidth) * p; const vb = b.getBoundingClientRect(); o.push([p, [...document.querySelectorAll('.slabel')].map(l => Math.round(l.getBoundingClientRect().left - vb.left)), [...document.querySelectorAll('.lhead')].slice(0,1).map(l => Math.round(l.getBoundingClientRect().left - vb.left))]); } return o; }"))
        br.close()
finally:
    if proc is not None: d.stop(proc)
    shutil.rmtree(work, ignore_errors=True)
