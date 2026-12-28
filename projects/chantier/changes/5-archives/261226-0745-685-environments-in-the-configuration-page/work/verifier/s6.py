# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""C7: a read-only page (the board's `newer` flag forced in what the page reads, the state the
client calls read-only): every control of the section disabled, nothing sent. Then the same page
with the read-only key, its "All projects" fields against the section's."""

import sys

import lib
from lib import board, capture, root_file, state, to_section, wait
from setup_text import ROOT_FILE

url, ro, name = sys.argv[1], sys.argv[2], sys.argv[3]
path = root_file(name)
path.write_bytes(ROOT_FILE.encode())
original = path.read_bytes()

CONTROLS = """() => ({
  envs: [...document.querySelectorAll('.envs input, .envs button')].map(e => e.disabled),
  all: [...document.querySelectorAll('[data-set]')].map(e => e.dataset.set + (e.disabled ? ':disabled' : ':ENABLED')),
  notes: [...document.querySelectorAll('.config .note.ro')].map(n => n.textContent)})"""


def summary(page):
    got = page.evaluate(CONTROLS)
    print("  section controls:", len(got["envs"]), "disabled:", sum(got["envs"]))
    print("  other fields:", got["all"])
    print("  read-only banner:", got["notes"])


print("=== read-only key (what the other sections do)")
with board(ro, name, height=1500) as page:
    summary(page)

plain = lib.ds.fix_board


def newer(data):
    plain(data)
    data["newer"] = True


lib.ds.fix_board = newer
print("=== read-only page")
with board(url, name, height=1500) as page:
    wait(page)
    summary(page)
    page.locator(".envrow").nth(1).locator('[data-field="name"]').click(force=True)
    page.keyboard.type("Zed")
    page.locator("[data-env-add]").click(force=True)
    page.locator(".envrow [data-env-rm]").first.click(force=True)
    page.locator(".envrow [data-env-main]").nth(1).click(force=True)
    wait(page)
    state(page, name, "after trying every control")
    print("  file unchanged:", path.read_bytes() == original)
    to_section(page)
    capture(page, "frozen-pc")
