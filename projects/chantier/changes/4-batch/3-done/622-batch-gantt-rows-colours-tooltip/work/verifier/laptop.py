# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""Laptop 1400x860: rows, colours, tooltip, clicks and keys, no lane. `laptop.py <url>`."""

import sys

sys.dont_write_bytecode = True
import common as c
from playwright.sync_api import sync_playwright

URL = sys.argv[1]
TIP = """() => { const t = document.querySelector('.gt-tip');
  const box = document.querySelector('[data-scroll="gantt"]').getBoundingClientRect();
  if (t.hidden) return null;
  const r = t.getBoundingClientRect();
  return { n: document.querySelectorAll('.gt-tip').length, role: t.getAttribute('role'),
    lines: [...t.children].map((e) => e.textContent), head: [...t.children[0].childNodes].map((n) => n.textContent).filter((s) => s.trim()),
    inWindow: r.left >= 0 && r.top >= 0 && r.right <= innerWidth && r.bottom <= innerHeight,
    inBox: r.left >= box.left - .5 && r.right <= box.right + .5 && r.top >= box.top - .5 && r.bottom <= box.bottom + .5,
    rect: [r.left, r.top, r.right, r.bottom].map(Math.round) }; }"""
# A point of the part that is the topmost thing there.
POINT = """(part) => { const el = document.querySelector(`[data-part="${part}"]`);
  el.scrollIntoView({ block: 'nearest', inline: 'nearest' });
  const r = el.getBoundingClientRect();
  for (const fx of [.5, .25, .75, .1, .9]) for (const fy of [.5, .75, .25]) {
    const x = r.left + r.width * fx, y = r.top + r.height * fy;
    const top = document.elementFromPoint(x, y);
    if (top?.closest('[data-part]') === el) return { x, y, rect: [r.left, r.top, r.right, r.bottom].map(Math.round) };
  }
  return null; }"""


def hhmm(iso):
    return iso[11:16]


