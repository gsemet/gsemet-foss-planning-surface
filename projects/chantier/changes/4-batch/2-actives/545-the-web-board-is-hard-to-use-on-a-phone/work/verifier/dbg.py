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
        d.goto(page, url, "triage", "shop-api")
        page.evaluate("() => { document.querySelector('.tri').scrollLeft = 289; }")
        page.wait_for_timeout(400)
        print(page.evaluate("""() => { const h = document.querySelector('[data-fold="P1"]'); const b = h.getBoundingClientRect(); const x = b.left + b.width/2, y = b.top + b.height/2;
          const e = document.elementFromPoint(x, y); return { x, y, hit: e.outerHTML.slice(0,200), tri: document.querySelector('.tri').scrollLeft }; }"""))
        x, y = page.evaluate("() => { const b = document.querySelector('[data-fold=\"P1\"]').getBoundingClientRect(); return [b.left + b.width/2, b.top + b.height/2]; }")
        cdp.send("Input.dispatchTouchEvent", {"type": "touchStart", "touchPoints": [{"x": x, "y": y}]})
        page.wait_for_timeout(60)
        cdp.send("Input.dispatchTouchEvent", {"type": "touchEnd", "touchPoints": []})
        page.wait_for_timeout(500)
        print("after cdp tap", page.evaluate("() => localStorage.getItem('chantier.triageFolded')"))
        page.touchscreen.tap(x, y)
        page.wait_for_timeout(500)
        print("after pw tap", page.evaluate("() => localStorage.getItem('chantier.triageFolded')"))
        page.mouse.click(x, y)
        page.wait_for_timeout(500)
        print("after mouse click", page.evaluate("() => localStorage.getItem('chantier.triageFolded')"))
        br.close()
finally:
    d.stop(proc); shutil.rmtree(work, ignore_errors=True)
