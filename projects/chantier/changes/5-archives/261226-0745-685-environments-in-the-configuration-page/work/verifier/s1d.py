# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""A field edited while a Save is in flight: does the edit stay? A machine's note, then the All
projects number for comparison."""

import sys

from lib import board, dock, put, root_file, rows

url, name = sys.argv[1], sys.argv[2]
with board(url, name, height=1500) as page:
    for label, slots in (("note of a machine", "9"), ("All projects field", "10")):
        put(page, 0, "slots", slots)
        page.wait_for_selector(".savebar [data-save]:not([disabled])")
        page.wait_for_timeout(1500)
        page.locator("[data-save]").click()
        page.wait_for_timeout(200)  # the user goes on while the board answers
        if label.startswith("note"):
            el = page.locator(".envrow").nth(1).locator('[data-field="about"]')
            typed = "typed during the save"
        else:
            el = page.locator('[data-set="surface.slots"]')
            typed = "12"
        el.fill(typed)
        el.press("Tab")
        page.wait_for_timeout(9000)
        print(f"== {label}: typed {typed!r}")
        print("  field now:", repr(el.input_value()))
        print("  bar:", dock(page)["bar"], dock(page)["notes"])
        print("  file holds it:", typed in root_file(name).read_text("utf-8"))
        if page.locator("[data-cancel]").count():
            page.locator("[data-cancel]").click()
            page.wait_for_timeout(3000)
