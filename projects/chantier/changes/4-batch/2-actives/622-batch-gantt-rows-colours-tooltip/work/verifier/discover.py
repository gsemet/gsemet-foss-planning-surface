# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""What the demo's Gantt holds: rows, parts, lanes. `discover.py <url>`."""

import json
import sys

sys.dont_write_bytecode = True
import common as c
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    browser = pw.chromium.launch()
    ctx, page = c.open_page(browser, sys.argv[1])
    batch = c.seen["batch"]
    for cr in batch["crs"]:
        t = cr["times"]
        print(cr["cr"], cr["state"], t.get("started_at"), t.get("ended_at"),
              [(s["state"], s["from"][11:19], (s["to"] or "open")[11:19]) for s in t.get("segments") or []],
              cr.get("pr", "")[-3:] if cr.get("pr") else None)
    print("now", c.seen.get("now"), "lanes", [lane["unit"] for lane in batch["timeline"]["lanes"]])
    print("parts", page.eval_on_selector_all("[data-part]", "els => els.map(e => e.dataset.part)"))
    print("errors", c.errors)
    browser.close()
