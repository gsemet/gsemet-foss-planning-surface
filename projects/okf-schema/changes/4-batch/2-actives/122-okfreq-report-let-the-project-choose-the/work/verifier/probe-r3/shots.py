"""Captioned screenshots of the example card: before (24c205b) and after (0b9e655)."""

import base64
import html
from pathlib import Path

from playwright.sync_api import sync_playwright

V = Path(__file__).resolve().parents[2] / "scratch" / "v3"
OUT = Path(__file__).resolve().parents[3] / "evidence"
OUT.mkdir(exist_ok=True)
SHOTS = [
    # file, page, colour scheme, whole page, caption
    ("01-site-before-24c205b.png", V / "c" / "before" / "index.html", "light", False,
     "Before (24c205b): the example card on okfreq's own site, plain excerpts"),
    ("02-site-after-0b9e655.png", V / "c" / "site" / "index.html", "light", False,
     "After (0b9e655): the same card, numbered and coloured excerpts, marker line highlighted"),
    ("03-embedded-own-colours-0b9e655.png", V / "c" / "host" / "own.html", "light", True,
     "After (0b9e655; before 24c205b): a host page embedding the chunks with its own "
     "--okfreq-code-* values"),
    ("04-readthedocs-light-0b9e655.png", V / "docs" / "requirements-report" / "index.html",
     "light", False, "After (0b9e655; before 24c205b): the Read the Docs view, light"),
    ("05-readthedocs-dark-0b9e655.png", V / "docs" / "requirements-report" / "index.html",
     "dark", False, "After (0b9e655; before 24c205b): the Read the Docs view, dark"),
]

with sync_playwright() as playwright:
    browser = playwright.chromium.launch()
    for name, path, scheme, whole, caption in SHOTS:
        context = browser.new_context(color_scheme=scheme, viewport={"width": 1000, "height": 900})
        page = context.new_page()
        page.goto(path.as_uri())
        page.wait_for_load_state("load")
        if whole:
            shot = page.screenshot(full_page=True)
        else:
            shot = page.locator(".req-example").first.screenshot()
        text = page.locator("body").inner_text()
        width = int.from_bytes(shot[16:20], "big")
        frame = context.new_page()
        frame.set_viewport_size({"width": width + 24, "height": 200})
        frame.set_content(
            f'<body style="margin:0;padding:12px;background:#d8d8d8">'
            f'<p style="margin:0 0 10px;font:bold 15px sans-serif;color:#000">'
            f"{html.escape(caption)}</p><img style=\"display:block\" "
            f'src="data:image/png;base64,{base64.b64encode(shot).decode()}"></body>')
        frame.wait_for_load_state("load")
        frame.screenshot(path=OUT / name, full_page=True)
        low = text.lower()
        print(name, "| page text holds 'users' or the login:",
              any(s in low for s in ("\\users\\", "/users/", Path.home().name.lower())))
        context.close()
    browser.close()
