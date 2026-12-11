# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""CR-622 verifier: the Gantt tab in Chromium, base then head, laptop 1400x860 and phone 375x812."""

import json
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

sys.path.insert(0, str(Path(__file__).resolve().parent))
import board as B  # noqa: E402

EVIDENCE = Path(__file__).resolve().parent / "evidence"
BASE = B.SCRATCH / "base"


def say(label, value):
    print(f"{label}: {json.dumps(value, ensure_ascii=False)}")


def context(browser, size, drop=None):
    phone = size == "phone"
    ctx = browser.new_context(
        viewport=B.ds.SIZES[size], locale="en-US", timezone_id="UTC", color_scheme="light",
        reduced_motion="reduce", device_scale_factor=1, is_mobile=phone, has_touch=phone,
    )  # fmt: skip
    ctx.clock.set_fixed_time(B.ds.CLOCK)
    if drop is None:
        ctx.route_web_socket("**/api/v1/ws", B.ds.fix_board_socket)
    else:
        ctx.route_web_socket("**/api/v1/ws", dropping(drop))
    ctx.route("**/api/v1/call/board.get", B.ds.fix_board_call)
    ctx.route("https://github.com/**", lambda r: r.fulfill(status=200, body="stub PR page"))
    return ctx


def dropping(drop):
    """The socket passed through, with a lane (a unit) or the whole timeline taken out."""

    def walk(value, found):
        if isinstance(value, dict):
            timeline = value.get("timeline")
            if isinstance(timeline, dict) and "lanes" in timeline:
                found.append(1)
                if drop == "*":
                    del value["timeline"]
                else:
                    timeline["lanes"] = [x for x in timeline["lanes"] if x.get("unit") != drop]
            for item in value.values():
                walk(item, found)
        elif isinstance(value, list):
            for item in value:
                walk(item, found)

    def handler(ws):
        server = ws.connect_to_server()
        ws.on_message(lambda m: server.send(m))

        def from_server(message):
            if isinstance(message, str):
                frame = json.loads(message)
                found = []
                walk(frame, found)
                if found:
                    message = json.dumps(frame)
            ws.send(message)

        server.on_message(from_server)

    return handler


def open_page(ctx, url, tab, lang="en"):
    page = ctx.new_page()
    errors = []
    page.on("console", lambda m: m.type == "error" and errors.append(m.text))
    page.on("pageerror", lambda e: errors.append(str(e)))
    base = url.split("#", 1)[0]
    sep = "&" if "?" in base else "?"
    page.goto(f"{base}{sep}p=shop-api&v=batch&t={tab}&lang={lang}")
    page.wait_for_selector(".tl .blk, .gt-svg *", state="attached")
    B.ds.settle(page)
    page.errors = errors
    return page


ROWS = """() => [...document.querySelectorAll('.gt-labels [data-id]')].map((r) => {
  const box = (e) => e && e.getBoundingClientRect();
  const head = r.querySelector('.gt-head'), name = r.querySelector('.gt-name');
  const chip = r.querySelector('.tag.cr'), badge = r.querySelector('.sb, [class*="sb"]');
  const pr = r.querySelector('.gt-pr');
  const out = { id: r.dataset.id, h: Math.round(box(r).height * 10) / 10, w: Math.round(box(r).width) };
  if (!head) return out;
  const mid = (e) => Math.round(box(e).top + box(e).height / 2);
  return { ...out,
    lines: [...r.children].map((c) => c.className),
    head: [...head.children].map((c) => c.textContent.trim()),
    headMids: [...head.children].map(mid),
    nameBelowHead: box(name).top >= box(head).bottom - 0.5,
    nameFull: Math.round(box(name).width) === Math.round(box(r).width),
    nameLines: Math.round(box(name).height / parseFloat(getComputedStyle(name).lineHeight || 0) * 10) / 10,
    nameH: box(name).height, nameCut: name.scrollWidth > name.clientWidth,
    nameTitleIsText: name.title === name.textContent,
    chipClipped: chip.scrollWidth > chip.clientWidth,
    headOverflow: head.scrollWidth > head.clientWidth,
    prInRow: pr ? box(pr).right <= box(r).right + 0.5 : null,
    pr: pr ? [pr.tagName, pr.getAttribute('href'), pr.getAttribute('target')] : null,
    folderChip: /\\d-(pending|actives|done)/.test(head.textContent) };
})"""

