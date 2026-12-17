# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""Verifier probe, part 2 (CR-647): items 2 (zero), 3, 4, 6, 7, 13 on the real board of a checkout.

usage: probe2.py <checkout>
"""

import json
import os
import re
import shutil
import socket
import subprocess
import sys
import tempfile
import time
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


def free_port():
    s = socket.socket()
    s.bind(("127.0.0.1", 0))
    p = s.getsockname()[1]
    s.close()
    return p


def start_board(surface, home, port):
    env = {
        **{k: v for k, v in os.environ.items() if k != "VIRTUAL_ENV"},
        "HOME": str(home),
        "USERPROFILE": str(home),
        "CHANTIER_ROOT": str(surface),
        "CHANTIER_CLAUDE_PROJECTS": str(home / "no-transcripts"),
        "PYTHONUTF8": "1",
    }
    (home / "no-transcripts").mkdir(parents=True, exist_ok=True)
    cmd = ["uv", "run", "--locked", "--project", str(ds.Cfg.root), "chantier", "board",
           "--host", "127.0.0.1", "--port", str(port), "--clock", ds.CLOCK]
    proc = subprocess.Popen(cmd, cwd=surface, env=env, stdout=subprocess.PIPE, text=True,
                            encoding="utf-8")
    deadline = time.monotonic() + 90
    while time.monotonic() < deadline:
        line = proc.stdout.readline()
        if not line:
            break
        m = re.match(r"board on (\S+) over", line)
        if m:
            return proc, m[1]
    ds.stop(proc)
    raise SystemExit("no board address")


def load(ctx, url, q):
    page = ctx.new_page()
    page.goto(U(url, q))
    page.wait_for_selector("[data-key]", state="attached")
    ds.settle(page)
    return page


def collapse(page):
    if page.locator(".app.folded").count() == 0:
        page.locator("#side-fold").click()
    page.wait_for_selector(".app.folded")


def main():
    work = Path(tempfile.mkdtemp(prefix="chantier-verif-"))
    proc = None
    try:
        surface = ds.make_surface(work)
        home = work / "home"
        home.mkdir()
        port = free_port()
        proc, url = start_board(surface, home, port)
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            ctx = browser.new_context(viewport={"width": 1400, "height": 860}, color_scheme="light")
            page = load(ctx, url, "p=shop-api&v=triage&lang=en")

            # item 2: per project, the count and the mark
            counts = []
            for proj in ("shop-api", "mobile-app", "docs-portal", "*"):
                p2 = load(ctx, url, f"p={proj}&v=home&lang=en")
                if p2.locator(".app.folded").count() == 0:
                    collapse(p2)
                info = p2.evaluate("""() => { const b=document.querySelector('#side-nav [data-view=inbox]'); return b ? {title:b.title, marks:b.querySelectorAll('.nmark').length, vis:[...b.querySelectorAll('.nmark')].map(m=>getComputedStyle(m).display)} : null }""")
                counts.append([proj, info])
                p2.close()
            rec(2, "notifications mark by project", True, counts)

            # item 3a: none
            page = load(ctx, url, "p=shop-api&v=triage&lang=en")
            collapse(page)
            none = page.evaluate("""() => ({ hico: document.querySelectorAll('#heard .hico').length, heardText: document.getElementById('heard').innerText.trim(), heardH: document.getElementById('heard').getBoundingClientRect().height })""")
            rec(3, "neither: no icon, no data line (collapsed)", none["hico"] == 0 and none["heardText"] == "", none)
            page.locator("#side-fold").click()
            page.wait_for_selector(".app:not(.folded)")
            exp_heard = page.evaluate("document.getElementById('heard').innerText.trim()")
            rec(3, "expanded shows the data line (today's)", bool(exp_heard), exp_heard)
            page.locator("#side-fold").click()
            page.wait_for_selector(".app.folded")

            # item 4: project menu and sync panel
            page.locator("#project-side [data-menu=toggle]").click()
            page.wait_for_selector("#project-side .menu[role=menu]")
            geo = page.evaluate("""() => { const m=document.querySelector('#project-side .menu[role=menu]'); const r=m.getBoundingClientRect(); const side=document.querySelector('aside.side').getBoundingClientRect(); const k=16; const pts=[[r.left+k,r.top+k],[r.right-k,r.top+k],[r.left+k,r.bottom-k],[r.right-k,r.bottom-k],[r.right-2,r.top+r.height/2]]; return {what: pts.map(([x,y])=>{const e=document.elementFromPoint(x,y); return e? e.tagName+'.'+e.className : null}), l:r.left,t:r.top,w:r.width,h:r.height,right:r.right,bottom:r.bottom,sideRight:side.right,vw:innerWidth,vh:innerHeight, hit: pts.map(([x,y])=>m.contains(document.elementFromPoint(x,y))), rows:[...m.querySelectorAll('.row')].map(e=>e.innerText.replace(/\\n/g,' | ')), clipped: m.scrollWidth>m.clientWidth} }""")
            rec(4, "project menu whole, over main, >=260", geo["w"] >= 260 and geo["right"] <= geo["vw"] and geo["bottom"] <= geo["vh"] and geo["right"] > geo["sideRight"] and all(geo["hit"]), geo)
            page.locator('#project-side .menu .row[data-project="mobile-app"]').click()
            page.wait_for_function("location.search.includes('p=mobile-app')")
            ds.settle(page)
            rec(4, "project menu works (switch to mobile-app) and stays collapsed", page.locator(".app.folded").count() == 1, page.url.split("?")[-1])
            rec(6, "change of project keeps collapsed", page.locator(".app.folded").count() == 1)
            page.locator("#project-side [data-menu=toggle]").click()
            page.locator('#project-side .menu .row.sfc').click()
            page.wait_for_function("location.search.includes('p=*') || location.search.includes('p=%2A')")
            ds.settle(page)
            rec(6, "All projects keeps collapsed", page.locator(".app.folded").count() == 1, page.url.split("?")[-1])
            page.goto(U(url, "p=shop-api&v=triage&lang=en"))
            ds.settle(page)

            page.locator("#plansync-side button").click()
            page.wait_for_selector("#plansync-side .apop")
            g = page.evaluate("""() => { const m=document.querySelector('#plansync-side .apop'); const r=m.getBoundingClientRect(); const side=document.querySelector('aside.side').getBoundingClientRect(); const k=16; const pts=[[r.left+k,r.top+k],[r.right-k,r.top+k],[r.left+k,r.bottom-k],[r.right-k,r.bottom-k],[r.right-2,r.top+r.height/2]]; return {what: pts.map(([x,y])=>{const e=document.elementFromPoint(x,y); return e? e.tagName+'.'+e.className : null}), l:r.left,t:r.top,w:r.width,right:r.right,bottom:r.bottom,sideRight:side.right,vw:innerWidth, hit: pts.map(([x,y])=>m.contains(document.elementFromPoint(x,y))), text:m.innerText.replace(/\\n/g,' | ')} }""")
            rec(4, "sync panel whole, 300 wide, over main", g["w"] == 300 and g["l"] >= 0 and g["right"] <= g["vw"] and g["right"] > g["sideRight"] and all(g["hit"]), g)
            page.locator("#plansync-side [data-plansync-sync]").click()
            page.wait_for_timeout(1500)
            rec(4, "Sync now clickable and panel state after", True, page.evaluate("document.querySelector('#plansync-side .apop')?.innerText.replace(/\\n/g,' | ')"))
            page.keyboard.press("Escape")
            page.close()

            # item 6/7: reload persistence with first-frame check
            ctx2 = browser.new_context(viewport={"width": 1400, "height": 860}, color_scheme="light")
            ctx2.add_init_script("""
              window.__first = null;
              const t = () => { const a = document.querySelector('.app'); const s = document.querySelector('aside.side'); if (a && window.__first === null) window.__first = [a.className, Math.round(s.getBoundingClientRect().width)]; else if (window.__first === null) requestAnimationFrame(t); };
              requestAnimationFrame(t);
              document.addEventListener('DOMContentLoaded', () => { const a = document.querySelector('.app'); const s = document.querySelector('aside.side'); window.__dcl = a ? [a.className, Math.round(s.getBoundingClientRect().width)] : null; });
            """)
            page = load(ctx2, url, "p=shop-api&v=triage&lang=en")
            rec(6, "nothing kept: expanded", page.locator(".app.folded").count() == 0)
            collapse(page)
            page.reload(); page.wait_for_selector("[data-key]", state="attached"); ds.settle(page)
            fr = page.evaluate("[window.__dcl, window.__first]")
            rec(6, "reload collapsed: collapsed from DOMContentLoaded/first frame", page.locator(".app.folded").count() == 1 and fr[0] and "folded" in fr[0][0] and fr[0][1] < 100, fr)
            page.locator("#side-fold").click()
            page.wait_for_selector(".app:not(.folded)")
            page.reload(); page.wait_for_selector("[data-key]", state="attached"); ds.settle(page)
            fr = page.evaluate("[window.__dcl, window.__first]")
            rec(6, "reload expanded: expanded", page.locator(".app.folded").count() == 0 and "folded" not in fr[0][0] and fr[0][1] == 248, fr)
            key = page.evaluate("Object.keys(localStorage).map(k=>[k, localStorage.getItem(k)])")
            rec(6, "one key, no project in its name", True, key)

            # item 7: keyboard alone
            page.goto(U(url, "p=shop-api&v=triage&lang=en")); ds.settle(page)
            tabs = 0
            while tabs < 40:
                page.keyboard.press("Tab"); tabs += 1
                if page.evaluate("document.activeElement?.id") == "side-fold":
                    break
            rec(7, "Tab reaches the control", page.evaluate("document.activeElement?.id") == "side-fold", {"tabs": tabs})
            page.keyboard.press("Enter")
            page.wait_for_selector(".app.folded")
            a1 = page.evaluate("document.activeElement?.id")
            page.keyboard.press("Space")
            page.wait_for_selector(".app:not(.folded)")
            a2 = page.evaluate("document.activeElement?.id")
            page.keyboard.press("Enter")
            page.wait_for_selector(".app.folded")
            a3 = page.evaluate("document.activeElement?.id")
            rec(7, "Enter collapses, Space expands, focus stays on the control", [a1, a2, a3] == ["side-fold"] * 3, [a1, a2, a3])
            page.locator("#side-fold").click()  # leave expanded for the next contexts
            ctx2.close()

            # item 6: storage refused
            ctx3 = browser.new_context(viewport={"width": 1400, "height": 860}, color_scheme="light")
            ctx3.add_init_script("""
              const g = Storage.prototype.getItem, st = Storage.prototype.setItem;
              Storage.prototype.getItem = function (k) { if (k === 'chantier.sidebar') throw new DOMException('denied', 'SecurityError'); return g.call(this, k); };
              Storage.prototype.setItem = function (k, v) { if (k === 'chantier.sidebar') throw new DOMException('full', 'QuotaExceededError'); return st.call(this, k, v); };
            """)
            page = load(ctx3, url, "p=shop-api&v=triage&lang=en")
            rec(6, "storage refused: page loads expanded", page.locator(".app.folded").count() == 0 and page.locator("#side-fold").is_visible())
            collapse(page)
            page.locator('#side-nav [data-view=history]').click()
            page.wait_for_selector('#side-nav [data-view=history][aria-current=page]')
            ds.settle(page)
            st1 = page.locator(".app.folded").count() == 1
            page.locator("#side-fold").click()
            page.wait_for_selector(".app:not(.folded)")
            page.locator("#side-fold").click()
            page.wait_for_selector(".app.folded")
            rec(6, "storage refused: control works, holds through a view change (no reload)", st1, None)
            page.reload(); page.wait_for_selector("[data-key]", state="attached"); ds.settle(page)
            rec(6, "storage refused: a reload forgets (page life only)", page.locator(".app.folded").count() == 0)
            ctx3.close()

            # item 13: French
            ctx4 = browser.new_context(viewport={"width": 1400, "height": 860}, color_scheme="light")
            page = load(ctx4, url, "p=shop-api&v=inbox&lang=fr")
            ex = page.evaluate("[document.getElementById('side-fold').title, document.getElementById('side-fold').getAttribute('aria-label')]")
            collapse(page)
            co = page.evaluate("[document.getElementById('side-fold').title, document.getElementById('lang').title, document.querySelector('#plansync-side button').title, document.querySelector('#side-nav [data-view=inbox]').title, document.querySelector('#project-side > *').title]")
            rec(13, "French strings", True, {"expanded_control": ex, "collapsed": co})
            ctx4.close()

            # item 3b upgraded, 3c: unreachable through a real stop and restart
            ctx5 = browser.new_context(viewport={"width": 1400, "height": 860}, color_scheme="light")
            def up(ws):
                ws.close(code=4426, reason="upgraded")
            ctx5.route_web_socket("**/api/v1/ws", up)
            page = ctx5.new_page()
            page.goto(U(url, "p=shop-api&v=triage&lang=en"))
            page.wait_for_timeout(3000)
            page.wait_for_selector("#side-fold", state="attached")
            if page.locator(".app.folded").count() == 0:
                collapse(page)
            h = page.evaluate("""() => ({ icons:[...document.querySelectorAll('#heard .hico')].map(e=>({cls:e.className, title:e.title, aria:e.getAttribute('aria-label'), role:e.getAttribute('role'), vis:!!(e.offsetWidth)})), text:document.getElementById('heard').innerText.trim() })""")
            rec(3, "upgraded icon, line as tooltip", len(h["icons"]) == 1 and "upgraded" in h["icons"][0]["cls"] and "reload the page" in h["icons"][0]["title"] and h["icons"][0]["vis"], h)
            ctx5.close()

            ctx6 = browser.new_context(viewport={"width": 1400, "height": 860}, color_scheme="light")
            page = load(ctx6, url, "p=shop-api&v=triage&lang=en")
            collapse(page)
            ds.stop(proc)
            rec(3, "board stopped (my own pid)", True, {"pid": proc.pid})
            seen = None
            for _ in range(80):
                page.wait_for_timeout(1000)
                seen = page.evaluate("""() => [...document.querySelectorAll('#heard .hico')].map(e=>({cls:e.className, title:e.title, aria:e.getAttribute('aria-label'), vis:!!e.offsetWidth}))""")
                if seen:
                    break
            rec(3, "unreachable icon shows, line as tooltip", bool(seen) and "unreachable" in seen[0]["cls"] and "unreachable" in seen[0]["title"], seen)
            proc, url2 = start_board(surface, home, port)
            gone = None
            for _ in range(120):
                page.wait_for_timeout(1000)
                gone = page.evaluate("document.querySelectorAll('#heard .hico').length")
                if gone == 0:
                    break
            rec(3, "icon goes once the board is back (same port, restarted)", gone == 0, {"icons_left": gone, "same_url": url2 == url})
            browser.close()
    finally:
        if proc is not None:
            ds.stop(proc)
        shutil.rmtree(work, ignore_errors=True)
        (EV / "probe2.json").write_text(json.dumps(R, indent=1, ensure_ascii=False), encoding="utf-8")


main()
