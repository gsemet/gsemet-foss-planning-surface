# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""C2 and C5 at the head: two-file, stale and refused saves, a rename or an added row changed again
during a Save, and typing past a Save's end. `python s11.py <url> <name> <case>...`."""

import json
import sys
import time

from lib import board, dock, put, root_file, rows, sha, wait
from setup_text import ROOT_FILE

url, name, cases = sys.argv[1], sys.argv[2], sys.argv[3:]
path = root_file(name)
twin = path.with_suffix(".yml")
LOG = []
IDS = {}
WRITES = [0]


def watch(ws):
    def sent(payload):
        f = json.loads(payload)
        if f.get("t") == "call" and f["op"].startswith("config"):
            args = f.get("args") or f.get("params") or {}
            kind = f["op"]
            if kind == "config.put":
                of = sorted({c["key"].split(".")[0] for c in args["changes"]})
                kind = ("dry" if args.get("dry_run") else "WRITE") + str(of)
                WRITES[0] += not args.get("dry_run")
            IDS[f["id"]] = kind
            LOG.append(f"{kind}>")

    def got(payload):
        f = json.loads(payload)
        if f.get("t") == "result" and f.get("id") in IDS:
            LOG.append(f"<{IDS.pop(f['id'])}")

    ws.on("framesent", sent)
    ws.on("framereceived", got)


def field(page, i, f):
    return page.locator(".envrow").nth(i).locator(f'[data-field="{f}"]')


def typed(page, i, f, value):
    el = field(page, i, f)
    el.fill(value)
    el.press("Tab")


def note(page):
    typed(page, 1, "about", "typed during the save")


def remove_spare(page):
    page.locator(".envrow").nth(2).locator("[data-env-rm]").click()


def mark(page):
    page.locator(".envrow").nth(1).locator("[data-env-main]").check()


def rename_again(page):
    typed(page, 1, "name", "Notebook")


def remove_added(page):
    page.locator(".envrow").nth(3).locator("[data-env-rm]").click()


def edit_added(page):
    typed(page, 3, "slots", "7")


def all_projects(page):
    el = page.locator('[data-set="batch.slots"]')
    el.fill("8")
    el.press("Tab")


def add_rig(page):
    page.locator("[data-env-add]").click()
    wait(page)
    put(page, 3, "name", "Rig")
    put(page, 3, "slots", "2")


def env_slots(page):
    put(page, 0, "slots", "9")


def project_change(page):
    el = page.locator('[data-set="batch.slots"]')
    el.fill(str(int(el.input_value() or "0") % 7 + 2))  # never what the project file holds
    el.press("Tab")
    wait(page)


def surface_slots(page):
    el = page.locator('[data-set="surface.slots"]')
    el.fill("5")
    el.press("Tab")
    wait(page)


def rename(page):
    put(page, 1, "name", "Portable")


def by_hand():
    path.write_bytes(ROOT_FILE.replace(
        "# end of the machines", "  - name: ByHand\n    slots: 1\n# end of the machines"
    ).encode())


def beside():
    twin.write_bytes(b"surface:\n  slots: 4\n")


# case: (changes made before Save, what another does before the click, write it acts during, act)
CASES = {
    "two-first": ([env_slots, project_change], None, 1, note),
    "two-second": ([env_slots, project_change], None, 2, remove_spare),
    "two-moved": ([env_slots, project_change], by_hand, 1, mark),
    "two-moved-second": ([env_slots, project_change], by_hand, 2, note),
    "two-moved-idle": ([env_slots, project_change], by_hand, 0, None),
    "two-refused": ([env_slots, project_change], beside, 2, note),
    "two-refused-idle": ([env_slots, project_change], beside, 0, None),
    "stale": ([env_slots], by_hand, 1, note),
    "stale-idle": ([env_slots], by_hand, 0, None),
    "refused": ([env_slots], beside, 1, note),
    "refused-idle": ([env_slots], beside, 0, None),
    "refused-allprojects": ([env_slots], beside, 1, all_projects),
    "rename": ([rename], None, 1, rename_again),
    "added-removed": ([add_rig], None, 1, remove_added),
    "added-edited": ([add_rig], None, 1, edit_added),
    "surface-slots": ([surface_slots], None, 1, note),
    "project-moved": ([project_change], by_hand, 1, note),
}


def show(page):
    for r in rows(page):
        print("    row:", r)
    d = dock(page)
    print("    section:", " / ".join(page.locator(".envs").all_inner_texts()).replace("\n", " ")[:600])
    print("    bar:", d["bar"], "| save enabled:", d["save"])
    for n in d["notes"]:
        print("    ", n)


def machines():
    text = path.read_text("utf-8").split("environments:")[1].split("batch:")[0]
    out = []
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("- "):
            out.append([s[2:]])
        elif s and not s.startswith("#"):
            out[-1].append(s)
    return " ; ".join("{" + ", ".join(e) + "}" for e in out)


for label in cases:
    before, other, during, act = CASES[label]
    path.write_bytes(ROOT_FILE.encode())
    twin.unlink(missing_ok=True)
    with board(url, name, height=1500) as page:
        page.on("websocket", watch)
        page.reload()
        page.wait_for_selector(".envrow")
        wait(page)
        for step in before:
            step(page)
        wait(page)
        if other:
            other()
        held = path.read_bytes()
        del LOG[:]
        WRITES[0] = 0
        page.locator(".savebar [data-save]").click()
        if act:
            end = time.monotonic() + 90
            while WRITES[0] < during and time.monotonic() < end:
                page.wait_for_timeout(50)
            page.wait_for_timeout(200)
            LOG.append("ACT")
            act(page)
            LOG.append("ACTED")
        wait(page, 4000)
        print(f"=== {label}")
        print("  calls:", " ".join(LOG))
        show(page)
        print("  file changed by the Save:", path.read_bytes() != held)
        print("  file list:", machines())
        twin.unlink(missing_ok=True)
        if page.locator(".savebar [data-save]:not([disabled])").count():
            page.locator(".savebar [data-save]").click()
            wait(page, 4000)
            print("  -- after the next Save")
            show(page)
            print("  file list:", machines())
        else:
            print("  -- no Save to click")
path.write_bytes(ROOT_FILE.encode())
twin.unlink(missing_ok=True)
