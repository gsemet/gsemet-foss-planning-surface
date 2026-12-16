# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""CR-641 probe: the demo batch with many PRs to review and many drafts; measures and captures."""
import argparse, copy, json, shutil, subprocess, sys, tempfile
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument("--checkout", required=True)
ap.add_argument("--out", required=True)
ap.add_argument("--mode", default="stack")
ap.add_argument("--widths", default="375,600,760,900,1100,1250,1400")
ap.add_argument("--height", type=int, default=800)
ap.add_argument("--tabs", default="kanban,graph,timeline,gantt,cards")
ap.add_argument("--shots", action="store_true")
ap.add_argument("--review", type=int, default=7)
ap.add_argument("--drafts", type=int, default=7)
a = ap.parse_args()
root = Path(a.checkout).resolve()
sys.path.insert(0, str(root / "scripts"))
import docs_screenshots as ds
from playwright.sync_api import sync_playwright

ds.Cfg.root = root
out = Path(a.out); out.mkdir(parents=True, exist_ok=True)

def make_demo(dst: Path):
    shutil.copytree(root / "docs" / "demo", dst)
    base = dst / "projects" / "shop-api" / "changes" / "4-batch"
    bj = json.loads((base / "batch.json").read_text(encoding="utf-8"))
    bj["mode"] = a.mode
    crs = bj["crs"]
    ready = next(c for c in crs if c["id"] == "CR-142")
    draft = next(c for c in crs if c["id"] == "CR-144")
    n = 200
    for c in crs:
        if c["id"] in ("CR-142","CR-143","CR-149"): c["pr_draft"] = False; c["order"] = c["order"] - 100
    prev = "CR-143"
    for i in range(a.review):
        c = copy.deepcopy(ready); n += 1
        c.update(id=f"CR-{n}", order=0.01*i if False else i+1-100, pr=f"https://github.com/example/shop-api/pull/{n}", pr_draft=False,
                 title=f"Change Specification: Extra ready change number {i+1} with a long title to wrap",
                 path=f"4-batch/2-actives/{n}-extra", after=[], stacked=True,
                 branch=f"chantier/batch-03/cr-{n}-extra", worktree=f"/work/x/{n}")
        prev = c["id"]; crs.append(c)
    for i in range(a.drafts):
        c = copy.deepcopy(draft); n += 1
        c.update(id=f"CR-{n}", order=n, pr=f"https://github.com/example/shop-api/pull/{n}",
                 title=f"Change Specification: Extra draft change number {i+1}",
                 path=f"4-batch/2-actives/{n}-extra", after=[],
                 branch=f"chantier/batch-03/cr-{n}-extra", worktree=f"/work/x/{n}")
        crs.append(c)
    (base / "batch.json").write_text(json.dumps(bj, indent=1), encoding="utf-8")
    for c in crs:
        if c["id"].startswith("CR-2"):
            d = base / "2-actives" / c["path"].split("/")[-1]
            shutil.copytree(base / "2-actives" / "142-persistent-cart", d)


JS = """() => { const b=document.querySelector('.bkanban .board'); const r=b.getBoundingClientRect(); const p=document.querySelector('.prpanel');
 return {kz:b.dataset.vars, sl:Math.round(b.scrollLeft), sw:b.scrollWidth, cw:b.clientWidth, top:Math.round(r.top), bot:Math.round(r.bottom), h:Math.round(r.height), win:innerHeight,
  panelOpen: !!(p && p.classList.contains('open')), ptop: p? Math.round(p.getBoundingClientRect().bottom):null}; }"""

