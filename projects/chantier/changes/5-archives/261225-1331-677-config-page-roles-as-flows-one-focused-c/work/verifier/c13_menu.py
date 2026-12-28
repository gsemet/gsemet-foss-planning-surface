"""After captures of the open model menu and the Save bar (C13), PC and phone, on the scratch
demo project at the head; one change is made and cancelled, nothing is written."""

from lib import EV, FILE, Board, read

was = read(FILE)
for name, width, height, phone in (("pc", 1400, 1000, False), ("phone", 375, 812, True)):
    b = Board(width, height, phone)
    b.open(host="t3code")
    b.focus("coder")
    b.page.click('.ed [data-pick="model"][data-index="0"]')
    b.page.wait_for_selector(".mdl-menu")
    b.page.wait_for_timeout(300)
    b.page.screenshot(path=str(EV / "after" / f"menu-{name}.png"))
    print(name, "menu:", " | ".join(b.page.locator(".mdl-menu").inner_text().split("\n")))
    b.page.keyboard.press("Escape")
    b.choose("model", len(b.rows()), "newest-opus")
    b.page.screenshot(path=str(EV / "after" / f"savebar-{name}.png"))
    print(name, "dock:", b.dock())
    b.cancel()
    print(name, "page errors:", b.errors)
    b.close()
print("chantier.yaml unchanged:", read(FILE) == was)
