# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
import sys, shutil, tempfile
from pathlib import Path
sys.argv = ["x", "after", "phone", "runs/dbg"]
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
        d.goto(page, url, "dashboard", "*")
        def swipe(x0,y0,x1,y1,steps=12):
            cdp.send("Input.dispatchTouchEvent",{"type":"touchStart","touchPoints":[{"x":x0,"y":y0}]})
            for i in range(1,steps+1):
                cdp.send("Input.dispatchTouchEvent",{"type":"touchMove","touchPoints":[{"x":x0+(x1-x0)*i/steps,"y":y0+(y1-y0)*i/steps}]})
                page.wait_for_timeout(16)
            cdp.send("Input.dispatchTouchEvent",{"type":"touchEnd","touchPoints":[]})
            page.wait_for_timeout(600)
        swipe(187,600,187,200)
        print("dispatchTouchEvent", page.evaluate("() => document.querySelector('.main').scrollTop"))
        swipe(187,600,187,200)
        print("again", page.evaluate("() => document.querySelector('.main').scrollTop"))
        br.close()
finally:
    d.stop(proc); shutil.rmtree(work, ignore_errors=True)
