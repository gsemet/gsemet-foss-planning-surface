# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""C2 at the head: typing that goes on past a Save's end, and Cancel clicked after an edit made
during a Save. `python s12.py <url> <name>`."""

import sys

from lib import board, dock, put, root_file, rows, wait
from setup_text import ROOT_FILE

url, name = sys.argv[1], sys.argv[2]
path = root_file(name)
TEXT = "typed slowly, letter after letter, while the save ends"
FOCUS = "() => document.activeElement?.dataset?.key + ' caret=' + document.activeElement?.selectionStart"


def start(page):
    path.write_bytes(ROOT_FILE.encode())
    page.reload()
    page.wait_for_selector(".envrow")
    wait(page)
    put(page, 0, "slots", "9")
    page.wait_for_selector(".savebar [data-save]:not([disabled])")
    page.locator("[data-save]").click()


with board(url, name, height=1500) as page:
    start(page)
    el = page.locator(".envrow").nth(1).locator('[data-field="about"]')
    el.click()
    el.press("Control+A")
    el.press("Delete")
    seen = []
    for i, letter in enumerate(TEXT):
        page.keyboard.type(letter)
        page.wait_for_timeout(200)
        if i % 9 == 0:
            written = "slots: 9" in path.read_text("utf-8")
            seen.append(f"{i}:{'written' if written else 'in flight'}")
    print("=== typing past the Save's end")
    print("  file written at letter:", ", ".join(seen))
    print("  field:", repr(el.input_value()), "whole:", el.input_value() == TEXT)
    print("  focus:", page.evaluate(FOCUS), "of", len(TEXT))
    page.keyboard.press("Tab")
    wait(page, 4000)
    print("  after Tab, focus:", page.evaluate(FOCUS))
    d = dock(page)
    print("  bar:", d["bar"], d["notes"])
    page.locator("[data-save]").click()
    wait(page, 4000)
    print("  file holds it:", TEXT in path.read_text("utf-8"), "| slots 9:",
          "slots: 9" in path.read_text("utf-8"))

    start(page)
    page.wait_for_timeout(200)
    other = page.locator(".envrow").nth(1).locator('[data-field="about"]')
    other.fill("then cancelled")
    other.press("Tab")
    page.wait_for_selector(".savebar [data-cancel]")
    page.locator("[data-cancel]").click()
    wait(page, 4000)
    print("=== Cancel after an edit made during the Save")
    for r in rows(page):
        print("  row:", r)
    print("  bar:", dock(page)["bar"], dock(page)["notes"])
    held = path.read_text("utf-8")
    print("  the Save's write kept:", "slots: 9" in held, "| the cancelled text written:",
          "then cancelled" in held)
path.write_bytes(ROOT_FILE.encode())
