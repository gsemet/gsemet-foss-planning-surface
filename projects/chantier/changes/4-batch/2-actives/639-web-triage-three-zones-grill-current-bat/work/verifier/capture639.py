# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""Verifier's probe of CR-639: before/after captures and the real-browser drop, on a demo copy.

usage: capture639.py <checkout> <out folder> shots|browser
The demo of <checkout> is copied to a temp folder (never the checkout's own), edited there, served
with the docs script's own helpers (loopback, fixed clock), and driven with Chromium.
"""

from __future__ import annotations

import importlib.util
import json
import shutil
import sys
import tempfile
from pathlib import Path

checkout = Path(sys.argv[1]).resolve()
out = Path(sys.argv[2]).resolve()
mode = sys.argv[3]

spec = importlib.util.spec_from_file_location("ds", checkout / "scripts" / "docs_screenshots.py")
ds = importlib.util.module_from_spec(spec)
sys.modules["ds"] = ds
spec.loader.exec_module(ds)
from playwright.sync_api import sync_playwright  # noqa: E402

ds.Cfg.root = checkout
out.mkdir(parents=True, exist_ok=True)
ds.Cfg.out = out
ds.Cfg.only = None


def demo_copy(work: Path, paused: bool, waits: bool, spec_for: tuple[str, ...], answers: str) -> Path:
    demo = work / "demo"
    shutil.copytree(checkout / "docs" / "demo", demo)
    changes = demo / "projects" / "shop-api" / "changes"
    bj = changes / "4-batch" / "batch.json"
    data = json.loads(bj.read_text("utf-8"))
    if paused:
        data["status"] = "paused"
    if not waits:
        for cr in data.get("crs", []):
            cr["waits"] = []
    bj.write_text(json.dumps(data, indent=2), "utf-8")
    for slug in spec_for:
        (changes / "1-inbox" / slug / "03-change-spec.md").write_text("# Spec\n\nDone.\n", "utf-8")
    if answers:
        (changes / "1-inbox" / answers / "02-answers.md").write_text("# Answers\n\nQ1: yes\n", "utf-8")
    return demo


def session(paused: bool, waits: bool, spec_for=(), answers=""):
    work = Path(tempfile.mkdtemp(prefix="chantier-v639-"))
    ds.set_scrub(work)
    ds.Cfg.demo = demo_copy(work, paused, waits, spec_for, answers)
    surface = ds.make_surface(work)
    home = work / "home"
    home.mkdir()
    proc, url = ds.start_board(surface, home)
    return work, proc, url


def context(pw, browser, size):
    viewport = ds.SIZES[size]
    ctx = browser.new_context(
        viewport=viewport, locale="en-US", timezone_id="UTC", color_scheme="light",
        reduced_motion="reduce", device_scale_factor=1,
        is_mobile=size == "phone", has_touch=size == "phone",
    )
    ctx.clock.set_fixed_time("2026-06-18T10:30:00Z")
    ctx.route_web_socket("**/api/v1/ws", ds.fix_board_socket)
    ctx.route("**/api/v1/call/board.get", ds.fix_board_call)
    return ctx


def mark_by_drop(page, slug):
    page.drag_and_drop(f"[data-slug='{slug}']", "[data-col='running-batch']")
    page.wait_for_timeout(1500)


def shots():
    # Triage (running batch, one CR marked by a real drop) and Batch (paused, with / without waits)
    plan = [
        ("triage-marked", dict(paused=False, waits=True, spec_for=("dark-mode-admin",)), "triage"),
        ("paused-waits", dict(paused=True, waits=True), "batch"),
        ("paused-nowaits", dict(paused=True, waits=False), "batch"),
    ]
    for name, kw, kind in plan:
        work, proc, url = session(**kw)
        try:
            with sync_playwright() as pw:
                browser = pw.chromium.launch()
                for size in ("pc", "phone"):
                    ctx = context(pw, browser, size)
                    page = ctx.new_page()
                    if kind == "triage":
                        ds.goto(page, url, "triage", "shop-api")
                        mark_by_drop(page, "dark-mode-admin")
                        ds.settle(page)
                        ds.shot(page, f"{name}", size)
                    else:
                        for tabname in ("kanban", "graph"):
                            ds.goto(page, url, "batch&t=" + tabname, "shop-api")
                            page.wait_for_timeout(800)
                            ds.settle(page)
                            if tabname == "graph":  # the graph scrolls itself: back to the top
                                page.evaluate("document.querySelectorAll('*').forEach(e => { if (e.scrollTop) e.scrollTop = 0 })")
                                page.wait_for_timeout(300)
                            ds.shot(page, f"{name}-{tabname}", size)
                    ctx.close()
                browser.close()
        finally:
            ds.stop(proc)
            shutil.rmtree(work, ignore_errors=True)


def chip_state(page, slug):
    return page.evaluate(
        """(slug) => {
          const pi = document.querySelector(`[data-slug='${slug}']`);
          if (!pi) return null;
          const col = pi.closest('[data-col]');
          const chip = pi.querySelector('.tag.dest');
          return {col: col?.dataset.col, chip: chip ? chip.textContent.trim() : null};
        }""",
        slug,
    )


def lane_sub(page):
    return page.evaluate(
        """() => { const l = document.querySelector("[data-col='running-batch']");
        return l ? l.innerText.replace(/\\s+/g, ' ').trim() : null; }"""
    )


def browser():
    work, proc, url = session(paused=False, waits=True, answers="csv-product-import")
    try:
        with sync_playwright() as pw:
            b = pw.chromium.launch()
            ctx = context(pw, b, "pc")
            page = ctx.new_page()
            ds.goto(page, url, "triage", "shop-api")
            slug = "csv-product-import"
            print("0 before:", chip_state(page, slug))
            print("0 lane:", lane_sub(page))
            mark_by_drop(page, slug)
            print("1 after drop on Current batch:", chip_state(page, slug))
            print("1 lane:", lane_sub(page))
            ds.settle(page)
            ds.shot(page, "browser-1-marked", "pc")
            page.drag_and_drop(f"[data-slug='{slug}']", "[data-col='inbox']", target_position={'x': 150, 'y': 18})
            page.wait_for_timeout(1500)
            print("2 after drop back on Inbox:", chip_state(page, slug))
            print("2 lane:", lane_sub(page))
            ds.shot(page, "browser-2-unmarked", "pc")
            ctx.close()
            b.close()
    finally:
        ds.stop(proc)
        shutil.rmtree(work, ignore_errors=True)


if __name__ == "__main__":
    {"shots": shots, "browser": browser}[mode]()
