# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""The cut CR id through the board's own snapshot, a framed tooltip picture, and live redraws from
changes of the scratch project's files. `redraw.py <url> <scratch surface> <evidence folder>`."""

import json
import sys

sys.dont_write_bytecode = True
from pathlib import Path

import common as c
from playwright.sync_api import sync_playwright

URL, BATCH = sys.argv[1], Path(sys.argv[2]) / "projects" / "shop-api" / "changes" / "4-batch"
OUT = Path(sys.argv[3])


def three_digits(batch):
    for cr in batch["crs"]:
        if cr["cr"] == "CR-142":
            cr.update(cr="CR-622", pr="https://github.com/example/shop-api/pull/648", readiness="ready to merge")


def take(cr, at):
    """The CR starts: its record turns working and the batch's events say it was taken."""
    record = json.loads((BATCH / "batch.json").read_text(encoding="utf-8"))
    for item in record["crs"]:
        if item["id"] == cr:
            item.update(status="working", updated=at, agent="a9f0", round=1)
            item.pop("waits", None)
    (BATCH / "batch.json").write_text(json.dumps(record, indent=1) + "\n", encoding="utf-8", newline="\n")
    with (BATCH / "events.jsonl").open("a", encoding="utf-8", newline="\n") as log:
        log.write(json.dumps({"t": at, "actor": "foreman", "kind": "take", "cr": cr}) + "\n")


STATE = """() => { const t = document.querySelector('.gt-tip');
  return { tip: t.hidden ? null : [...t.children].map((e) => e.textContent),
    parts: [...document.querySelectorAll('[data-part^="CR-147"], [data-part^="CR-148"]')].map((e) => e.dataset.part) }; }"""


def centre(page, part):
    r = page.locator(f'[data-part="{part}"]').bounding_box()
    return r["x"] + r["width"] / 2, r["y"] + r["height"] / 2


with sync_playwright() as pw:
    browser = pw.chromium.launch()
    for lang in ("en",):
        ctx, page = c.open_page(browser, URL, size=c.PHONE, lang=lang, edit=three_digits)
        print("== phone, CR-622 #648 ready to merge from the snapshot:", page.evaluate(
            """() => { const r = document.querySelector('.gt-row[data-id="CR-622"]'), chip = r.querySelector('.tag.cr');
              return { word: r.querySelector('.sbw').textContent, pr: r.querySelector('.gt-pr').textContent,
                chip: chip.textContent, shown: chip.clientWidth, needs: chip.scrollWidth }; }"""))
        page.screenshot(path=str(OUT / "after" / "batch-gantt-phone-cut-id.png"), animations="disabled", caret="hide")
        ctx.close()

    ctx, page = c.open_page(browser, URL)
    page.mouse.move(*centre(page, "CR-142:0"))
    page.wait_for_timeout(300)
    page.locator(".gt-frame").screenshot(path=str(OUT / "after" / "batch-gantt-tooltip-frame.png"), animations="disabled", caret="hide")
    print("== framed picture", page.evaluate(STATE)["tip"])
    ctx.close()

    # two pages: a pointer on the cross that will go, a touch on the cross of the other CR
    ctx, page = c.open_page(browser, URL)
    tctx, phone = c.open_page(browser, URL, size=c.PHONE)
    kctx, keep = c.open_page(browser, URL)
    page.mouse.move(*centre(page, "CR-147:cross"))
    phone.locator('[data-part="CR-147:cross"]').evaluate("e => e.scrollIntoView({block: 'center', inline: 'nearest'})")
    phone.touchscreen.tap(*centre(phone, "CR-147:cross"))
    keep.mouse.move(*centre(keep, "CR-145:0"))
    print("== before the change: pointer", page.evaluate(STATE), "\n   touch", phone.evaluate(STATE), "\n   other part", keep.evaluate(STATE))
    take("CR-147", "2026-06-18T10:20:00Z")
    for p in (page, phone, keep):
        p.wait_for_selector('[data-part="CR-147:cross"]', state="detached", timeout=30000)
        p.wait_for_timeout(500)
    print("== after CR-147 starts: pointer", page.evaluate(STATE), "\n   touch", phone.evaluate(STATE), "\n   other part", keep.evaluate(STATE))
    page.mouse.move(*centre(page, "CR-148:cross"))
    print("== pointer on CR-148's cross", page.evaluate(STATE))
    take("CR-148", "2026-06-18T10:29:00Z")
    page.wait_for_selector('[data-part="CR-148:cross"]', state="detached", timeout=30000)
    page.wait_for_timeout(700)
    print("== after CR-148 starts away from the pointer:", page.evaluate(STATE))
    print("errors", c.errors)
    browser.close()
