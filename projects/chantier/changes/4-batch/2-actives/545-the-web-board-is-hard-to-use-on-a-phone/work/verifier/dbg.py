# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
import sys, shutil, tempfile
from pathlib import Path
MODE4 = sys.argv[1]
sys.argv = ["x", "after", "phone", "runs/dbg"] + [MODE4]
src = open("vprobe.py", encoding="utf-8").read().replace("\nmain()\n", "\n")
ns = {"__name__": "vp", "__file__": "vprobe.py"}
exec(compile(src, "vprobe.py", "exec"), ns)
d = ns["d"]; sync_playwright = ns["sync_playwright"]
work = Path(tempfile.mkdtemp(prefix="chantier-vdbg-"))
surface = d.make_surface(work); (work / "home").mkdir()
proc, url = d.start_board(surface, work / "home")
try:
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        ctx = br.new_context(viewport={"width": 375, "height": 812}, locale="en-US", timezone_id="UTC", is_mobile=True, has_touch=True, device_scale_factor=1, reduced_motion="reduce")
        ctx.clock.set_fixed_time(d.CLOCK)
        ctx.route_web_socket("**/api/v1/ws", d.fix_board_socket)
        ctx.route("**/api/v1/call/board.get", d.fix_board_call)
        page = ctx.new_page(); cdp = ctx.new_cdp_session(page)
        d.goto(page, url, "triage", "shop-api")
        tp = ns["touch_scroll"]; tap = ns["tap_el"]
        def folded(): return page.evaluate("() => localStorage.getItem('chantier.triageFolded')")
        mode = sys.argv[4]
        if mode == "swipe":
            tp(page, cdp, 340, 297, dx=304)
        else:
            page.evaluate("() => { document.querySelector('.tri').scrollLeft = 289; }")
        page.wait_for_timeout(800)
        if mode != "noscroll":
            page.evaluate("() => { document.querySelectorAll('.tri > .column')[1].querySelector(':scope > .column-body').scrollTop = 120; }")
            page.wait_for_timeout(300)
        page.screenshot(path="runs/dbg/x.png", animations="disabled", caret="hide")
        page.wait_for_timeout(1500)
        tap(page, cdp, '.column-head[data-fold="P1"]')
        page.wait_for_timeout(500)
        print(mode, "folded:", repr(folded()))
        br.close()
finally:
    d.stop(proc); shutil.rmtree(work, ignore_errors=True)
