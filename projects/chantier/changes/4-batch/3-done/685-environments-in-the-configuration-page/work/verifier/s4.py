# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""C3 (a hand file shows as written), invalid hand list (R2), comments on edit/remove, remove all,
empty list and first machine, a file with no environments at all."""

import difflib
import sys

from lib import board, capture, click, put, root_file, state, to_section, wait
from setup_text import ROOT_FILE

url, name = sys.argv[1], sys.argv[2]
path = root_file(name)


def reload(page, text):
    path.write_bytes(text if isinstance(text, bytes) else text.encode())
    page.reload()
    page.wait_for_selector('.config[data-key="config"]')
    wait(page)


def diff(before):
    print("".join(difflib.unified_diff(before.splitlines(True),
                                       path.read_text("utf-8").splitlines(True), n=1)))


HAND = """environments:
- main: yes
  slots: 3
  name: "Workstation"
  tags: [linux, fast]
- name: "Laptop"
  slots: 2
  about: 'often closed in the evening'
  tags:
    - mac
    - "a, b"
- slots: 0
  tags:
  - gpu
  name: Rig
  about: under the stairs
"""

with board(url, name, height=1500) as page:
    reload(page, HAND)
    state(page, name, "hand-written file as shown")
    put(page, 0, "slots", "4")
    click(page, "[data-save]")
    print("edit of one entry of the hand file:")
    diff(HAND)
    print("bytes of untouched entries kept, tags with a comma kept:", '- "a, b"' in path.read_text("utf-8"))

    # CRLF and BOM file
    crlf = b"\xef\xbb\xbf" + ROOT_FILE.replace("\n", "\r\n").encode()
    reload(page, crlf)
    put(page, 2, "slots", "5")
    click(page, "[data-save]")
    data = path.read_bytes()
    print("BOM kept:", data.startswith(b"\xef\xbb\xbf"), "CR left:", b"\r" in data)

    # an entry with comments inside: changed, and removed
    inside = ROOT_FILE.replace("    tags: [mac]\n", "    # inside the laptop\n    tags: [mac]\n")
    reload(page, inside)
    put(page, 0, "slots", "7")
    click(page, "[data-save]")
    print("another entry changed: comment inside the untouched one kept:",
          "# inside the laptop" in path.read_text("utf-8"))
    put(page, 1, "slots", "7")
    click(page, "[data-save]")
    text = path.read_text("utf-8")
    print("the commented entry changed: inside kept:", "# inside the laptop" in text,
          "| comment above kept:", "# carried in a bag" in text)

    # remove all but the Board's, then take the mark off and remove the last
    reload(page, ROOT_FILE)
    page.locator(".envrow").nth(2).locator("[data-env-rm]").click()
    wait(page)
    page.locator(".envrow").nth(1).locator("[data-env-rm]").click()
    wait(page)
    print("marked row has Remove:", page.locator(".envrow [data-env-rm]").count())
    page.locator(".envrow [data-env-main]").uncheck()
    wait(page)
    page.locator(".envrow [data-env-rm]").click()
    wait(page)
    state(page, name, "all removed, pending")
    print("empty sentence:", page.locator(".envs p.note").all_inner_texts())
    print("file unchanged before Save:", path.read_text("utf-8") == ROOT_FILE)
    click(page, "[data-save]")
    print("after removing all:")
    print(path.read_text("utf-8"))
    state(page, name, "none described")
    print("empty sentence:", page.locator(".envs p.note").all_inner_texts())
    order = page.eval_on_selector(".envs", "s => [...s.children].map(e => e.className || e.tagName)")
    print("order in section:", order)
    to_section(page)
    capture(page, "empty-pc")

    # first machine in a file that never had the key
    reload(page, "surface:\n  slots: 4  # kept\n")
    click(page, "[data-env-add]")
    put(page, 0, "name", "Desk")
    put(page, 0, "slots", "2")
    click(page, "[data-save]")
    print("first machine added:")
    print(path.read_text("utf-8"))

    # no root file at all
    path.unlink()
    page.reload()
    page.wait_for_selector('.config[data-key="config"]')
    wait(page)
    click(page, "[data-env-add]")
    put(page, 0, "name", "Desk")
    put(page, 0, "slots", "2")
    print("no file before Save:", not path.exists())
    click(page, "[data-save]")
    print("created file:")
    print(path.read_text("utf-8"))

    # a list already invalid in the file
    wrong = "environments:\n  - name: Mac\n  - name: B\n    slots: 1\n"
    reload(page, wrong)
    print("invalid list, section:", page.locator(".envs").inner_text())
    print("controls in it:", page.locator(".envs input, .envs button").count())
    print("page banner:", page.locator(".config .note.bad").all_inner_texts())
    el = page.locator('[data-set="surface.slots"]')
    el.fill("5")
    el.press("Tab")
    wait(page)
    state(page, name, "surface.slots changed with an invalid list")
    if page.locator("[data-save]").count():
        click(page, "[data-save]")
    print("file:", repr(path.read_text("utf-8")))
    path.write_bytes(ROOT_FILE.encode())
