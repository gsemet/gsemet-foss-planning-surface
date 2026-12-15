# usage: shots.py <checkout> <outdir>   (uses the head's docs_screenshots helpers on the given checkout)
import sys, tempfile, shutil, importlib.util
from pathlib import Path
head = Path(sys.argv[3]).resolve(); checkout = Path(sys.argv[1]).resolve(); out = Path(sys.argv[2]).resolve()
spec = importlib.util.spec_from_file_location("ds", head / "scripts" / "docs_screenshots.py")
ds = importlib.util.module_from_spec(spec); spec.loader.exec_module(ds)
ds.Cfg.root = checkout; ds.Cfg.demo = checkout / "docs" / "demo"; ds.Cfg.out = out
from playwright.sync_api import sync_playwright
PAGES = [
 ("spending-all", "*", "dashboard&dt=spending"), ("spending-shop-api", "shop-api", "dashboard&dt=spending"),
 ("history", "shop-api", "history"), ("history-all", "*", "history"), ("home", "*", "home"), ("project", "shop-api", "home"),
 ("inbox", "shop-api", "inbox"), ("inbox-all", "*", "inbox"), ("costs", "mobile-app", "costs"), ("help", "shop-api", "help"),
 ("prs", "shop-api", "prs"), ("batch", "shop-api", "batch"), ("triage", "shop-api", "triage"),
]
work = Path(tempfile.mkdtemp(prefix="v635s-")); proc = None
try:
    surface = ds.make_surface(work); home = work / "home"; home.mkdir()
    proc, url = ds.start_board(surface, home)
    out.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        for size, vp in ds.SIZES.items():
            ctx = b.new_context(viewport=vp, locale="en-US", timezone_id="UTC", color_scheme="light", reduced_motion="reduce", device_scale_factor=1, is_mobile=size=="phone", has_touch=size=="phone")
            ctx.clock.set_fixed_time("2026-06-18T10:30:00Z")
            ctx.route_web_socket("**/api/v1/ws", ds.fix_board_socket)
            ctx.route("**/api/v1/call/board.get", ds.fix_board_call)
            page = ctx.new_page()
            for name, proj, view in PAGES:
                try:
                    ds.goto(page, url, view, proj)
                    if view == "inbox":
                        page.wait_for_selector(".inbox")
                        page.set_viewport_size({"width": vp["width"], "height": 1700}); ds.settle(page)
                    if "spending" in name:
                        page.get_by_text("Most expensive CRs").first.scroll_into_view_if_needed(); page.evaluate("window.scrollBy(0,-20)"); page.wait_for_timeout(300)
                    page.screenshot(path=str(out / f"{name}-{size}.png"), animations="disabled", caret="hide")
                    if view == "inbox": page.set_viewport_size(vp)
                    print("wrote", name, size)
                except Exception as e:
                    print("FAIL", name, size, str(e)[:80])
            ctx.close()
        b.close()
finally:
    if proc is not None: ds.stop(proc)
    shutil.rmtree(work, ignore_errors=True)
