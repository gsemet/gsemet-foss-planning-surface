"""Second pass, C11: both kinds pending, then another writer moves the root file, the project file or
both, before one Save; then a second Save. The other writer changes the value the user is changing, so
an unsaid overwrite would show. A last case: both move and the user makes one more change."""

from lib import FILE, ROOT_FILE, Board, read
from scratch import PROJECT_YAML

ROOT = "surface:\n  slots: 3   # kept\n"
START = PROJECT_YAML + "batch:\n  slots: 3\n"


def say(path):
    return " / ".join(x.strip() for x in read(path).splitlines() if "slots" in x)


def run(moved, then="save"):
    FILE.write_bytes(START.encode())
    ROOT_FILE.write_bytes(ROOT.encode())
    b = Board()
    b.open(hash_="&transport=http")
    sent = []

    def note(response):
        if response.url.endswith("/config.put"):
            body = response.request.post_data_json
            sent.append(
                (
                    "dry" if body["dry_run"] else "WRITE",
                    ",".join(c["key"] for c in body["changes"]),
                    response.status,
                )
            )

    b.page.on("response", note)

    def type_in(key, value):
        field = b.page.locator(f'[data-set="{key}"]')
        field.fill(value)
        field.press("Tab")
        b.settle()

    def shown():
        return " ".join(
            f"{k}={b.page.locator(chr(91) + 'data-set=' + chr(34) + k + chr(34) + chr(93)).input_value()}"
            for k in ("batch.slots", "surface.slots")
        )

    print(f"=== {moved} moved, then {then}")
    type_in("batch.slots", "7")
    type_in("surface.slots", "4")
    print(" pending  :", b.dock())
    if moved in ("root", "both"):
        ROOT_FILE.write_bytes(b"surface:\n  slots: 9   # other writer\n")
    if moved in ("project", "both"):
        FILE.write_bytes(START.replace("batch:\n  slots: 3", "batch:\n  slots: 8   # other writer").encode())
    sent.clear()
    if then == "save":
        b.save()
    else:
        type_in("specifying.parallel", "6")
    b.page.wait_for_timeout(2500)
    b.settle()
    print(" sent     :", sent)
    print(" dock     :", b.dock())
    print(" fields   :", shown(), "| Save buttons:", b.page.locator("[data-save]").count())
    print(" files    : project", say(FILE), "| root", say(ROOT_FILE))
    if b.page.locator("[data-save]").count():
        sent.clear()
        b.save()
        b.page.wait_for_timeout(2500)
        b.settle()
        print(" 2nd sent :", sent)
        print(" 2nd dock :", b.dock())
        print(" 2nd files: project", say(FILE), "| root", say(ROOT_FILE))
    else:
        print(" no Save button: nothing pending")
    print(" page errors:", [e for e in b.errors if "409" not in e])
    b.close()


for case in ("root", "project", "both"):
    run(case)
run("both", then="one more change")
FILE.write_bytes(PROJECT_YAML.encode())
ROOT_FILE.unlink()
