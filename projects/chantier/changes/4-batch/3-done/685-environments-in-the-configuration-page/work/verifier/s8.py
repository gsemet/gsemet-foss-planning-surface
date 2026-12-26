# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""C2: what is done to the section while a Save is in flight: a typed field, "Remove", the mark,
"Add". The config calls the page sends are listed."""

import json
import sys

from lib import board, dock, put, root_file, rows, wait
from setup_text import ROOT_FILE

url, name = sys.argv[1], sys.argv[2]
path = root_file(name)
SENT = []


def watch(ws):
    def sent(payload):
        f = json.loads(payload)
        if f.get("t") == "call" and f["op"] == "config.put":
            args = f.get("args") or f.get("params") or {}
            SENT.append("dry" if args.get("dry_run") else "WRITE")

    ws.on("framesent", sent)


def note(page):
    page.locator(".envrow").nth(1).locator('[data-field="about"]').fill("typed during the save")
    page.locator(".envrow").nth(1).locator('[data-field="about"]').press("Tab")


def remove(page):
    page.locator(".envrow").nth(2).locator("[data-env-rm]").click()


def mark(page):
    page.locator(".envrow").nth(1).locator("[data-env-main]").check()


def add(page):
    page.locator("[data-env-add]").click()
    page.keyboard.type("Rig")


for label, act in (("note typed", note), ("Remove", remove), ("mark", mark), ("Add", add)):
    path.write_bytes(ROOT_FILE.encode())
    with board(url, name, height=1500) as page:
        watch_list = []
        page.on("websocket", watch)
        page.reload()
        page.wait_for_selector(".envrow")
        wait(page)
        put(page, 0, "slots", "9")
        page.wait_for_selector(".savebar [data-save]:not([disabled])")
        del SENT[:]
        page.locator("[data-save]").click()
        page.wait_for_timeout(200)
        act(page)
        page.wait_for_timeout(9000)
        print(f"== during the save: {label}")
        print("  config.put sent from the Save click:", SENT)
        for r in rows(page):
            print("  row:", r)
        print("  bar:", dock(page)["bar"], dock(page)["notes"])
path.write_bytes(ROOT_FILE.encode())
