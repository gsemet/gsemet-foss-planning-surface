# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""The pages flow.py did not open, on a board that holds a finding: is the banner there.
    pages.py <checkout> <surface>"""

import sys
from pathlib import Path

sys.dont_write_bytecode = True
import common  # noqa: E402

checkout, surface = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
sys.path.insert(0, str(checkout / "scripts"))
import docs_screenshots as ds  # noqa: E402
from playwright.sync_api import sync_playwright  # noqa: E402

url = f"{common.base(surface)}/?k={common.record(surface)['key']}"
print("newer:", common.newer(surface))
with sync_playwright() as pw:
    browser = pw.chromium.launch()
    page = browser.new_page(viewport=ds.SIZES["pc"], locale="en-US")
    for view, project in (("prs", "shop-api"), ("history", "shop-api"), ("dashboard", "shop-api"), ("dashboard", "*")):
        ds.goto(page, url, view, project)
        print(f"fresh page {view} p={project}: banner shown:",
              page.locator(".notice .newer").is_visible(), "|", page.locator("h1").first.inner_text())
    browser.close()