COLOURS = """() => {
  const probe = (v) => { const e = document.createElement('i'); e.style.color = `var(${v})`;
    document.querySelector('.batch').appendChild(e); const c = getComputedStyle(e).color; e.remove(); return c; };
  const parts = [...document.querySelectorAll('.gt-svg [data-part]')].map((e) => ({
    part: e.dataset.part, cls: e.getAttribute('class'), color: getComputedStyle(e).color,
    stroke: getComputedStyle(e).stroke, fill: getComputedStyle(e).fill }));
  const hatches = [...document.querySelectorAll('.gt-svg pattern')].map((p) => ({ id: p.id,
    line: getComputedStyle(p.querySelector('.hatch')).stroke }));
  const tokens = Object.fromEntries(['--ink3','--line','--link','--state-merged','--state-queued',
    '--lane-1','--lane-2','--lane-3','--lane-4','--lane-5','--lane-6'].map((v) => [v, probe(v)]));
  return { parts, hatches, tokens, titles: document.querySelectorAll('.gt-svg title').length,
    segments: document.querySelectorAll('.gt-svg .seg').length };
}"""

LANES = """() => [...document.querySelectorAll('.tl .lane:not(.lead)')].map((l) => {
  const blk = l.querySelector('.blk');
  return { i: Number(l.dataset.lane), cls: l.className, color: getComputedStyle(l).color,
    blk: blk && getComputedStyle(blk).color, text: l.textContent.trim().slice(0, 60) };
})"""

TIP = """() => { const t = document.querySelector('.gt-tip');
  if (!t || t.hidden) return null;
  const r = t.getBoundingClientRect(), b = document.querySelector('[data-scroll="gantt"]').getBoundingClientRect();
  const inside = (o) => r.left >= o.left - 0.5 && r.right <= o.right + 0.5 && r.top >= o.top - 0.5 && r.bottom <= o.bottom + 0.5;
  return { text: t.innerText.replace(/\\n+/g, ' | '), role: t.getAttribute('role'),
    rect: [Math.round(r.left), Math.round(r.top), Math.round(r.right), Math.round(r.bottom)],
    inBox: inside(b), inWindow: inside({ left: 0, top: 0, right: document.documentElement.clientWidth, bottom: innerHeight }) };
}"""

# a point of the part that is really on screen (not under the sticky labels or another part)
POINT = """(part) => { const e = document.querySelector(`.gt-svg [data-part="${part}"]`); if (!e) return null;
  const r = e.getBoundingClientRect();
  for (let x = Math.max(r.left, 0) + 1; x < Math.min(r.right, innerWidth); x += 2) {
    for (const y of [r.top + r.height / 2, r.top + 3, r.bottom - 3]) {
      const hit = document.elementFromPoint(x, y);
      if (hit && hit.closest(`[data-part="${part}"]`)) {
        let x2 = x; while (x2 + 2 < Math.min(r.right, innerWidth) &&
          document.elementFromPoint(x2 + 2, y)?.closest(`[data-part="${part}"]`)) x2 += 2;
        return [(x + x2) / 2, y];
      } } }
  return null; }"""


def tip(page):
    page.wait_for_timeout(150)
    return page.evaluate(TIP)


def hover(page, part):
    point = page.evaluate(POINT, part)
    if point is None:
        return f"{part} not on screen"
    page.mouse.move(*point)
    return tip(page)


def panel_open(page):
    page.wait_for_timeout(600)
    return page.locator('[data-key^="file-"]').count() > 0


def fresh(ctx, url):
    page = open_page(ctx, url, "gantt")
    return page


def base_run(browser, url):
    print("=== BASE")
    for size in ("pc", "phone"):
        ctx = context(browser, size)
        page = open_page(ctx, url, "gantt")
        rows = page.evaluate(ROWS)
        say(f"base {size} row heights", {r["id"]: r["h"] for r in rows})
        say(f"base {size} svg titles", page.evaluate("document.querySelectorAll('.gt-svg title').length"))
        if size == "phone":
            page.screenshot(path=str(EVIDENCE / "before" / "batch-gantt-phone.png"), animations="disabled", caret="hide")
        ctx.close()


