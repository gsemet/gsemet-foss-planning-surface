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

PROBE = """
() => {
  const r = (el) => { const b = el.getBoundingClientRect(); return {t:b.top,b:b.bottom,l:b.left,r:b.right,h:b.height}; };
  const panel = document.querySelector('.prpanel');
  const col = document.querySelector('.batch .prcol');
  if (!col) return {err: 'no block'};
  const item = panel || col;
  const hdr = panel ? panel.querySelector('.prtoggle') : col.querySelector('h3');
  const drafts = [...col.querySelectorAll('.prsub ~ .card, .prsub ~ a.card, .prsub ~ .stackrail .card')];
  const bordered = (e) => { const cs = getComputedStyle(e); return parseFloat(cs.borderTopWidth) > 0 && cs.borderTopStyle !== 'none'; };
  const frameOf = (e) => { let x = e; while (x && x !== document.body) { if (bordered(x) && x.matches('.prcol,.prpanel,.prtoggle,.prs,.prbody')) return x; x = x.parentElement; } return null; };
  const hf = frameOf(hdr), df = drafts.length ? frameOf(drafts[0]) : null;
  const out = {panel: !!panel, win: window.innerHeight, nDrafts: drafts.length};
  out.sameFrame = !!hf && hf === df;
  out.frameCls = [hf && hf.className, df && df.className];
  const fr = hf ? r(hf) : r(item);
  out.insideAll = drafts.every(d => { const q = r(d); return q.l >= fr.l - 1 && q.r <= fr.r + 1; });
  out.itemH = fr.h;
  const tp = document.querySelector('.batch [role=tabpanel]'); out.tabpanelH = tp ? r(tp).h : null;
  const tpr = tp ? r(tp) : null; const prs = document.querySelector('.batch .prs');
  out.beside = !panel && !!prs && !!tpr && r(prs).l >= tpr.r - 1 && r(prs).t < tpr.b;
  out.viewH = tpr ? tpr.h : null;
  const bw = document.querySelector('.batch .bwrap'); out.bwrapH = bw ? r(bw).h : null;
  const sc = [col, ...col.querySelectorAll('*'), ...(panel ? [panel, panel.querySelector('.prbody')] : [])].filter(e => { const o = getComputedStyle(e).overflowY; return (o === 'auto' || o === 'scroll') && e.scrollHeight > e.clientHeight + 1; });
  out.scrollers = sc.map(e => e.className);
  out.scrollX = Math.max(document.documentElement.scrollWidth - document.documentElement.clientWidth, document.querySelector('.main').scrollWidth - document.querySelector('.main').clientWidth);
  out.hdrBottomOfItemTop = hdr ? r(hdr).t - fr.t : null;
  out._scroller = sc.length ? sc[sc.length-1].className : null;
  return out;
}
"""

AFTER = """
() => {
  const r = (el) => { const b = el.getBoundingClientRect(); return {t:b.top,b:b.bottom,l:b.left,r:b.right,h:b.height}; };
  const panel = document.querySelector('.prpanel'); const col = document.querySelector('.batch .prcol');
  const drafts = [...col.querySelectorAll('.prsub ~ .card, .prsub ~ a.card, .prsub ~ .stackrail .card')];
  const hdr = panel ? panel.querySelector('.prtoggle') : col.querySelector('h3');
  const last = drafts[drafts.length-1];
  const fr = r(panel || col); const q = r(last), h = r(hdr);
  return {lastInside: q.t >= fr.t - 1 && q.b <= fr.b + 1, hdrInside: h.t >= fr.t - 1 && h.b <= fr.b + 1 && h.h > 0, lastVisible: q.t >= 0 && q.b <= window.innerHeight + 1};
}
"""

