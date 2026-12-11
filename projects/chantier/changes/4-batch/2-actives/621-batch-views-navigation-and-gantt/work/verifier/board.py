"""Start the demo board of one checkout (clock fixed), through scripts/docs_screenshots.py's own
helpers, and open Chromium pages on it. Used by the Verifier's probes of CR-621."""

import contextlib
import importlib.util
import shutil
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True
WT = Path("C:/Users/gaeta/Projets/chantier.worktrees/batch-35-CR-621")
BASE = Path("C:/Users/gaeta/Projets/chantier.worktrees/batch-35-CR-621-verifier-base")

spec = importlib.util.spec_from_file_location("ds", WT / "scripts" / "docs_screenshots.py")
ds = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ds)

PC = (1400, 860)
MID = (1000, 800)
PHONE = (375, 812)


@contextlib.contextmanager
def board(checkout=WT):
    ds.Cfg.root = checkout
    ds.Cfg.demo = checkout / "docs" / "demo"
    work = Path(tempfile.mkdtemp(prefix="chantier-docs-"))
    proc = None
    try:
        surface = ds.make_surface(work)
        home = work / "home"
        home.mkdir()
        proc, url = ds.start_board(surface, home)
        yield url, surface
    finally:
        if proc is not None:
            ds.stop(proc)
            print("board stopped, pid", proc.pid, "exit", proc.returncode)
        shutil.rmtree(work, ignore_errors=True)


def context(browser, size, **extra):
    phone = size == PHONE
    ctx = browser.new_context(
        viewport={"width": size[0], "height": size[1]},
        locale="en-US",
        timezone_id="UTC",
        color_scheme="light",
        reduced_motion="reduce",
        device_scale_factor=1,
        is_mobile=phone,
        has_touch=phone,
        **extra,
    )
    ctx.clock.set_fixed_time(ds.CLOCK)
    ctx.route_web_socket("**/api/v1/ws", ds.fix_board_socket)
    ctx.route("**/api/v1/call/board.get", ds.fix_board_call)
    return ctx


SEL = {
    "timeline": '[data-scroll="timeline"]',
    "gantt": '.gscroll[data-scroll="gantt"]',
    "kanban": ".bkanban .board",
}
READY = {
    "timeline": ".tl .blk",
    "gantt": ".gt-svg *",
    "kanban": ".bkanban .card",
    "graph": ".graph svg.edges path.head",
    "cards": ".tcards .card",
}


def open_tab(page, url, tab, lang="en"):
    base = url.split("#", 1)[0]
    sep = "&" if "?" in base else "?"
    page.goto(f"{base}{sep}p=shop-api&v=batch&t={tab}&lang={lang}")
    page.wait_for_selector(READY[tab], state="attached")
    ds.settle(page)
