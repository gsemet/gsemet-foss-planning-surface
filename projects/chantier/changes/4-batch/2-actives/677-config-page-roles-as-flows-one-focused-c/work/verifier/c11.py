"""C11: one Save bar, two files; a refused surface save; 167500 and 90s shown and left as written."""

import json

from lib import FILE, ROOT_FILE, Board, read
from scratch import PROJECT_YAML

REPO = FILE.parent / ".repo" / "chantier.yaml"
ROOT = "# verifier: the surface's own comment\nsurface:\n  reservation: 90s   # kept\n"
START = PROJECT_YAML + "context:\n  maximum: 167500   # kept: not a round number\n"
FILE.write_bytes(START.encode())
ROOT_FILE.write_bytes(ROOT.encode())

b = Board()
b.open(hash_="&transport=http")
val = lambda key: b.page.locator(f'[data-set="{key}"]').input_value()


def type_in(key, value):
    field = b.page.locator(f'[data-set="{key}"]')
    field.fill(value)
    field.press("Tab")
    b.settle()


print("shown: context.maximum", val("context.maximum"), "| surface.reservation", val("surface.reservation"),
      "| parallel", val("specifying.parallel"), "| slots", val("batch.slots"), "| surface.slots", repr(val("surface.slots")))
print("== retype the shown values")
type_in("context.maximum", "167.5")
type_in("surface.reservation", "1.5")
print("dock:", b.dock()[:200])

print("== another key only")
type_in("specifying.parallel", "5")
b.save()
print("dock:", b.dock()[:260])
print("project file:\n" + read() + "--- root file unchanged:", read(ROOT_FILE) == ROOT)
held = read()

print("== both pending, the surface's save refused")
type_in("batch.slots", "6")
type_in("surface.slots", "3")
print("dock:", b.dock()[:260])


def refuse(route):
    data = route.request.post_data_json
    if not data["dry_run"] and data["changes"][0]["key"].startswith("surface."):
        route.fulfill(status=409, content_type="application/json",
                      body=json.dumps({"ok": False, "error": "prepared refusal of the surface file"}))
    else:
        route.continue_()


b.page.route("**/api/v1/call/config.put", refuse)
b.save()
print("dock:", b.dock()[:400])
print("fields: slots", val("batch.slots"), "| surface.slots", val("surface.slots"))
print("project file has slots: 6:", "slots: 6" in read(), "| root file unchanged:", read(ROOT_FILE) == ROOT)
b.page.unroute("**/api/v1/call/config.put")
print("== save again")
b.save()
print("dock:", b.dock()[:300])
print("project file:\n" + read() + "--- root file:\n" + read(ROOT_FILE))

print("== the surface file moved before Save (stale), with a project change pending")
type_in("batch.slots", "7")
type_in("surface.slots", "4")
moved = read(ROOT_FILE) + "# edited by hand\n"
ROOT_FILE.write_bytes(moved.encode())
b.save()
print("dock:", b.dock()[:400])
print("project file has slots: 7:", "slots: 7" in read(), "| root file is the hand edit:", read(ROOT_FILE) == moved)
print("fields: slots", val("batch.slots"), "| surface.slots", val("surface.slots"))

print("== empty a field removes the key")
type_in("surface.slots", "")
type_in("batch.slots", "")
b.save()
print("project file:\n" + read() + "--- root file:\n" + read(ROOT_FILE))
print("page errors:", b.errors)
b.close()
FILE.write_bytes(PROJECT_YAML.encode())
ROOT_FILE.unlink()