def main():
    work = Path(tempfile.mkdtemp(prefix="cr641v-")); proc = None
    try:
        ds.set_scrub(work)
        demo = work / "demo"; make_demo(demo); ds.Cfg.demo = demo
        surface = ds.make_surface(work); home = work / "home"; home.mkdir()
        proc, url = ds.start_board(surface, home)
        with sync_playwright() as pw:
            br = pw.chromium.launch()
            def new(w, h, touch=False):
                ctx = br.new_context(viewport={"width": w, "height": h}, locale="en-US", timezone_id="UTC", color_scheme="light", reduced_motion="reduce", is_mobile=touch, has_touch=touch)
                ctx.clock.set_fixed_time(ds.CLOCK); ctx.route_web_socket("**/api/v1/ws", ds.fix_board_socket); ctx.route("**/api/v1/call/board.get", ds.fix_board_call)
                return ctx, ctx.new_page()
            def open_k(page, openpanel=False):
                ds.goto(page, url, "batch&t=kanban", "shop-api"); page.wait_for_selector(".bkanban .card", state="attached"); ds.settle(page)
                if openpanel:
                    t = page.locator(".prtoggle")
                    if t.count() and t.first.is_visible(): t.first.click(); page.wait_for_timeout(300)
            # 1. ctrl+wheel both directions and bounds
            ctx, page = new(1400, 860); open_k(page)
            page.mouse.move(700, 500)
            seq = []
            for d in (-300,)*12:
                page.keyboard.down("Control"); page.mouse.wheel(0, d); page.keyboard.up("Control"); page.wait_for_timeout(120)
            seq.append(page.evaluate(JS)["kz"])
            for d in (300,)*25:
                page.keyboard.down("Control"); page.mouse.wheel(0, d); page.keyboard.up("Control"); page.wait_for_timeout(120)
            seq.append(page.evaluate(JS)["kz"])
            for d in (-300,)*4:
                page.keyboard.down("Control"); page.mouse.wheel(0, d); page.keyboard.up("Control"); page.wait_for_timeout(120)
            seq.append(page.evaluate(JS)["kz"])
            print("CTRLWHEEL up x12, down x25, up x4:", seq)
            out_dis = page.evaluate("() => [document.querySelector('[data-zoom=out]').disabled, document.querySelector('[data-zoom=in]').disabled]")
            print("buttons disabled (out,in) now:", out_dis)
            ctx.close()
            # 2. pan vs snap at widths <= 760, zoom 1 and 1.5, buttons/keys/drag(touch emulation by mouse)
            for (w, h, touch) in ((760, 800, False), (760, 800, True), (600, 800, False), (375, 812, True)):
                for zoomclicks in (0, 3):
                    ctx, page = new(w, h, touch); open_k(page)
                    page.locator(".vframe").evaluate("el => el.scrollIntoView({block:'start'})"); page.wait_for_timeout(300)
                    for _ in range(zoomclicks):
                        page.click("[data-zoom=in]") if not touch else page.tap("[data-zoom=in]"); page.wait_for_timeout(250)
                    s0 = page.evaluate(JS)
                    page.click("[data-pan=right]") if not touch else page.tap("[data-pan=right]")
                    page.wait_for_timeout(150); a1 = page.evaluate(JS)["sl"]; page.wait_for_timeout(1200); a2 = page.evaluate(JS)["sl"]
                    page.click("[data-pan=right]") if not touch else page.tap("[data-pan=right]")
                    page.wait_for_timeout(1500); a3 = page.evaluate(JS)["sl"]
                    page.focus("[data-pan-box]"); page.keyboard.press("ArrowLeft"); page.wait_for_timeout(1500); a4 = page.evaluate(JS)["sl"]
                    bb = page.locator(".bkanban .board").bounding_box()
                    page.mouse.move(bb["x"] + 8, bb["y"] + bb["height"] - 6); page.mouse.down(); page.mouse.move(bb["x"] + 8 + 150, bb["y"] + bb["height"] - 6, steps=8); page.mouse.up(); page.wait_for_timeout(1500); a5 = page.evaluate(JS)["sl"]
                    print(f"PAN w={w}{'T' if touch else ' '} zoom={s0['kz']} scrollW={s0['sw']} clientW={s0['cw']}: start={s0['sl']} right@150ms={a1} settled={a2} right2={a3} left-key={a4} drag={a5}")
                    ctx.close()
            # 3. open panel on a short window: where the board lies
            for (w, h, touch) in ((900, 500, False), (900, 600, False), (900, 800, False), (375, 667, True)):
                ctx, page = new(w, h, touch); open_k(page, True)
                r = page.evaluate(JS); print(f"SHORT w={w}x{h}{'T' if touch else ' '} panelOpen={r['panelOpen']} panelBottom={r['ptop']} board top={r['top']} bottom={r['bot']} height={r['h']} win={r['win']}")
                ctx.close()
            br.close()
    finally:
        if proc is not None: ds.stop(proc)
        shutil.rmtree(work, ignore_errors=True)
main()
