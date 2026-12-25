"""C10: a limit the server refuses goes back to the value the page holds."""

from lib import FILE, Board, read
from scratch import PROJECT_YAML

FILE.write_bytes(PROJECT_YAML.encode())
b = Board()
b.open(hash_="&transport=http")
for key, bad in (("batch.slots", "-1"), ("context.maximum", "0")):
    field = b.page.locator(f'[data-set="{key}"]')
    before = field.input_value()
    field.fill(bad)
    field.press("Tab")
    b.settle()
    print(f"{key}: typed {bad} | dock: {b.dock()[:220]}")
    print(f"   field {before!r} -> now {field.input_value()!r} | file unchanged:", read() == PROJECT_YAML)
b.close()
