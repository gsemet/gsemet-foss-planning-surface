# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""C3 (page write), C5: project key + surface.slots + a machine in one Save; surface file stale or
refused; another writer's machines."""

import sys

from lib import board, capture, click, dock, put, root_file, sha, state, surface, to_section, wait
from setup_text import ROOT_FILE

url, name = sys.argv[1], sys.argv[2]
path = root_file(name)
project = surface(name) / "projects" / "shop-api" / "chantier.yaml"
path.write_bytes(ROOT_FILE.encode())
kept = project.read_bytes()


def setv(page, key, value):
    el = page.locator(f'[data-set="{key}"]')
    el.fill(value)
    el.press("Tab")
    wait(page)


def show(page, label):
    state(page, name, label)
    for k in ("specifying.parallel", "batch.slots", "surface.slots"):
        print(f"  {k}:", page.locator(f'[data-set="{k}"]').input_value(), end="")
    print()


def three(page, spec, slots, machine):
    setv(page, "specifying.parallel", spec)
    setv(page, "surface.slots", slots)
    put(page, 1, "slots", machine)


puts = []

with board(url, name, height=1500) as page:
    page.on("websocket", lambda ws: ws.on(
        "framesent", lambda p: puts.append(p) if '"config.put"' in p and '"dry_run":false' in p.replace(" ", "") else None))
    # one Save, two files
    three(page, "7", "5", "2")
    show(page, "three pending")
    print("  project untouched:", project.read_bytes() == kept, "surface sha:", sha(path))
    click(page, "[data-save]")
    show(page, "after one Save")
    print("----- project file -----")
    print(project.read_text("utf-8"))
    print("----- surface file -----")
    print(path.read_text("utf-8"))

    # stale: another writer changes the surface file (machines too) under the Save
    project.write_bytes(kept)
    path.write_bytes(ROOT_FILE.encode())
    page.reload()
    page.wait_for_selector('.config[data-key="config"]')
    wait(page)
    three(page, "8", "6", "3")
    other = ROOT_FILE.replace("    slots: 3\n\n", "    slots: 9\n\n").replace(
        "# end of the machines", "  - name: Server\n    slots: 8\n# end of the machines")
    path.write_bytes(other.encode())
    click(page, "[data-save]")
    show(page, "Save with a stale surface file (another writer added Server, Workstation 9)")
    print("  project written:", "parallel: 8" in project.read_text("utf-8"),
          "| surface as the other writer left it:", path.read_bytes() == other.encode())
    to_section(page)
    capture(page, "stale-merged-pc")
    click(page, "[data-save]")
    show(page, "second Save")
    print(path.read_text("utf-8"))

    # refused surface file (both names exist): project written, the rest pending
    project.write_bytes(kept)
    path.write_bytes(ROOT_FILE.encode())
    page.reload()
    page.wait_for_selector('.config[data-key="config"]')
    wait(page)
    three(page, "9", "7", "4")
    twin = path.with_name("chantier.yml")
    twin.write_bytes(b"batch:\n  slots: 1\n")
    click(page, "[data-save]")
    show(page, "Save with the surface file refused (chantier.yml beside it)")
    print("  project written:", "parallel: 9" in project.read_text("utf-8"),
          "| surface unchanged:", path.read_bytes() == ROOT_FILE.encode())
    twin.unlink()
    click(page, "[data-save]")
    show(page, "Save again, the twin gone")
    print(path.read_text("utf-8"))

    # stale with only the machines pending (no project change)
    path.write_bytes(ROOT_FILE.encode())
    page.reload()
    page.wait_for_selector('.config[data-key="config"]')
    wait(page)
    put(page, 1, "slots", "5")
    path.write_bytes(other.encode())
    click(page, "[data-save]")
    show(page, "Save, machines only pending, stale file")
    print("  surface as the other writer left it:", path.read_bytes() == other.encode())

    # "All projects" alone on a stale file, for comparison
    path.write_bytes(ROOT_FILE.encode())
    page.reload()
    page.wait_for_selector('.config[data-key="config"]')
    wait(page)
    setv(page, "surface.slots", "8")
    path.write_bytes(other.encode())
    click(page, "[data-save]")
    show(page, "Save, surface.slots only pending, stale file")

# leave a page-written file behind for C3
path.write_bytes(ROOT_FILE.encode())
project.write_bytes(kept)
with board(url, name, height=1500) as page:
    put(page, 0, "slots", "3")
    click(page, "[data-env-add]")
    put(page, 3, "name", "Rig")
    put(page, 3, "tags", "gpu, windows")
    put(page, 3, "slots", "4")
    put(page, 3, "about", "under the stairs")
    put(page, 1, "slots", "2")
    page.locator(".envrow").nth(2).locator("[data-env-rm]").click()
    wait(page)
    click(page, "[data-save]")
    state(page, name, "C3: written by the page")
