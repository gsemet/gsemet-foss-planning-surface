"""C11 / section 4: the surface root's file moves while both kinds are pending, then one Save.
What does the page say about the surface's change? Then the same with the surface change alone."""

import json

from lib import FILE, ROOT_FILE, Board, read
from scratch import PROJECT_YAML

ROOT = "surface:\n  slots: 3\n"
FILE.write_bytes(PROJECT_YAML.encode())
ROOT_FILE.write_bytes(ROOT.encode())
b = Board()
b.open(hash_="&transport=http")
replies = []


def note(response):
    if response.url.endswith("/config.put"):
        sent = response.request.post_data_json
        if not sent["dry_run"]:
            replies.append((response.status, [c["key"] for c in sent["changes"]], response.json().get("error")))


b.page.on("response", note)


def type_in(key, value):
    field = b.page.locator(f'[data-set="{key}"]')
    field.fill(value)
    field.press("Tab")
    b.settle()


def move_root():
    moved = read(ROOT_FILE) + "# another project wrote here meanwhile\n"
    ROOT_FILE.write_bytes(moved.encode())
    return moved


print("== both pending, then the surface file moves, then Save")
type_in("batch.slots", "7")
type_in("surface.slots", "4")
print("dock before:", b.dock())
moved = move_root()
b.save()
b.page.wait_for_timeout(3000)
b.settle()
print("saves sent (status, keys, error):", replies)
print("dock after :", b.dock())
print("field surface.slots:", b.page.locator('[data-set="surface.slots"]').input_value(),
      "| Save button:", b.page.locator("[data-save]").count(),
      "| 'surface' or 'reload' said anywhere in the dock:", "reload" in b.dock())
print("root file is the hand edit (slots still 3):", read(ROOT_FILE) == moved, "| project slots 7:", "slots: 7" in read())

print("== control: the surface change alone, same move")
replies.clear()
type_in("surface.slots", "5")
moved = move_root()
b.save()
print("saves sent:", replies)
print("dock after :", b.dock())
b.close()
FILE.write_bytes(PROJECT_YAML.encode())
ROOT_FILE.unlink()
