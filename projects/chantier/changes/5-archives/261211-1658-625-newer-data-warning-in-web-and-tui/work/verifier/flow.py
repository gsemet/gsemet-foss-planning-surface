# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""The web flow of CR-625 on a running scratch board: pages open, a write, the checkout's
`__version__` raised by hand, the pages watched with no reload, the controls, a write again,
screenshots.   flow.py <checkout> <surface> <out folder> <before|after> <new version>"""

import sys
import time
from pathlib import Path

sys.dont_write_bytecode = True
import common  # noqa: E402

checkout, surface = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
out, side, version = Path(sys.argv[3]).resolve(), sys.argv[4], sys.argv[5]
sys.path.insert(0, str(checkout / "scripts"))
import docs_screenshots as ds  # noqa: E402
from playwright.sync_api import sync_playwright  # noqa: E402

P = "shop-api"
ds.Cfg.only = set()  # the script's own pictures are not wanted
MOVE = {"project": P, "to": "P4", "items": ["typo-confirmation-email"]}
BACK = {**MOVE, "to": "inbox"}
errors: list[str] = []


def say(*parts):
    print(*parts, flush=True)


def new_page(browser, url, size="pc"):
    ctx = browser.new_context(
        viewport=ds.SIZES[size], locale="en-US", timezone_id="UTC", color_scheme="light",
        reduced_motion="reduce", device_scale_factor=1,
        is_mobile=size == "phone", has_touch=size == "phone",
    )
    ctx.clock.set_fixed_time(ds.CLOCK)
    ctx.route_web_socket("**/api/v1/ws", ds.fix_board_socket)
    ctx.route("**/api/v1/call/board.get", ds.fix_board_call)
    page = ctx.new_page()
    page.on("pageerror", lambda e: errors.append(f"pageerror: {e}"))
    page.on("console", lambda m: m.type == "error" and errors.append(f"console: {m.text}"))
    return page


def banner(page):
    el = page.locator(".notice .newer")
    if not el.count() or not el.first.is_visible():
        return None
    return " | ".join(el.first.inner_text().split("\n"))


def count(page, selector):
    return page.locator(selector).locator("visible=true").count()


def triage_controls(page):
    return {
        "#new disabled": page.locator("#new").is_disabled(),
        "cards draggable=true": count(page, '.pi[draggable="true"]'),
        "cards draggable=false": count(page, '.pi[draggable="false"]'),
        "selbar buttons": {
            b.inner_text().strip(): ("disabled" if b.is_disabled() else "enabled")
            for b in page.locator(".selbar button").all()
        },
        "ungroup (enabled/disabled)": (
            count(page, "[data-ungroup]:not([disabled])"), count(page, "[data-ungroup][disabled]")
        ),
        "declare-batch disabled": [
            b.is_disabled() for b in page.locator('[data-ready="next"]').all()
        ],
    }


def config_controls(page):
    sel = ".config select, .config input, .config button:not([data-tab])"
    items = page.locator(sel).all()
    return {
        "enabled": sum(1 for e in items if e.is_enabled()),
        "disabled": sum(1 for e in items if e.is_disabled()),
    }


record = common.ready(surface)
url = f"{common.base(surface)}/?k={record['key']}"
source = Path(record["server"]["source"])
say("served build is the throwaway checkout:", source.is_relative_to(checkout),
    "| server version:", record["server"]["version"])

with sync_playwright() as pw:
    browser = pw.chromium.launch()
    # opened before the raise, never reloaded
    home = new_page(browser, url)
    ds.goto(home, url, "home", P)
    tri = new_page(browser, url)
    ds.goto(tri, url, "triage", P)
    conf = new_page(browser, url)
    ds.goto(conf, url, "config", P)
    conf.wait_for_selector('.config[data-key="config"]')
    pend = new_page(browser, url)  # a configuration change pending, not saved
    ds.goto(pend, url, "config", P)
    pend.wait_for_selector('.config[data-key="config"]')
    pend.locator('[data-tab="limits"], button:has-text("Limits")').first.click()
    box = pend.locator('.config input[type="number"]').first
    box.fill(str(int(box.input_value() or "1") + 1))
    box.press("Tab")
    ds.settle(pend)
    ed = new_page(browser, url)  # a file editor already open
    ds.editor(ed, url, "none")
    ed.wait_for_selector('[data-edit="save"]')
    jour = new_page(browser, url)  # the journal panel, opened after a write
    say("write before the raise (move to P4):", common.said(common.call(surface, "backlog.move", MOVE)))
    say("write before the raise (move back):", common.said(common.call(surface, "backlog.move", BACK)))
    ds.goto(jour, url, "triage", P)
    jour.locator('[data-journal="open"], [data-journal="toggle"]').locator("visible=true").first.click()
    jour.wait_for_selector('[data-journal="rescan"]')
    say("board.get newer before the raise:", common.newer(surface))
    say("banner before the raise (home, triage, config):", banner(home), banner(tri), banner(conf))
    say("controls before the raise: new:", tri.locator("#new").is_disabled(),
        "| rescan disabled:", jour.locator('[data-journal="rescan"]').is_disabled(),
        "| editor save disabled:", ed.locator('[data-edit="save"]').is_disabled(),
        "| pending config save disabled:", [b.is_disabled() for b in pend.locator("[data-save]").all()],
        "| config:", config_controls(conf))

    say("raised by hand:", common.set_version(checkout, version))
    t0 = time.monotonic()
    if side == "after":
        for name, page in (("home", home), ("triage", tri)):
            page.wait_for_selector(".notice .newer", state="visible", timeout=110_000)
            say(f"banner on {name} page, no reload, after {time.monotonic() - t0:.0f} s:", banner(page))
        for page in (conf, pend, ed, jour):
            page.wait_for_selector(".notice .newer", state="visible", timeout=20_000)
    else:
        home.wait_for_timeout(90_000)
        say(f"{time.monotonic() - t0:.0f} s after the raise, banner (home, triage, config):",
            banner(home), banner(tri), banner(conf))
    for page in (home, tri, conf, pend, ed, jour):
        ds.settle(page)
    say("board.get newer after:", common.newer(surface))

    for slug in ("typo-confirmation-email", "dark-mode-admin"):
        tri.locator(f'.pi[data-slug="{slug}"]').locator("visible=true").first.click(position={"x": 6, "y": 6})
    tri.wait_for_selector(".selbar")
    ds.settle(tri)
    say("triage controls after:", triage_controls(tri))
    say("journal rescan disabled after:", jour.locator('[data-journal="rescan"]').is_disabled())
    say("open editor Save disabled after:", ed.locator('[data-edit="save"]').is_disabled())
    say("pending config Save disabled after:", [b.is_disabled() for b in pend.locator("[data-save]").all()])
    say("config controls after:", config_controls(conf))
    panel = new_page(browser, url)
    ds.goto(panel, url, "triage", P)
    panel.locator('[data-open^="i:"][data-open*="saved-addresses"]').locator("visible=true").first.click()
    panel.wait_for_selector('[data-key^="file-"]', state="attached")
    panel.locator('[data-file$="03-change-spec.md"]').locator("visible=true").first.click()
    panel.wait_for_selector('[data-key="edit-start"]')
    ds.settle(panel)
    say("panel Edit button disabled (freshly loaded page):",
        panel.locator('[data-key="edit-start"]').first.is_disabled())

    home.screenshot(path=str(out / f"{side}-home-pc.png"), animations="disabled", caret="hide")
    tri.screenshot(path=str(out / f"{side}-triage-pc.png"), animations="disabled", caret="hide")
    conf.screenshot(path=str(out / f"{side}-config-pc.png"), animations="disabled", caret="hide")
    phone = new_page(browser, url, "phone")
    ds.goto(phone, url, "home", P)
    say("phone banner:", banner(phone))
    phone.screenshot(path=str(out / f"{side}-home-phone.png"), animations="disabled", caret="hide")

    if side == "after":
        views = [("home", "*"), ("home", P), ("inbox", P), ("inbox", "*"), ("batch", P),
                 ("triage", P), ("costs", "mobile-app"), ("config", P), ("help", P)]
        page = new_page(browser, url)
        for view, project in views:
            ds.goto(page, url, view, project)
            say(f"fresh page {view} p={project}: banner shown:", banner(page) is not None,
                "| dismiss buttons in notice:", page.locator(".notice button").count())
        base_url = url.split("#", 1)[0]
        page.goto(f"{base_url}&p={P}&v=home&lang=fr")
        page.wait_for_selector(".notice .newer")
        say("french:", banner(page))
        page.set_viewport_size({"width": 1400, "height": 520})
        ds.goto(page, url, "batch&t=gantt", P)
        page.wait_for_timeout(500)
        say("short window 1400x520 batch gantt: banner:", banner(page) is not None,
            "| document scroll height:", page.evaluate("document.documentElement.scrollHeight"))
        # written back to the old version: the finding stays
        common.set_version(checkout, "0.17.0")
        home.wait_for_timeout(75_000)
        say("version written back to 0.17.0, 75 s later: newer:", common.newer(surface),
            "| banner still on the first page:", banner(home) is not None)
        say("raised again:", common.set_version(checkout, version))
    say("write after the raise (move to P4):", common.said(common.call(surface, "backlog.move", MOVE)))
    say("browser errors:", errors or "none")
    browser.close()
