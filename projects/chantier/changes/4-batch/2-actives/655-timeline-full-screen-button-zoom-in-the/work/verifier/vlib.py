# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""Verifier helper: serve the demo from a checkout (argv[1]), run a scenario function, stop the board."""
import json, shutil, sys, tempfile
from pathlib import Path


def serve(root, scenario):
    root = Path(root).resolve()
    sys.path.insert(0, str(root / "scripts"))
    import docs_screenshots as ds
    from playwright.sync_api import sync_playwright
    ds.Cfg.root = root
    ds.Cfg.demo = root / "docs" / "demo"
    ds.Cfg.write = False
    work = Path(tempfile.mkdtemp(prefix="chantier-vproof-"))
    proc = None
    try:
        ds.set_scrub(work)
        surface = ds.make_surface(work)
        home = work / "home"
        home.mkdir()
        proc, url = ds.start_board(surface, home)
        with sync_playwright() as pw:
            b = pw.chromium.launch()
            scenario(ds, b, url)
            b.close()
    finally:
        if proc:
            ds.stop(proc)
        shutil.rmtree(work, ignore_errors=True)


def ctx(ds, b, w, h, clock=True):
    phone = w < 500
    c = b.new_context(viewport={"width": w, "height": h}, is_mobile=phone, has_touch=phone,
                      locale="en-US", timezone_id="UTC", color_scheme="light", device_scale_factor=1,
                      reduced_motion="reduce")
    if clock:
        c.clock.set_fixed_time("2026-06-18T10:30:00Z")
    c.route_web_socket("**/api/v1/ws", ds.fix_board_socket)
    c.route("**/api/v1/call/board.get", ds.fix_board_call)
    return c
