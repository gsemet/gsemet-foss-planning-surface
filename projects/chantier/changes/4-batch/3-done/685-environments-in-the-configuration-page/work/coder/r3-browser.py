# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""A two-file Save, a file another writer changed, and typing that goes on past the Save's end.
`uv run --script r3-browser.py <url> <name>`, with VERIFIED_WORKTREE set; uses ../verifier."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "verifier"))
from lib import board, dock, put, root_file, rows, wait  # noqa: E402
from setup_text import ROOT_FILE  # noqa: E402

url, name = sys.argv[1], sys.argv[2]
path = root_file(name)
MORE = ROOT_FILE.replace("# end of", "  - name: ByHand\n    slots: 1\n# end of")


def about(page, i):
    return page.locator(".envrow").nth(i).locator('[data-field="about"]')


for label in ("two files", "two files, file moved", "stale", "typing across the end"):
    path.write_bytes(ROOT_FILE.encode())
    with board(url, name, height=1500) as page:
        put(page, 0, "slots", "9")
        if label.startswith("two"):
            el = page.locator('[data-set="batch.slots"]')
            el.fill("2" if label == "two files" else "5")
            el.press("Tab")
            wait(page)
        if label in ("two files, file moved", "stale"):
            path.write_bytes(MORE.encode())
        page.locator("[data-save]").click()
        page.wait_for_timeout(200)
        if label == "typing across the end":
            about(page, 2).click()
            page.keyboard.type("typed slowly while the board answers", delay=200)
            page.keyboard.press("Tab")
        else:
            about(page, 1).fill("typed during the save")
            about(page, 1).press("Tab")
            page.wait_for_timeout(300)
            page.locator(".envrow").nth(2).locator("[data-env-rm]").click()
        page.wait_for_timeout(500)
        wait(page, 3000)
        print(f"== {label}")
        for r in rows(page):
            print("  row:", r)
        print("  bar:", dock(page)["bar"], dock(page)["notes"])
        written = path.read_text("utf-8")
        print("  file: slots 9", "slots: 9" in written, "| the edit", "typed" in written)
path.write_bytes(ROOT_FILE.encode())
