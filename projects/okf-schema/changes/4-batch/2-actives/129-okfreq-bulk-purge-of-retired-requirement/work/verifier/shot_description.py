"""Screenshot the posted description of PR 114 as a signed-out visitor sees it."""

from __future__ import annotations

from pathlib import Path

from playwright.sync_api import sync_playwright

OUT = Path(__file__).resolve().parent / "evidence" / "description.png"

with sync_playwright() as play:
    browser = play.chromium.launch()
    page = browser.new_page(viewport={"width": 1280, "height": 2000})
    page.goto("https://github.com/gsemet/okf-schema/pull/114", wait_until="load")
    body = page.locator(".js-comment-body").first
    body.wait_for()
    page.wait_for_timeout(8000)
    body.screenshot(path=str(OUT))
    print("frames:", [f.url.split("?")[0] for f in page.frames if "viewscreen" in f.url])
    browser.close()
