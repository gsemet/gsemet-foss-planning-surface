# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""Probe: Timeline slot lines on the demo copy, by the real board. Args: <checkout> <out> <limit|none>"""
import json, shutil, subprocess, sys, tempfile
from pathlib import Path

checkout = Path(sys.argv[1]).resolve()
out = Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
limits = sys.argv[3].split(",")
sys.path.insert(0, str(checkout / "scripts"))
import docs_screenshots as d
from playwright.sync_api import sync_playwright

d.Cfg.root = checkout
d.Cfg.demo = checkout / "docs" / "demo"
subprocess.run([sys.executable, "-m", "playwright", "install", "chromium"], check=True)
work = Path(tempfile.mkdtemp(prefix="chantier-vp-"))
d.set_scrub(work)
proc = None
JS = """() => {
 const r = e => { const b = e.getBoundingClientRect(); return [Math.round(b.left*10)/10, Math.round(b.top*10)/10, Math.round(b.width*10)/10, Math.round(b.height*10)/10]; };
 const lines = [...document.querySelectorAll('.slotline')].map(l => ({kind: l.dataset.slots, label: l.querySelector('.slabel').textContent, labelRect: r(l.querySelector('.slabel')),
   boxes: [...l.querySelectorAll('.slot')].map(s => ({cls: s.className, text: s.textContent, title: s.title, rect: r(s), bg: getComputedStyle(s).backgroundColor, fg: getComputedStyle(s).color}))}));
 const legend = [...document.querySelectorAll('.tl-legend li')].map(e => e.textContent);
 const canvas = document.querySelector('.tl-canvas');
 const lead = document.querySelector('.lane.lead');
 const rail = [...document.querySelectorAll('.rail')].map(r_ => r_.getBBox().y);
 return {lines, legend, canvas: r(canvas), lead: lead ? r(lead) : null, axis: document.querySelector('.tl-axis, .axis') ? r(document.querySelector('.tl-axis, .axis')) : null, rail: rail.slice(0,2),
   svgH: document.querySelector('.tl-canvas svg')?.getBoundingClientRect().height,
   firstLane: document.querySelectorAll('.lane')[1] ? r(document.querySelectorAll('.lane')[1]) : null, scrollW: document.querySelector('.tl-scroll').scrollWidth, clientW: document.querySelector('.tl-scroll').clientWidth};
}"""
try:
    surface = d.make_surface(work)
    home = work / "home"; home.mkdir()
    proc, url = d.start_board(surface, home)
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        for lim in limits:
            cfg = surface / "chantier.yaml"
            if lim == "none":
                cfg.unlink(missing_ok=True)
            else:
                cfg.write_text(f"surface:\n  slots: {lim}\n", encoding="utf-8")
            for size, vp in (("pc", {"width": 1400, "height": 860}), ("narrow", {"width": 375, "height": 812})):
                ctx = br.new_context(viewport=vp, locale="en-US", timezone_id="UTC", reduced_motion="reduce", has_touch=size == "narrow", is_mobile=size == "narrow")
                ctx.clock.set_fixed_time("2026-06-18T10:30:00Z")
                ctx.route_web_socket("**/api/v1/ws", d.fix_board_socket)
                ctx.route("**/api/v1/call/board.get", d.fix_board_call)
                page = ctx.new_page()
                for proj in ("shop-api", "docs-portal"):
                    d.goto(page, url, "batch&t=timeline", proj)
                    page.wait_for_selector(".tl .blk", state="attached")
                    d.settle(page)
                    res = page.evaluate(JS)
                    name = f"lim-{lim}-{size}-{proj}"
                    (out / f"{name}.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
                    page.locator(".vframe.tl").screenshot(path=str(out / f"{name}.png"), animations="disabled")
                    print(name, "lines", [(l['kind'], [(b['text'], b['cls'].split()[-1]) for b in l['boxes']]) for l in res['lines']], res['legend'])
                ctx.close()
        br.close()
finally:
    if proc is not None:
        d.stop(proc)
    shutil.rmtree(work, ignore_errors=True)
