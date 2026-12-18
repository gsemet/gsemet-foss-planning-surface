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


J = """() => { const l=document.querySelector('.home .prlist'); if(!l) return null; const r=l.getBoundingClientRect(); const cs=getComputedStyle(l);
  return {h:Math.round(r.height), cap:Math.round(0.4*innerHeight), scrollable:l.scrollHeight>l.clientHeight+1, rows:l.children.length, oy:cs.overflowY, scrollX: document.documentElement.scrollWidth-document.documentElement.clientWidth}; }"""
def main():
    work = Path(tempfile.mkdtemp(prefix="cr641h-")); proc = None
    try:
        ds.set_scrub(work)
        demo = work / "demo"; make_demo(demo); ds.Cfg.demo = demo
        surface = ds.make_surface(work); home = work / "home"; home.mkdir()
        proc, url = ds.start_board(surface, home)
        with sync_playwright() as pw:
            br = pw.chromium.launch()
            for (w, h) in ((375, 812), (760, 800), (1400, 860)):
                for proj, label in (("shop-api", "home"), ("*", "overview")):
                    ctx = br.new_context(viewport={"width": w, "height": h}, locale="en-US", timezone_id="UTC", color_scheme="light", reduced_motion="reduce")
                    ctx.clock.set_fixed_time(ds.CLOCK); ctx.route_web_socket("**/api/v1/ws", ds.fix_board_socket); ctx.route("**/api/v1/call/board.get", ds.fix_board_call)
                    page = ctx.new_page(); ds.goto(page, url, "home", proj); page.wait_for_selector(".home .prlist", state="attached", timeout=20000); ds.settle(page)
                    r = page.evaluate(J); ok = r and r["h"] <= r["cap"] + 1 and r["scrollable"] and r["scrollX"] == 0
                    print(("ok  " if ok else "FAIL"), label, f"{w}x{h}", r)
                    ctx.close()
            br.close()
    finally:
        if proc is not None: ds.stop(proc)
        shutil.rmtree(work, ignore_errors=True)
main()
