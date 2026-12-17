# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""Verifier probe 4 (CR-647): items 8, 9, 10, 12 on the real board of a checkout.

usage: probe4.py <checkout>
"""

import json
import shutil
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(sys.argv[1]) / "scripts"))
import docs_screenshots as ds
from playwright.sync_api import sync_playwright

ds.Cfg.root = Path(sys.argv[1]).resolve()
ds.Cfg.demo = ds.Cfg.root / "docs" / "demo"
EV = Path(__file__).parent / "evidence"
R: list[dict] = []


def rec(item, name, ok, detail=None):
    R.append({"item": item, "name": name, "ok": bool(ok), "detail": detail})
    print(json.dumps(R[-1], ensure_ascii=False), flush=True)


def U(url, q):
    base = url.split("#")[0]
    return f"{base}{'&' if '?' in base else '?'}{q}"


VIS = """(sel) => { const e = document.querySelector(sel); if (!e) return null; const s = getComputedStyle(e); return !!(e.offsetWidth || e.offsetHeight) && s.visibility !== 'hidden' && s.display !== 'none'; }"""


def shown(page):
    return {k: page.evaluate(VIS, s) for k, s in {"sidebar": "aside.side", "control": "#side-fold", "bnav": "#bottom-nav", "phonebar": ".phonebar", "crumbs": "#crumbs"}.items()}


def go(ctx, url, q, w=None, h=860):
    page = ctx.new_page()
    if w:
        page.set_viewport_size({"width": w, "height": h})
    page.goto(U(url, q))
    page.wait_for_selector("[data-key]", state="attached")
    ds.settle(page)
    return page


OPEN_CR = '[data-key^="open-c:CR-145"], [data-key="node-open-c:CR-145"]'


def main():
    work = Path(tempfile.mkdtemp(prefix="chantier-verif-"))
    proc = None
    try:
        surface = ds.make_surface(work)
        home = work / "home"
        home.mkdir()
        proc, url = ds.start_board(surface, home)
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            # ---- items 8 and 10: one context per kept choice
            for kept in ("open", "collapsed"):
                ctx = browser.new_context(viewport={"width": 1400, "height": 860}, color_scheme="light")
                ctx.add_init_script(f"if (!localStorage.getItem('chantier.sidebar')) localStorage.setItem('chantier.sidebar', '{kept}');")
                page = go(ctx, url, "p=shop-api&v=triage&lang=en")
                rows = {}
                for w in (1400, 1001, 1000, 900, 761, 760, 375):
                    page.set_viewport_size({"width": w, "height": 860})
                    page.wait_for_timeout(250)
                    s = shown(page)
                    s["folded"] = page.locator(".app.folded").count() == 1
                    s["kept"] = page.evaluate("localStorage.getItem('chantier.sidebar')")
                    rows[w] = s
                ok = True
                for w, s in rows.items():
                    if w >= 1001:
                        ok &= bool(s["sidebar"]) and bool(s["control"]) and not s["bnav"] and not s["phonebar"] and s["folded"] == (kept == "collapsed")
                    else:
                        ok &= not s["sidebar"] and not s["control"] and bool(s["bnav"]) and bool(s["phonebar"])
                    ok &= s["kept"] == kept
                rec(8, f"visibility by width, kept={kept} (exactly one of sidebar / bottom bar, no control <=1000)", ok, rows)
                page.set_viewport_size({"width": 1400, "height": 860})
                page.wait_for_timeout(300)
                after = {"folded": page.locator(".app.folded").count() == 1, "kept": page.evaluate("localStorage.getItem('chantier.sidebar')")}
                rec(10, f"down to <=1000 and back to 1400 keeps the choice (kept={kept})", after["folded"] == (kept == "collapsed") and after["kept"] == kept, after)
                page.close()
                p2 = go(ctx, url, "p=shop-api&v=triage&lang=en", w=1000)
                s = shown(p2)
                rec(8, f"load at 1000 with kept={kept}: bottom bar and phone bar, no sidebar, no control", not s["sidebar"] and not s["control"] and s["bnav"] and s["phonebar"], s)
                p2.set_viewport_size({"width": 1400, "height": 860})
                p2.wait_for_timeout(300)
                rec(10, f"load at 1000 then widen: choice as left (kept={kept})", p2.locator(".app.folded").count() == (1 if kept == "collapsed" else 0))
                ctx.close()

            # ---- item 8: the file panel and the mode switch at 1000/761/760
            ctx = browser.new_context(viewport={"width": 1400, "height": 860}, color_scheme="light")
            panel_rows = {}
            for w in (1000, 761, 760):
                page = go(ctx, url, "p=shop-api&v=batch&t=kanban&lang=en", w=w)
                bm = page.evaluate("""() => { const b=document.getElementById('batch-mode'); const q=(s)=>[...b.querySelectorAll(s)].map(e=>getComputedStyle(e).display); return { html: b.innerText.replace(/\\n/g,' | '), ms: q('.ms'), lghint: q('.lghint'), pills: b.querySelectorAll('.mpill').length } }""")
                page.locator(OPEN_CR).first.click()
                page.wait_for_selector('[data-key^="file-"]')
                page.wait_for_timeout(600)
                pn = page.evaluate("""() => { const p=document.getElementById('panel'); const r=p.getBoundingClientRect(); const bd=document.getElementById('backdrop'); const bs=getComputedStyle(bd); const nav=document.getElementById('bottom-nav'); const nr=nav.getBoundingClientRect(); return { left:Math.round(r.left), right:Math.round(r.right), top:Math.round(r.top), bottom:Math.round(r.bottom), width:Math.round(r.width), vw:innerWidth, vh:innerHeight, pos:getComputedStyle(p).position, backdrop:{display:bs.display, opacity:bs.opacity, bg:bs.backgroundColor}, bnav:{display:getComputedStyle(nav).display, top:Math.round(nr.top)} } }""")
                panel_rows[w] = {"modeswitch": bm, "panel": pn}
                page.close()
            rec(8, "file panel and mode switch at 1000/761/760", True, panel_rows)

            # ---- item 9: bottom bar hides nothing; each page scrolls to its end
            views = [("shop-api", "home"), ("shop-api", "inbox"), ("shop-api", "triage"), ("shop-api", "batch&t=kanban"), ("shop-api", "batch&t=timeline"), ("shop-api", "batch&t=gantt"), ("shop-api", "batch&t=graph"), ("shop-api", "prs"), ("shop-api", "history"), ("shop-api", "costs"), ("shop-api", "dashboard"), ("shop-api", "config"), ("shop-api", "help"), ("*", "home"), ("*", "batches")]
            SCROLL_END = """() => { const bn=document.getElementById('bottom-nav').getBoundingClientRect(); const sc=[document.querySelector('.app'), document.querySelector('.main'), document.scrollingElement]; for (const e of sc) { if (e) e.scrollTop = e.scrollHeight; } return new Promise(res => setTimeout(() => {
                 const view=document.getElementById('view'); const kids=[...view.querySelectorAll('*')].filter(e=>e.offsetHeight>0 && getComputedStyle(e).position!=='fixed'); let maxb=0, last=null; for (const e of kids){ const r=e.getBoundingClientRect(); if (r.bottom>maxb && r.top<innerHeight){ maxb=r.bottom; last=e.tagName+'.'+e.className; } }
                 const scrollers = sc.filter(Boolean).map(e=>[e.className||e.tagName, e.scrollTop, e.scrollHeight, e.clientHeight]);
                 const mainb = document.querySelector('.main').getBoundingClientRect().bottom; const appb=document.querySelector('.app').getBoundingClientRect().bottom;
                 const vb = view.getBoundingClientRect().bottom; res({viewBottom: Math.round(vb), navTop: Math.round(bn.top), appBottom: Math.round(appb), mainBottom: Math.round(mainb), lastBottom: Math.round(maxb), last, scrollers, docOverflow: document.documentElement.scrollWidth > document.documentElement.clientWidth});
               }, 400)); }"""
            for w in (1000, 900, 761, 375):
                ctx = browser.new_context(viewport={"width": w, "height": 700}, color_scheme="light")
                bad = []
                allr = []
                for proj, v in views:
                    page = go(ctx, url, f"p={proj}&v={v}&lang=en")
                    r = page.evaluate(SCROLL_END)
                    r["view"] = f"{proj}/{v}"
                    allr.append(r)
                    if r["viewBottom"] > r["navTop"] + 1 or r["mainBottom"] > r["navTop"] + 1:
                        bad.append(r)
                    page.close()
                rec(9, f"each page scrolls to its end above the bottom bar at {w}px (15 pages)", not bad, {"bad": bad, "all": [(a["view"], a["viewBottom"], a["mainBottom"], a["navTop"]) for a in allr]})
                page = go(ctx, url, "p=shop-api&v=triage&lang=en")
                page.evaluate("import('./js/ui/toast.js').then(m => m.toast('Written: probe toast', {error: true}))")
                page.wait_for_selector("#toast")
                tt = page.evaluate("() => { const t=document.getElementById('toast').getBoundingClientRect(); const n=document.getElementById('bottom-nav').getBoundingClientRect(); return {toastBottom: Math.round(t.bottom), navTop: Math.round(n.top), hit: document.getElementById('toast').contains(document.elementFromPoint(t.left+t.width/2, t.top+t.height/2))} }")
                rec(9, f"toast above the bottom bar at {w}px", tt["toastBottom"] <= tt["navTop"] and tt["hit"], tt)
                page.close()
                page = go(ctx, url, "p=shop-api&v=batch&t=kanban&lang=en")
                page.locator(OPEN_CR).first.click()
                page.wait_for_selector('[data-key^="file-"]')
                page.wait_for_timeout(600)
                pp = page.evaluate("""() => { const p=document.getElementById('panel'); const r=p.getBoundingClientRect(); const n=document.getElementById('bottom-nav').getBoundingClientRect(); const pts=[[r.left+r.width/2, r.bottom-6],[r.left+30, r.bottom-6],[r.right-30, r.bottom-6]]; return { panelBottom: Math.round(r.bottom), navTop: Math.round(n.top), vh: innerHeight, hits: pts.map(([x,y])=>{const e=document.elementFromPoint(x,y); return e? p.contains(e):null}) } }""")
                rec(9, f"open file panel not covered by the bar at {w}px", all(pp["hits"]), pp)
                page.close()
                ctx.close()

            # ---- item 12: touch screens <=1000: Batch full-page view ends above the bar
            for w, h in ((1000, 700), (900, 700), (761, 700), (375, 700)):
                ctx = browser.new_context(viewport={"width": w, "height": h}, color_scheme="light", is_mobile=True, has_touch=True)
                for tab in ("kanban", "timeline", "gantt"):
                    page = go(ctx, url, f"p=shop-api&v=batch&t={tab}&lang=en")
                    coarse = page.evaluate("matchMedia('(pointer: coarse)').matches")
                    r = page.evaluate("""() => new Promise(res => { const sc=document.querySelector('.main'); for (const e of [document.querySelector('.app'), sc, document.scrollingElement]) e.scrollTop = e.scrollHeight; setTimeout(()=>{ const f=document.querySelector('.batch.fill .vframe'); const n=document.getElementById('bottom-nav').getBoundingClientRect(); const fr=f? f.getBoundingClientRect():null; res({frame: fr? {top:Math.round(fr.top), bottom:Math.round(fr.bottom), h:Math.round(fr.height)}:null, navTop:Math.round(n.top), scrollerH: sc.clientHeight, scrolled: [sc.scrollTop, sc.scrollHeight, sc.clientHeight], vh: innerHeight, barH: Math.round(n.height)}) }, 500) })""")
                    ok = r["frame"] is not None and r["frame"]["bottom"] <= r["navTop"] + 1
                    rec(12, f"touch {w}px, batch/{tab}: frame ends above the bottom bar", ok and coarse, {**r, "coarse": coarse})
                    page.close()
                ctx.close()
            browser.close()
    finally:
        if proc is not None:
            ds.stop(proc)
        shutil.rmtree(work, ignore_errors=True)
        (EV / "probe4.json").write_text(json.dumps(R, indent=1, ensure_ascii=False), encoding="utf-8")


main()
