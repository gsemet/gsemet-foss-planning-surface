# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""Verifier probe for CR-631: usage `probe.py <checkout> <out> <tag>`; reuses scripts/docs_screenshots.py."""
import importlib.util, json, shutil, sys, tempfile
from pathlib import Path

checkout, out, tag = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), sys.argv[3]
spec = importlib.util.spec_from_file_location("ds", checkout / "scripts" / "docs_screenshots.py")
ds = importlib.util.module_from_spec(spec); spec.loader.exec_module(ds)
ds.Cfg.root = checkout; ds.Cfg.demo = checkout / "docs" / "demo"
from playwright.sync_api import sync_playwright

def ctx_for(browser, w, h, touch):
    c = browser.new_context(viewport={"width": w, "height": h}, locale="en-US", timezone_id="UTC",
        color_scheme="light", reduced_motion="reduce", device_scale_factor=1, is_mobile=touch, has_touch=touch)
    c.clock.set_fixed_time(ds.CLOCK)
    c.route_web_socket("**/api/v1/ws", ds.fix_board_socket)
    c.route("**/api/v1/call/board.get", ds.fix_board_call)
    return c

def info(page):
    return page.evaluate("""() => {
      const q = (s) => document.querySelector(s);
      const vis = (el) => !!el && el.getClientRects().length > 0 && getComputedStyle(el).visibility !== 'hidden';
      const pb = q('.phonebar'), lp = q('#lang-phone'), l = q('#lang');
      return {lang_attr: document.documentElement.lang,
        sidebar_btn: l ? {visible: vis(l), text: l.textContent.trim()} : null,
        phone_btn: lp ? {visible: vis(lp), text: lp.textContent.trim(), last_child_of_phonebar: pb ? pb.lastElementChild === lp : null,
            rect: lp.getBoundingClientRect().toJSON(), phonebar_rect: pb.getBoundingClientRect().toJSON()} : null,
        bnav_children: document.querySelectorAll('.bnav > *').length,
        h1: (q('#title')||{}).textContent};
    }""")

work = Path(tempfile.mkdtemp(prefix="chantier-v631-"))
proc = None
res = {}
try:
    surface = ds.make_surface(work); home = work / "home"; home.mkdir()
    proc, url = ds.start_board(surface, home)
    base = url.split("#", 1)[0]; sep = "&" if "?" in base else "?"
    out.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        try:
            # phone, 390 touch
            c = ctx_for(b, 390, 844, True); p = c.new_page()
            def go(q):
                p.goto(f"{base}{sep}p=shop-api&v=home{q}"); p.wait_for_selector("[data-key]", state="attached"); ds.settle(p)
            go("&lang=en"); res["phone_en"] = info(p)
            p.screenshot(path=str(out / f"phone-en-{tag}.png"), animations="disabled", caret="hide")
            if p.query_selector("#lang-phone"):
                p.tap("#lang-phone"); ds.settle(p); res["phone_after_tap_1"] = info(p)
                p.screenshot(path=str(out / f"phone-fr-{tag}.png"), animations="disabled", caret="hide")
                p.tap("#lang-phone"); ds.settle(p); res["phone_after_tap_2"] = info(p)
            else:
                go("&lang=fr"); res["phone_fr_by_query"] = info(p)
                p.screenshot(path=str(out / f"phone-fr-{tag}.png"), animations="disabled", caret="hide")
            go("&lang=fr"); res["phone_query_fr"] = info(p)
            go(""); res["phone_no_query_after_choice"] = info(p)
            c.close()
            # desktop 1280
            c = ctx_for(b, 1280, 800, False); p = c.new_page()
            p.goto(f"{base}{sep}p=shop-api&v=home&lang=en"); p.wait_for_selector("[data-key]", state="attached"); ds.settle(p)
            res["desktop"] = info(p)
            c.close()
        finally:
            b.close()
finally:
    if proc is not None: ds.stop(proc)
    shutil.rmtree(work, ignore_errors=True)
print(json.dumps(res, indent=1))
