"""C5, below the fold: the Mermaid diagram, an image with alt text, and the moved <hr>."""

from __future__ import annotations

import io
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

sys.path.insert(0, str(Path(__file__).resolve().parent))
import shots  # noqa: E402

python = sys.argv[1]
servers = {rev: shots.serve(shots.dom.SITE / f"{python}-{rev}") for rev in ("base", "head")}


def grab(browser, rev: str, page_name: str, script: str) -> bytes:
    page = browser.new_page(viewport={"width": 1280, "height": 900}, color_scheme="light")
    page.goto(f"http://localhost:{servers[rev].server_address[1]}/{page_name}", wait_until="networkidle")
    if page.locator(".mermaid").count():
        page.wait_for_function("() => [...document.querySelectorAll('.mermaid')].every(m => m.querySelector('svg'))")
    page.wait_for_timeout(1000)
    page.evaluate(script)
    page.wait_for_timeout(800)
    shot = page.screenshot(animations="disabled")
    page.close()
    return shot


CASES = {
    "mermaid": ("explanation/okfreq-coverage-boundaries.html", "() => document.querySelector('.mermaid').scrollIntoView({block: 'center'})"),
    "tutorial-image": ("tutorials/okfreq-traceability.html", "() => document.querySelector('article img').scrollIntoView({block: 'center'})"),
    "cli-hr": (
        "reference/cli.html",
        "() => [...document.querySelectorAll('article h2')].find(h => h.textContent.includes('trust')).scrollIntoView({block: 'center'})",
    ),
}
with sync_playwright() as p:
    browser = p.chromium.launch()
    for slug, (name, script) in CASES.items():
        a, b = (grab(browser, rev, name, script) for rev in ("base", "head"))
        print(python, slug, shots.difference(a, b)[0])
        shots.side_by_side(
            a, b, (f"base 6d01bc2  py{python}  {name}", f"head b4d4682  py{python}"), shots.EVIDENCE / f"py{python}-{slug}-crop.png"
        )
    browser.close()
for server in servers.values():
    server.shutdown()
