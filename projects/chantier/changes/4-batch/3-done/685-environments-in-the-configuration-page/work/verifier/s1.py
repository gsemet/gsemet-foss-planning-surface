# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""C1, C2, C6 on a board: place, add, change, remove, mark, Cancel, Save."""

import sys

from lib import (board, capture, click, dock, headings, journal, put, root_file, state, to_section,
                 wait)

url, name = sys.argv[1], sys.argv[2]
path = root_file(name)
original = path.read_bytes()

with board(url, name, height=1500) as page:
    print("headings:", headings(page))
    print("sub:", page.locator(".envs .sub").inner_text())
    print("published line:", page.locator(".envs .hint").inner_text())
    print("labels:", page.locator(".envhead span").all_inner_texts())
    state(page, name, "loaded")

    click(page, "[data-env-add]")
    print("focused:", page.evaluate("document.activeElement.dataset.key"))
    state(page, name, "added an empty row")
    put(page, 3, "name", "Rig")
    state(page, name, "new row: name typed (no slots yet)")
    put(page, 3, "tags", "gpu, windows")
    put(page, 3, "slots", "4")
    put(page, 3, "about", "under the stairs")
    state(page, name, "new row filled")
    put(page, 1, "slots", "2")
    state(page, name, "Laptop slots 2")
    click(page, '.envrow:nth-of-type(4) [data-env-rm]') if False else None
    page.locator(".envrow").nth(2).locator("[data-env-rm]").click()
    wait(page)
    state(page, name, "removed Spare")
    put(page, 1, "name", "Notebook")
    state(page, name, "renamed Laptop (case of a new name)")
    put(page, 1, "name", "laptop")
    print("case-only rename says:", page.locator(".envrow").nth(1).locator(".env-say").count())
    put(page, 1, "name", "Laptop")
    page.locator(".envrow").nth(1).locator("[data-env-main]").check()
    wait(page)
    state(page, name, "mark moved to Laptop")
    page.locator(".envrow").nth(1).locator("[data-env-main]").uncheck()
    wait(page)
    state(page, name, "mark taken off")
    assert path.read_bytes() == original, "a dry run wrote the file"

    click(page, "[data-cancel]")
    state(page, name, "after Cancel")
    print("bytes unchanged after Cancel:", path.read_bytes() == original)
    print("journal after Cancel:", journal(name))

    # the same changes again, then Save
    click(page, "[data-env-add]")
    put(page, 3, "name", "Rig")
    put(page, 3, "tags", "gpu, windows")
    put(page, 3, "slots", "4")
    put(page, 3, "about", "under the stairs")
    put(page, 1, "slots", "2")
    page.locator(".envrow").nth(2).locator("[data-env-rm]").click()
    wait(page)
    state(page, name, "before Save")
    print("bytes unchanged before Save:", path.read_bytes() == original)
    click(page, "[data-save]")
    wait(page)
    state(page, name, "after Save")
    print("----- file after Save -----")
    print(path.read_text("utf-8"), end="")
    print("----- CRLF:", b"\r\n" in path.read_bytes())
    print("journal:", journal(name))

    # an untouched list: change surface.slots only
    before = path.read_text("utf-8")
    el = page.locator('[data-set="surface.slots"]')
    el.fill("5")
    el.press("Tab")
    wait(page)
    click(page, "[data-save]")
    wait(page)
    after = path.read_text("utf-8")
    import difflib

    print("diff of a surface.slots save:")
    print("".join(difflib.unified_diff(before.splitlines(True), after.splitlines(True))))
    print("journal keys:", [(e["key"], e["old"], e["new"]) for e in journal(name)])

    # a slots-only change of a machine: one line, names only
    put(page, 0, "slots", "6")
    click(page, "[data-save]")
    wait(page)
    print("journal keys:", [(e["key"], e["old"], e["new"]) for e in journal(name)])
    state(page, name, "after a slots-only save")