def main():
    work = Path(tempfile.mkdtemp(prefix="cr641-"))
    proc = None
    try:
        ds.set_scrub(work)
        demo = work / "demo"; make_demo(demo)
        ds.Cfg.demo = demo
        surface = ds.make_surface(work)
        home = work / "home"; home.mkdir()
        proc, url = ds.start_board(surface, home)
        rows = []
        with sync_playwright() as pw:
            br = pw.chromium.launch()
            for w in [int(x) for x in a.widths.split(",")]:
                for touch in (False, True) if w <= 1100 else (False,):
                    ctx = br.new_context(viewport={"width": w, "height": a.height}, locale="en-US", timezone_id="UTC",
                                         color_scheme="light", reduced_motion="reduce",
                                         is_mobile=touch, has_touch=touch)
                    ctx.clock.set_fixed_time(ds.CLOCK)
                    ctx.route_web_socket("**/api/v1/ws", ds.fix_board_socket)
                    ctx.route("**/api/v1/call/board.get", ds.fix_board_call)
                    page = ctx.new_page()
                    for tab in a.tabs.split(","):
                        ds.goto(page, url, "batch&t=" + tab, "shop-api")
                        page.wait_for_selector(".prs, .prpanel", state="attached", timeout=20000)
                        ds.settle(page)
                        tog = page.locator(".prtoggle")
                        if tog.count() and tog.first.is_visible():
                            tog.first.click(); page.wait_for_timeout(300)
                        res = page.evaluate(PROBE)
                        if "err" not in res:
                            box = page.locator(".prpanel" if res["panel"] else ".batch .prcol").first
                            box.scroll_into_view_if_needed(); bb = box.bounding_box()
                            page.mouse.move(bb["x"] + bb["width"] / 2, min(bb["y"] + bb["height"] / 2, a.height - 5))
                            for _ in range(8): page.mouse.wheel(0, 3000); page.wait_for_timeout(60)
                            page.wait_for_timeout(200)
                            res.update(page.evaluate(AFTER))
                        res.update(w=w, tab=tab, touch=touch, mode=a.mode)
                        rows.append(res)
                        if a.shots:
                            import os
                            if not os.environ.get("ENDSHOT"): page.evaluate("document.querySelectorAll('.prbody,.prcol,.main,.batch *').forEach(e=>{e.scrollTop=0}); window.scrollTo(0,0)")
                            else: page.evaluate("(document.querySelector('.prpanel')||document.querySelector('.batch .prcol')).scrollIntoView({block:'start'})")
                            page.screenshot(path=str(out / f"{a.mode}-{tab}-{w}{'t' if touch else ''}.png"), animations="disabled")
                    ctx.close()
            br.close()
        (out / f"probe-{a.mode}.json").write_text(json.dumps(rows, indent=1), encoding="utf-8")
        fails = 0
        for r in rows:
            if "err" in r: print(r["w"], r["tab"], r["err"]); continue
            cap = 0.4 * r["win"]
            if r["beside"]:
                lim = r["win"] if r["tab"] in ("graph", "cards") else r["bwrapH"]
            else: lim = cap
            A1 = r["sameFrame"] and r["insideAll"]
            A2 = r["itemH"] <= lim + 1
            A3 = r["lastInside"] and r["hdrInside"]
            A4 = (r["tabpanelH"] or 0) >= 199.5
            A5 = r["scrollX"] == 0 and len(r["scrollers"]) <= 1
            ok = A1 and A2 and A3 and A4 and A5
            fails += (not ok)
            print(f"{'ok  ' if ok else 'FAIL'} w={r['w']:>4}{'T' if r['touch'] else ' '} {r['tab']:9} panel={int(r['panel'])} beside={int(r['beside'])} frame1={int(A1)} cap={int(A2)}({r['itemH']:.0f}<={lim:.0f}) lastReach+hdr={int(A3)} tab>=200={int(A4)}({(r['tabpanelH'] or 0):.0f}) 1scroll+noX={int(A5)}{r['scrollers']}")
        print("TOTAL", len(rows), "FAILING", fails)
    finally:
        if proc is not None: ds.stop(proc)
        shutil.rmtree(work, ignore_errors=True)

main()
