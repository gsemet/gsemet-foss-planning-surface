# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""Open pages of a running Board (its link read from the server's output) and print their text.

usage: uv run --script probe.py <server output> <shots folder> <query> [<query>...]

A query is `p=<project>&v=<view>`, optionally followed by `>>>CSS` clicks to make after the load.
The link's key is never printed.
"""

import re
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding="utf-8")
out, shots = Path(sys.argv[1]), Path(sys.argv[2])
shots.mkdir(parents=True, exist_ok=True)
link = re.search(r"board on (\S+) over", out.read_text(encoding="utf-8")).group(1)

with sync_playwright() as play:
    browser = play.chromium.launch()
    page = browser.new_page(viewport={"width": 1280, "height": 900})
    errors: list[str] = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    for n, query in enumerate(sys.argv[3:]):
        query, *clicks = query.split(">>>")
        page.goto(f"{link}&{query}&lang=en")
        page.wait_for_load_state("load")
        page.wait_for_timeout(2500)
        for css in clicks:
            page.click(css)
            page.wait_for_timeout(1500)
        page.screenshot(path=str(shots / f"{n:02d}.png"), full_page=True)
        print(f"=== {query} {' '.join(clicks)}")
        print(page.inner_text("body"))
    print("page errors:", errors or "none")
    browser.close()
