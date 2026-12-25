"""C10 on the scratch surface: a refused change, a stale file (at a change and at Save), a key the
repository's file overrides."""

from lib import FILE, Board, read
from scratch import PROJECT_YAML

REPO = FILE.parent / ".repo" / "chantier.yaml"
held_repo = REPO.read_text(encoding="utf-8")
FILE.write_bytes(PROJECT_YAML.encode())
REPO.write_text(held_repo + "specifying:\n  parallel: 7\n", encoding="utf-8")

b = Board()
b.open(hash_="&transport=http", host="t3code")
ORIGINAL = read()
b.focus("coder")

print("== refused: a typed identifier that is no family")
b.page.click('.ed [data-pick="model"][data-index="0"]')
b.page.click(".mdl-menu [data-exact]")
b.page.fill(".mdl-menu [data-typed]", "newest-foo")
b.page.click(".mdl-menu [data-typed-add]")
b.settle()
print("dock:", b.dock()[:400])
print("rows:", b.rows("model"), "| file unchanged:", read() == ORIGINAL)

print("== refused: Drivers in a new batch = 0")
field = b.page.locator('[data-set="batch.slots"]')
before = field.input_value()
field.fill("0")
field.press("Tab")
b.settle()
print("dock:", b.dock()[:300])
print(f"field {before!r} -> back to {field.input_value()!r} | file unchanged:", read() == ORIGINAL)

print("== repository override of specifying.parallel")
row = b.page.locator('[data-set="specifying.parallel"]')
print("field:", row.input_value(), "|", " ".join(row.locator("xpath=ancestor::*[contains(@class,'row') or contains(@class,'r')][1]").inner_text().split()))
print("settings text:", " ".join(b.text("#cfg-settings").split())[:420])

print("== stale at a change")
FILE.write_bytes((PROJECT_YAML + "# edited by hand meanwhile\n").encode())
moved = read()
b.choose("model", 0, "newest-opus")
print("dock:", b.dock()[:300])
print("rows:", b.rows("model"), "| file is the hand edit:", read() == moved)

print("== after the reload, the same change holds")
b.choose("model", 0, "newest-opus")
print("dock:", b.dock()[:200])
print("== stale at Save")
FILE.write_bytes((PROJECT_YAML + "# edited by hand a second time\n").encode())
moved = read()
b.save()
print("dock:", b.dock()[:300])
print("rows:", b.rows("model"), "| file is the hand edit:", read() == moved)
print("page errors:", b.errors)
b.close()
REPO.write_text(held_repo, encoding="utf-8")
FILE.write_bytes(PROJECT_YAML.encode())
