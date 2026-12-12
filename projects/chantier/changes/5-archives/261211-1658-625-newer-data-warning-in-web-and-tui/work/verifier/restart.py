# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""The restart flow: a page held open, the build raised, the finding, then (once this script has
written the marker) `serve --restart` by another task; the same page, a write and a fresh page
after it.   restart.py <checkout> <surface> <marker file> <new version>"""

import sys
import time
from pathlib import Path

sys.dont_write_bytecode = True
import common  # noqa: E402

checkout, surface = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
marker, version = Path(sys.argv[3]).resolve(), sys.argv[4]
sys.path.insert(0, str(checkout / "scripts"))
import docs_screenshots as ds  # noqa: E402
from playwright.sync_api import sync_playwright  # noqa: E402

P = "shop-api"
MOVE = {"project": P, "to": "P4", "items": ["typo-confirmation-email"]}
BACK = {**MOVE, "to": "inbox"}


def say(*parts):
    print(*parts, flush=True)


def banner(page):
    el = page.locator(".notice .newer")
    if not el.count() or not el.first.is_visible():
        return None
    return " | ".join(el.first.inner_text().split("\n"))


record = common.ready(surface)
old = record["server"]["pid"]
url = f"{common.base(surface)}/?k={record['key']}"
say("before: PID", old, "| version", record["server"]["version"], "| port", record["server"]["port"],
    "| newer:", common.newer(surface))
say("write before the raise:", common.said(common.call(surface, "backlog.move", MOVE))[:40],
    common.said(common.call(surface, "backlog.move", BACK))[:40])
with sync_playwright() as pw:
    browser = pw.chromium.launch()
    ctx = browser.new_context(viewport=ds.SIZES["pc"], locale="en-US")
    page = ctx.new_page()
    ds.goto(page, url, "triage", P)
    say("banner before the raise:", banner(page), "| #new disabled:", page.locator("#new").is_disabled())
    say("raised by hand:", common.set_version(checkout, version))
    t0 = time.monotonic()
    page.wait_for_selector(".notice .newer", state="visible", timeout=110_000)
    say(f"banner after {time.monotonic() - t0:.0f} s:", banner(page),
        "| #new disabled:", page.locator("#new").is_disabled())
    say("newer:", common.newer(surface))
    say("write while the finding holds:", common.said(common.call(surface, "backlog.move", MOVE))[:230])
    marker.write_text("restart now", "utf-8")
    record = common.ready(surface, not_pid=old, within=200)
    new = record["server"]
    say("after serve --restart: PID", new["pid"], "(another:", new["pid"] != old, ") | version",
        new["version"], "| port", new["port"])
    say("newer:", common.newer(surface))
    page.wait_for_selector(".notice .newer", state="hidden", timeout=60_000)
    page.wait_for_timeout(1500)
    say("the same page, no reload: banner:", banner(page), "| #new disabled:",
        page.locator("#new").is_disabled())
    say("write after the restart:", common.said(common.call(surface, "backlog.move", MOVE))[:40],
        common.said(common.call(surface, "backlog.move", BACK))[:40])
    fresh = ctx.new_page()
    ds.goto(fresh, url, "home", P)
    say("a fresh page: banner:", banner(fresh))
    browser.close()
