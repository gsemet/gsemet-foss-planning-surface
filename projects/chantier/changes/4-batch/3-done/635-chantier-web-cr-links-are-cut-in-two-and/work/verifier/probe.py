# Probe: computed colour of every link, and whole-line check of every CR/PR number, per page.
# usage: probe.py <checkout> <out.json>
import json, sys, tempfile, shutil
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[0]))
import importlib.util
checkout = Path(sys.argv[1]).resolve()
spec = importlib.util.spec_from_file_location("ds", checkout / "scripts" / "docs_screenshots.py")
ds = importlib.util.module_from_spec(spec); spec.loader.exec_module(ds)
ds.Cfg.root = checkout; ds.Cfg.demo = checkout / "docs" / "demo"
from playwright.sync_api import sync_playwright

PAGES = [
 ("*", "dashboard&dt=spending"), ("shop-api", "dashboard&dt=spending"), ("mobile-app", "dashboard&dt=spending"),
 ("shop-api", "history"), ("*", "history"), ("shop-api", "help"), ("shop-api", "home"), ("*", "home"),
 ("shop-api", "inbox"), ("*", "inbox"), ("mobile-app", "costs"), ("shop-api", "costs"), ("shop-api", "prs"),
 ("*", "prs"), ("shop-api", "batch"), ("shop-api", "triage"),
]
JS = r"""() => {
 const out = {links: [], numbers: [], visited: 0};
 for (const a of document.querySelectorAll('a')) {
   const r = a.getBoundingClientRect();
   out.links.push({cls: a.className, text: a.textContent.trim().slice(0,30), color: getComputedStyle(a).color, shown: r.width>0});
 }
 for (const sh of document.styleSheets) { try { for (const r of sh.cssRules) if (r.selectorText && r.selectorText.includes(':visited')) out.visited++; } catch(e){} }
 const re = /CR-\d+|[#!]\d+/g;
 const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
 let n;
 while ((n = w.nextNode())) {
   const p = n.parentElement; if (!p || ['SCRIPT','STYLE','TEXTAREA'].includes(p.tagName)) continue;
   for (const m of n.data.matchAll(re)) {
     const rg = document.createRange(); rg.setStart(n, m.index); rg.setEnd(n, m.index + m[0].length);
     const rects = [...rg.getClientRects()].filter(x => x.width > 0);
     if (!rects.length) continue;
     const tops = new Set(rects.map(x => Math.round(x.top)));
     const own = p.closest('.nw') !== null;
     out.numbers.push({num: m[0], lines: tops.size, own, ctx: n.data.slice(Math.max(0,m.index-15), m.index+20), where: p.tagName + '.' + p.className});
   }
 }
 return out;
}"""
res = {}
work = Path(tempfile.mkdtemp(prefix="v635-"))
proc = None
try:
    surface = ds.make_surface(work); home = work / "home"; home.mkdir()
    proc, url = ds.start_board(surface, home)
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        for size, vp in ds.SIZES.items():
            for lang in ("en", "fr"):
                ctx = b.new_context(viewport=vp, locale="en-US", timezone_id="UTC", color_scheme="light", reduced_motion="reduce")
                ctx.clock.set_fixed_time("2026-06-18T10:30:00Z")
                page = ctx.new_page()
                for proj, view in PAGES:
                    base = url.split("#", 1)[0]; sep = "&" if "?" in base else "?"
                    page.goto(f"{base}{sep}p={proj}&v={view}&lang={lang}")
                    try:
                        page.wait_for_selector("[data-key]", state="attached", timeout=15000)
                        ds.settle(page)
                    except Exception as e:
                        res[f"{size}/{lang}/{proj}/{view}"] = {"error": str(e)[:80]}; continue
                    res[f"{size}/{lang}/{proj}/{view}"] = page.evaluate(JS)
                ctx.close()
        b.close()
finally:
    if proc is not None: ds.stop(proc)
    shutil.rmtree(work, ignore_errors=True)
Path(sys.argv[2]).write_text(json.dumps(res, indent=1), encoding="utf-8")
