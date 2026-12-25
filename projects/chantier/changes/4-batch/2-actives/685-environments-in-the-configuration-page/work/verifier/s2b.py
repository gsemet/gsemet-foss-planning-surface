# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""C4: each refusal on its row with the server's text, nothing written."""

import json
import sys

from lib import board, capture, click, dock, put, root_file, sha, state, to_section, wait
from setup_text import ROOT_FILE

url, name = sys.argv[1], sys.argv[2]
path = root_file(name)
path.write_bytes(ROOT_FILE.encode())
original = path.read_bytes()


def check(page, label):
    state(page, name, label)
    print("  file unchanged:", path.read_bytes() == original)


def cancel(page):
    click(page, "[data-cancel]")
    wait(page)


with board(url, name, height=1500) as page:
    put(page, 1, "slots", "0")
    check(page, "slots 0 (valid: 0 or more)")
    cancel(page)
    put(page, 1, "slots", "-1")
    check(page, "slots -1")
    cancel(page)
    put(page, 1, "slots", "1.5")
    check(page, "slots 1.5")
    cancel(page)
    put(page, 1, "name", "a: b # c")
    check(page, "a name with yaml characters")
    click(page, "[data-save]")
    state(page, name, "saved")
    print(path.read_text("utf-8"))
    path.write_bytes(original)