def minutes(a, b):
    import datetime as d

    return int((d.datetime.fromisoformat(b) - d.datetime.fromisoformat(a)).total_seconds() // 60)


def dur(m):
    return "under 1 min" if m < 1 else f"{m} min" if m < 60 else f"{m // 60} h {m % 60:02d}"


def resolved(page, token, prop="color"):
    return page.evaluate(
        """([t, p]) => { const e = document.createElement('span'); e.style[p] = `var(${t})`;
        document.querySelector('.batch').append(e); const v = getComputedStyle(e)[p]; e.remove(); return v; }""",
        [token, prop],
    )


def panel_open(page):
    return page.locator('[data-key^="file-"]').count() > 0


def rows(page):
    got = page.eval_on_selector_all(
        ".gt-row",
        """els => els.map(r => { const h = r.querySelector('.gt-head'), n = r.querySelector('.gt-name');
          const hr = h.getBoundingClientRect(), nr = n.getBoundingClientRect(), rr = r.getBoundingClientRect();
          return { id: r.dataset.id, h: rr.height, rowW: Math.round(rr.width), nameW: Math.round(nr.width),
            head: [...h.children].map(e => e.className + ':' + e.textContent.trim()),
            twoLines: nr.top >= hr.bottom, kids: r.children.length,
            cut: n.scrollWidth > n.clientWidth, ws: getComputedStyle(n).whiteSpace, ell: getComputedStyle(n).textOverflow,
            full: n.title === n.textContent, side: getComputedStyle(r).borderLeftWidth + ' ' + getComputedStyle(r).borderRightWidth,
            stage: /1-pending|2-actives|3-done/.test(r.textContent) }; })""",
    )
    for r in got:
        print("  row", r)
    print("  cards in labels:", page.locator(".gt-labels .card").count())


def colours(page):
    gantt = page.evaluate(
        """() => Object.fromEntries([...document.querySelectorAll('.gt-svg .seg')].map(s => [s.dataset.part,
          { cls: s.getAttribute('class'), ink: getComputedStyle(s).color, stroke: getComputedStyle(s).stroke, fill: s.classList.contains('open') ? s.getAttribute('fill') : getComputedStyle(s).fill }]))"""
    )
    marks = page.evaluate(
        """() => [...document.querySelectorAll('.gt-svg .mark, .gt-svg .cross')].map(e => [e.dataset.part, e.getAttribute('class'), getComputedStyle(e).color])"""
    )
    return gantt, marks


with sync_playwright() as pw:
    browser = pw.chromium.launch()
    ctx, page = c.open_page(browser, URL)
    batch = c.seen["batch"]
    crs = {cr["cr"]: cr for cr in batch["crs"]}
    now = c.seen["now"]

    print("== rows")
    rows(page)

    print("== hint:", page.locator(".gt-frame .vhint").inner_text())
    print(
        "== svg titles:",
        page.locator(".gt-svg title").count(),
        "aria-hidden:",
        page.locator(".gt-svg").get_attribute("aria-hidden"),
        "focusables in svg:",
        page.locator(".gt-svg [tabindex], .gt-svg a, .gt-svg button").count(),
    )

    print("== PR links")
    print("  --link", resolved(page, "--link"))
    for a in page.eval_on_selector_all(
        "a.gt-pr",
        "els => els.map(a => [a.textContent, getComputedStyle(a).color, a.href.slice(-12), a.target, a.rel])",
    ):
        print("  ", a)

    print("== colours (gantt)")
    gantt, marks = colours(page)
    for part, v in gantt.items():
        print("  ", part, v)
    for m in marks:
        print("   mark", m)
    for token in ("--state-merged", "--state-queued", "--ink3", "--line"):
        print("  ", token, resolved(page, token))

    print("== tooltip on hover")
    words = {}
    for cr in crs:
        words[cr] = page.locator(f'.gt-row[data-id="{cr}"] .sbw').inner_text()
    state_word = {
        "working": "working", "draft": "PR in draft", "blocked": "blocked", "ready": "ready to merge",
        "merged": "merged", "queued": "queued",
    }
    for part in page.eval_on_selector_all("[data-part]", "els => els.map(e => e.dataset.part)"):
        cr, which = part.split(":")
        times = crs[cr]["times"]
        pt = page.evaluate(POINT, part)
        if not pt:
            print("  ", part, "NO TOPMOST POINT")
            continue
        page.mouse.move(pt["x"], pt["y"])
        tip = page.evaluate(TIP)
        if which == "cross":
            want = [cr + "Not started"]
        elif which == "end":
            want = [cr + state_word[crs[cr]["state"]], "Ended " + hhmm(times["ended_at"])]
        else:
            s = times["segments"][int(which)]
            word = words[cr] if s["to"] is None else state_word[s["state"]]
            want = [
                cr + word,
                f"{hhmm(s['from'])} – {hhmm(s['to']) if s['to'] else 'now'}",
                "Lasted " + dur(minutes(s["from"], s["to"] or now)),
            ]
        ok = tip and tip["lines"] == want and tip["inWindow"] and tip["inBox"]
        print("  ", part, "OK" if ok else "BAD", tip and (tip["lines"], tip["rect"], tip["role"], tip["n"]), "part", pt["rect"], "" if ok else f"want {want}")

    print("== closing")
    pt = page.evaluate(POINT, "CR-142:0")
    page.mouse.move(pt["x"], pt["y"])
    page.mouse.move(pt["x"], pt["y"] + 22)
    print("   move to empty area:", page.evaluate(TIP))
    page.mouse.move(pt["x"], pt["y"])
    page.mouse.move(700, 20)
    print("   move out of the Gantt:", page.evaluate(TIP))
    page.mouse.click(pt["x"], pt["y"])
    page.wait_for_timeout(500)
    print("   click on a part: tip", page.evaluate(TIP)["lines"], "panel", panel_open(page))
    page.mouse.move(pt["x"], pt["y"] + 22)
    page.mouse.click(pt["x"], pt["y"] + 22)
    print("   click elsewhere:", page.evaluate(TIP))
    page.mouse.move(pt["x"], pt["y"])
    page.set_viewport_size({"width": 1300, "height": 800})
    page.wait_for_timeout(500)
    print("   after a resize redraw, same part:", page.evaluate(TIP))
    page.set_viewport_size(c.PC)
    page.wait_for_timeout(500)
    page.locator('[data-zoom="in"]').click()
    page.locator('[data-zoom="in"]').click()
    page.wait_for_timeout(300)
    print("   after zoom clicks (pointer on the button):", page.evaluate(TIP))
    for part in ("CR-141:0", "CR-149:1", "CR-147:cross"):
        pt = page.evaluate(POINT, part)
        page.mouse.move(pt["x"], pt["y"])
        tip = page.evaluate(TIP)
        print("   zoomed", part, tip and (tip["lines"][0], tip["inWindow"], tip["inBox"], tip["rect"]), "part", pt["rect"])
    ctx.close()

    print("== keyboard: tab order inside the Gantt")
    ctx, page = c.open_page(browser, URL)
    page.locator('[data-scroll="gantt"]').focus()
    walked = []
    for _ in range(18):
        page.keyboard.press("Tab")
        walked.append(
            page.evaluate(
                "() => { const e = document.activeElement; return e.closest('.gt') ? (e.closest('svg') ? 'SVG ' : '') + (e.dataset.key || e.tagName) : 'out' }"
            )
        )
        if walked[-1] == "out":
            break
    print("  ", walked)
    ctx.close()

    print("== row and PR link, click and keys")

    def trial(name, act):
        ctx, page = c.open_page(browser, URL)
        pages = []
        ctx.on("page", lambda p: pages.append(p.url))
        act(page)
        page.wait_for_timeout(1200)
        title = page.locator("aside, .panel").first.inner_text()[:80].replace("\n", " ") if panel_open(page) else ""
        print(f"   {name}: panel {panel_open(page)} new tabs {len(ctx.pages) - 1} {title!r}")
        ctx.close()

    link = '[data-key="gantt-pr-CR-142"]'
    row = '[data-key="gantt-open-c:CR-142"]'
    trial("click row title", lambda p: p.locator(row + " .gt-name").click())
    trial("click row badge", lambda p: p.locator(row + " .sb").click())
    trial("click row chip", lambda p: p.locator(row + " .tag.cr").click())
    trial("Enter on row", lambda p: (p.locator(row).focus(), p.keyboard.press("Enter")))
    trial("Space on row", lambda p: (p.locator(row).focus(), p.keyboard.press("Space")))
    trial("click PR number", lambda p: p.locator(link).click())
    trial("Enter on PR number", lambda p: (p.locator(link).focus(), p.keyboard.press("Enter")))
    trial("Tab from row to PR then Enter", lambda p: (p.locator(row).focus(), p.keyboard.press("Tab"), p.keyboard.press("Enter")))

    print("== no lane")
    for name, edit in (
        ("CR-142 and CR-145 removed from timeline.lanes", lambda b: b["timeline"].update(lanes=[l for l in b["timeline"]["lanes"] if l["unit"] not in ("CR-142", "CR-145")])),
        ("no timeline", lambda b: b.pop("timeline", None)),
    ):
        ctx, page = c.open_page(browser, URL, edit=edit)
        gantt, marks = colours(page)
        print("  ", name, "--ink3", resolved(page, "--ink3"), "--line", resolved(page, "--line"))
        for part, v in gantt.items():
            if part.split(":")[0] in ("CR-142", "CR-143", "CR-145"):
                print("     ", part, v)
        print("      patterns", page.eval_on_selector_all(".gt-svg pattern", "els => els.map(p => [p.id, getComputedStyle(p.children[0]).fill, getComputedStyle(p.children[1]).stroke])"))
        print("      marks", marks)
        ctx.close()

    print("== Timeline lanes (same board)")
    ctx, page = c.open_page(browser, URL)
    gantt, _ = colours(page)
    page.locator('[data-key$="timeline"], [role="tab"]:has-text("Timeline")').first.click()
    page.wait_for_selector(".tl .lane[data-lane]")
    c.ds.settle(page)
    lanes = page.eval_on_selector_all(
        ".tl .lane[data-lane]",
        "els => els.map(e => ({ i: +e.dataset.lane, cls: e.className, ink: getComputedStyle(e).color }))",
    )
    units = [l["unit"] for l in c.seen["batch"]["timeline"]["lanes"]]
    for lane in lanes:
        unit = units[lane["i"]]
        inks = {v["ink"] for p, v in gantt.items() if p.split(":")[0] == unit}
        print("  ", unit, lane["cls"], lane["ink"], "gantt", inks, "SAME" if inks == {lane["ink"]} else ("-" if not inks else "DIFF"))
    ctx.close()
    print("errors", c.errors)
    browser.close()
