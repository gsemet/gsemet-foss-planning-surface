# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""C2 at the head: s8.py's four actions during a Save, each config call and answer timed, waited for
until no call is out, then a second Save and the file's list. `python s10.py <url> <name>`."""

import json
import sys
import time

from lib import board, dock, put, root_file, rows, wait
from setup_text import ROOT_FILE

url, name = sys.argv[1], sys.argv[2]
path = root_file(name)
LOG = []
IDS = {}
T0 = [time.monotonic()]


def stamp():
    return f"{time.monotonic() - T0[0]:5.1f}s"


def watch(ws):
    def sent(payload):
        f = json.loads(payload)
        if f.get("t") == "call" and f["op"].startswith("config"):
            args = f.get("args") or f.get("params") or {}
            kind = f["op"] if f["op"] != "config.put" else ("dry" if args.get("dry_run") else "WRITE")
            IDS[f["id"]] = kind
            LOG.append(f"{stamp()} {kind}>")

    def got(payload):
        f = json.loads(payload)
        if f.get("t") == "result" and f.get("id") in IDS:
            LOG.append(f"{stamp()} <{IDS.pop(f['id'])}")

    ws.on("framesent", sent)
    ws.on("framereceived", got)


def note(page):
    el = page.locator(".envrow").nth(1).locator('[data-field="about"]')
    el.fill("typed during the save")
    el.press("Tab")


def remove(page):
    page.locator(".envrow").nth(2).locator("[data-env-rm]").click()


def mark(page):
    page.locator(".envrow").nth(1).locator("[data-env-main]").check()


def add(page):
    page.locator("[data-env-add]").click()
    page.keyboard.type("Rig")
    page.keyboard.press("Tab")
    page.keyboard.press("Tab")
    page.keyboard.type("2")
    page.keyboard.press("Tab")


def rename(page):
    el = page.locator(".envrow").nth(1).locator('[data-field="name"]')
    el.fill("Portable")
    el.press("Tab")


def show(page):
    for r in rows(page):
        print("  row:", r)
    d = dock(page)
    print("  bar:", d["bar"], d["notes"])


for label, act in (
    ("note typed", note), ("Remove", remove), ("mark", mark), ("Add", add), ("rename", rename)
):
    path.write_bytes(ROOT_FILE.encode())
    with board(url, name, height=1500) as page:
        page.on("websocket", watch)
        page.reload()
        page.wait_for_selector(".envrow")
        wait(page)
        put(page, 0, "slots", "9")
        page.wait_for_selector(".savebar [data-save]:not([disabled])")
        del LOG[:]
        T0[0] = time.monotonic()
        page.locator("[data-save]").click()
        page.wait_for_timeout(200)
        LOG.append(f"{stamp()} act: {label}")
        act(page)
        wait(page, 4000)
        print(f"== during the save: {label}")
        print("  calls:", "; ".join(LOG))
        show(page)
        held = path.read_text("utf-8")
        print("  file before the next Save: slots 9 written:", "slots: 9" in held,
              "| the action written:", [w for w in ("typed during", "Rig", "Portable") if w in held])
        page.locator(".savebar [data-save]").click()
        wait(page, 4000)
        print("  -- after the next Save")
        show(page)
        print("  file list:")
        for line in path.read_text("utf-8").split("environments:")[1].split("batch:")[0].splitlines():
            if line.strip():
                print("   |", line)
path.write_bytes(ROOT_FILE.encode())
