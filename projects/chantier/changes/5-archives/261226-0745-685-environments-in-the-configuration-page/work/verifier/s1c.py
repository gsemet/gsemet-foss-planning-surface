# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""The calls a Save makes and what the page shows after each moment."""

import json
import sys
import time

from lib import board, dock, put, root_file, rows

url, name = sys.argv[1], sys.argv[2]
T = [time.time()]


def at():
    return round(time.time() - T[0], 2)


calls = {}


def sent(payload):
    f = json.loads(payload)
    if f.get("t") == "call" and f["op"].startswith("config"):
        calls[f["id"]] = f["op"]
        a = f["args"]
        print(at(), "->", f["id"], f["op"], "dry" if a.get("dry_run") else "",
              [(c["key"], str(c["value"])[:60]) for c in a.get("changes", [])])


def got(payload):
    f = json.loads(payload)
    if f.get("t") == "result" and f.get("id") in calls:
        d = f.get("data") or {}
        view = d.get("view", d)
        envs = (view.get("surface") or {}).get("environments")
        print(at(), "<-", f["id"], f.get("status"), "slots0:", envs and envs[0]["slots"],
              d.get("error", ""))


def hook(ws):
    ws.on("framesent", sent)
    ws.on("framereceived", got)


from playwright.sync_api import Page  # noqa: E402

original_goto = Page.goto


def goto(self, *a, **k):
    self.on("websocket", hook)
    return original_goto(self, *a, **k)


Page.goto = goto

with board(url, name, height=1500) as page:
    print(at(), "file slots:", root_file(name).read_text("utf-8").split("slots: ")[2].split()[0])
    print(at(), "row0:", rows(page)[0])
    for slots in ("8", "3"):
        print(at(), "typing", slots)
        put(page, 0, "slots", slots)
        print(at(), "dock:", dock(page)["bar"], dock(page)["notes"])
        if page.locator("[data-save]").count():
            print(at(), "click Save")
            page.locator("[data-save]").click()
        for _ in range(6):
            page.wait_for_timeout(1500)
            d = dock(page)
            print(at(), "row0:", rows(page)[0].split(" | ")[2], "bar:", d["bar"], d["notes"])