def head_run(browser, url, surface):
    print("=== HEAD, laptop")
    ctx = context(browser, "pc")
    page = open_page(ctx, url, "gantt")
    rows = page.evaluate(ROWS)
    for row in rows:
        say("pc row", row)
    colours = page.evaluate(COLOURS)
    say("pc svg titles / segments", [colours["titles"], colours["segments"]])
    say("tokens", colours["tokens"])
    for part in colours["parts"]:
        say("part", part)
    say("hatches", colours["hatches"])
    say("pr link colour/decoration", page.evaluate(
        "(() => { const s = getComputedStyle(document.querySelector('a.gt-pr')); return [s.color, s.textDecorationLine]; })()"))
    say("other anchors on the batch page", page.evaluate(
        "[...document.querySelectorAll('a')].filter(a => !a.matches('.gt-pr')).slice(0,12).map(a => [a.className, getComputedStyle(a).color, getComputedStyle(a).textDecorationLine])"))

    tl = open_page(ctx, url, "timeline")
    lanes = tl.evaluate(LANES)
    for lane in lanes:
        say("timeline lane", lane)
    tl.close()
    page.close()

    print("=== HEAD, laptop tooltips")
    page = open_page(ctx, url, "gantt")
    say("tip before any hover", tip(page))
    for part in ("CR-142:0", "CR-142:1", "CR-141:0", "CR-141:1", "CR-141:end", "CR-147:cross", "CR-149:0", "CR-149:1", "CR-145:0", "CR-146:1"):
        say(f"hover {part}", hover(page, part))
    hover(page, "CR-142:0")
    page.screenshot(path=str(EVIDENCE / "after" / "batch-gantt-tooltip-pc.png"), animations="disabled", caret="hide")
    page.mouse.move(700, 120)
    say("mouse left the part (outside the Gantt)", tip(page))
    hover(page, "CR-142:0")
    row = page.locator('.gt-labels [data-id="CR-145"]').bounding_box()
    page.mouse.move(row["x"] + 20, row["y"] + 10)
    say("mouse left the part (onto a row)", tip(page))
    point = page.evaluate(POINT, "CR-143:0")
    page.mouse.click(*point)
    say("click on a segment", tip(page))
    say("a segment click opens no panel", not panel_open(page))
    page.mouse.click(300, 200)
    say("then a click elsewhere", tip(page))
    say("focusable elements inside the svg", page.evaluate(
        "document.querySelectorAll('.gt-svg [tabindex], .gt-svg a, .gt-svg button').length"))
    say("svg aria-hidden", page.get_attribute(".gt-svg", "aria-hidden"))

    # a redraw by a resize: the tooltip stays on the same part
    hover(page, "CR-142:0")
    page.set_viewport_size({"width": 1300, "height": 860})
    page.wait_for_timeout(600)
    say("after a resize redraw", tip(page))
    page.set_viewport_size(B.ds.SIZES["pc"])
    page.wait_for_timeout(600)

    # a live redraw from a real change of the record: same part kept, a part that is gone closes
    record = surface / "projects" / "shop-api" / "changes" / "4-batch" / "batch.json"
    hover(page, "CR-142:0")
    data = json.loads(record.read_text(encoding="utf-8"))
    for cr in data["crs"]:
        if cr["id"] == "CR-143":
            cr["title"] = "Live redraw marker"
    record.write_text(json.dumps(data, indent=2), encoding="utf-8")
    page.wait_for_selector("text=Live redraw marker", timeout=30000)
    page.wait_for_timeout(500)
    say("after a live redraw (another CR's title changed)", tip(page))
    say("tooltip on a cross before it goes", hover(page, "CR-147:cross"))
    data["crs"] = [cr for cr in data["crs"] if cr["id"] != "CR-147"]
    record.write_text(json.dumps(data, indent=2), encoding="utf-8")
    page.wait_for_selector('.gt-labels [data-id="CR-147"]', state="detached", timeout=30000)
    page.wait_for_timeout(500)
    say("after a live redraw that removes that CR", page.evaluate(TIP))
    say("console errors (tooltips)", page.errors)
    page.close()

    print("=== HEAD, laptop zoom")
    page = open_page(ctx, url, "gantt")
    plus = page.get_by_role("button", name="+", exact=True)
    zoom = page.locator('[data-scroll="gantt"]').locator("xpath=..").locator(".vbar button").last
    for _ in range(4):
        if zoom.is_enabled():
            zoom.click()
            page.wait_for_timeout(200)
    say("box scroll after zoom", page.evaluate(
        "(() => { const b = document.querySelector('[data-scroll=\"gantt\"]'); return [b.scrollLeft, b.scrollWidth, b.clientWidth]; })()"))
    for left in (0, 600, 100000):
        page.evaluate(f"document.querySelector('[data-scroll=\"gantt\"]').scrollLeft = {left}")
        page.wait_for_timeout(200)
        for part in ("CR-141:0", "CR-142:0", "CR-143:1", "CR-149:1"):
            say(f"zoomed, scrollLeft {left}, hover {part}", hover(page, part))
    say("console errors (zoom)", page.errors)
    page.close()

    print("=== HEAD, laptop row and PR link")
    page = open_page(ctx, url, "gantt")
    say("panel before", panel_open(page))
    page.locator('.gt-labels [data-id="CR-142"] .gt-name').click()
    say("click on a row opens the folder", panel_open(page))
    say("panel text", page.evaluate("document.body.innerText.includes('142-persistent-cart')"))
    page.close()
    page = open_page(ctx, url, "gantt")
    page.locator('.gt-labels [data-id="CR-142"]').focus()
    page.keyboard.press("Enter")
    say("Enter on a focused row opens the folder", panel_open(page))
    page.close()
    for action in ("click", "Enter"):
        page = open_page(ctx, url, "gantt")
        link = page.locator('.gt-labels [data-id="CR-142"] a.gt-pr')
        with ctx.expect_page(timeout=10000) as popup:
            if action == "click":
                link.click()
            else:
                link.focus()
                page.keyboard.press("Enter")
        say(f"PR number, {action}: new tab", popup.value.url)
        say(f"PR number, {action}: folder panel opened", panel_open(page))
        popup.value.close()
        page.close()
    ctx.close()

    print("=== HEAD, phone")
    for lang in ("en", "fr"):
        ctx = context(browser, "phone")
        page = open_page(ctx, url, "gantt", lang)
        for row in page.evaluate(ROWS):
            say(f"phone {lang} row", row)
        say(f"phone {lang} label column", page.evaluate("document.querySelector('.gt-labels').getBoundingClientRect().width"))
        page.screenshot(path=str(EVIDENCE / "after" / f"batch-gantt-phone{'' if lang == 'en' else '-fr'}.png"), animations="disabled", caret="hide")
        ctx.close()
    ctx = context(browser, "phone")
    page = open_page(ctx, url, "gantt")
    page.locator('[data-scroll="gantt"]').scroll_into_view_if_needed()
    page.wait_for_timeout(300)
    for part in ("CR-142:0", "CR-141:end", "CR-142:1"):
        point = page.evaluate(POINT, part)
        if point is None:
            box = "document.querySelector('[data-scroll=\"gantt\"]')"
            page.evaluate(f"{box}.scrollLeft = {box}.scrollWidth")
            page.wait_for_timeout(300)
            point = page.evaluate(POINT, part)
        if point is None:
            say(f"phone tap {part}", "not on screen")
            continue
        page.touchscreen.tap(*point)
        say(f"phone tap {part}", tip(page))
        if part == "CR-142:0":
            page.screenshot(path=str(EVIDENCE / "after" / "batch-gantt-tooltip-phone.png"), animations="disabled", caret="hide")
        page.touchscreen.tap(200, 30)
        say(f"phone tap elsewhere after {part}", tip(page))
    point = page.evaluate(POINT, "CR-142:1")
    page.touchscreen.tap(*point)
    row = page.locator('.gt-labels [data-id="CR-143"] .tag.cr').bounding_box()
    say("phone tip open", tip(page) is not None)
    say("phone panel before", panel_open(page))
    page.touchscreen.tap(row["x"] + 2, row["y"] + 2)
    say("phone tap on a row: tip", tip(page))
    say("phone tap on a row: folder panel", panel_open(page))
    say("console errors (phone)", page.errors)
    ctx.close()

    print("=== HEAD, French laptop and 700px")
    for width in (1400, 700):
        ctx = context(browser, "pc")
        page = open_page(ctx, url, "gantt", "fr")
        page.set_viewport_size({"width": width, "height": 860})
        page.wait_for_timeout(500)
        rows = page.evaluate(ROWS)
        say(f"fr {width}: column", page.evaluate("document.querySelector('.gt-labels').getBoundingClientRect().width"))
        say(f"fr {width}: rows with a clipped CR chip, overflowing head or PR out of the row",
            [r["id"] for r in rows if r["chipClipped"] or r["headOverflow"] or r["prInRow"] is False])
        say(f"fr {width}: head texts", {r["id"]: r["head"] for r in rows})
        say(f"fr {width}: tooltips", [hover(page, p) for p in ("CR-142:0", "CR-141:end", "CR-146:1")])
        say(f"fr {width}: hint", page.get_attribute(".gt-frame .vhint", "title"))
        ctx.close()

    print("=== HEAD, no lane")
    for drop in ("CR-143", "*"):
        ctx = context(browser, "pc", drop=drop)
        page = open_page(ctx, url, "gantt")
        colours = page.evaluate(COLOURS)
        say(f"without {drop}: --ink3 / --line", [colours["tokens"]["--ink3"], colours["tokens"]["--line"]])
        for part in colours["parts"]:
            if part["cls"].startswith("seg"):
                say(f"without {drop}", [part["part"], part["cls"], part["color"], part["stroke"], part["fill"]])
        say(f"without {drop}: hatches", colours["hatches"])
        if drop != "*":
            tl = open_page(ctx, url, "timeline")
            for lane in tl.evaluate(LANES):
                say(f"timeline without {drop}", [lane["cls"], lane["color"], lane["text"][:20]])
            tl.close()
        say(f"without {drop}: console errors", page.errors)
        ctx.close()


def main():
    (EVIDENCE / "before").mkdir(parents=True, exist_ok=True)
    (EVIDENCE / "after").mkdir(parents=True, exist_ok=True)
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        with B.board(BASE, "base-surface") as (url, _):
            base_run(browser, url)
        with B.board(B.PR_TREE, "head-surface") as (url, surface):
            head_run(browser, url, surface)
        browser.close()


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
