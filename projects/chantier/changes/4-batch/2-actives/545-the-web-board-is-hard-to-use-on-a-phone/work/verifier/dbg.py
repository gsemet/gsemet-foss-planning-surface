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
        ctx.close()
        ctx = br.new_context(viewport={"width": 1400, "height": 860}, locale="en-US", timezone_id="UTC", device_scale_factor=1, reduced_motion="reduce")
        ctx.clock.set_fixed_time(d.CLOCK)
        ctx.route_web_socket("**/api/v1/ws", d.fix_board_socket)
        ctx.route("**/api/v1/call/board.get", d.fix_board_call)
        page = ctx.new_page()
        d.goto(page, url, "triage", "shop-api")
        page.wait_for_timeout(1000)
        print("VIEW", page.evaluate("() => ['.main','.tri','.app','.bnav','#view'].map((s) => [s, !!document.querySelector(s)])"))
        print("URL", page.url[:60])
        br.close()
finally:
    d.stop(proc); shutil.rmtree(work, ignore_errors=True)
