# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""Live probe (CR-620): the filter and its caret, the scroll hold and the new-lines count (with
the pictures), the empty states, French, the 40 and 2000 limits, a batch that closes with the page
open, more than 15 projects, a refused project, and a number input on another page."""

from __future__ import annotations

import json
import re
import shutil
import sys
import threading
import time

from playwright.sync_api import sync_playwright

from probe_lib import (
    FEED, HERE, LIVE, SCRATCH, Board, check, count, done, lines, note, say, surface, wait_line,
)

SHOTS = HERE / "evidence" / "after"
BATCH = LIVE / "projects" / "shop-api" / "changes" / "4-batch"
INPUT = '[data-activity-filter]'
NEW = '[data-activity-new]'
CARD = ".inbox .home section.block"


def open_page(browser, board, project="shop-api", lang="en", phone=False, extra="", errors=None,
              wire=None, before=None):
    size = {"width": 375, "height": 812} if phone else {"width": 1400, "height": 860}
    ctx = browser.new_context(viewport=size, locale="en-US", is_mobile=phone, has_touch=phone)
    page = ctx.new_page()
    if errors is not None:
        page.on("pageerror", lambda e: errors.append(str(e)))
    if wire is not None:
        def seen(ws):
            ws.on("framesent", lambda f: wire.append("sent " + str(f)))
            ws.on("framereceived", lambda f: wire.append("got " + str(f)))
        page.on("websocket", seen)
    if before:
        before(page)
    sep = "&" if "?" in board.url else "?"
    page.goto(f"{board.url.split('#')[0]}{sep}p={project}&v=inbox&lang={lang}{extra}")
    page.wait_for_selector(f"{FEED} li")
    page.wait_for_timeout(1500)
    return page


def scroll_to(page, top: int) -> None:
    page.eval_on_selector(FEED, "(e, v) => { e.scrollTop = v; }", top)
    page.wait_for_timeout(400)


def view(page) -> dict:
    """What the reader sees: the scroll position and the lines inside the box."""
    return page.eval_on_selector(FEED, """e => {
        const box = e.getBoundingClientRect();
        const seen = [...e.children].filter(li => {
            const r = li.getBoundingClientRect(); return r.bottom > box.top && r.top < box.bottom; });
        return { top: e.scrollTop, first: seen[0]?.innerText, n: seen.length,
                 offset: seen[0] ? seen[0].getBoundingClientRect().top - box.top : null };
    }""")


def button(page) -> str:
    found = page.locator(NEW)
    return found.inner_text() if found.count() else ""


def wait_button(page, text: str, timeout=30.0) -> bool:
    end = time.monotonic() + timeout
    while time.monotonic() < end:
        if button(page) == text:
            return True
        page.wait_for_timeout(200)
    return False


def field(page) -> dict:
    return page.eval_on_selector(INPUT, """e => ({ value: e.value, start: e.selectionStart,
        end: e.selectionEnd, focus: document.activeElement === e })""")


def type_filter(page, text: str) -> None:
    page.fill(INPUT, text)
    page.wait_for_timeout(300)


def hold_and_count(browser, board, errors, phone: bool) -> None:
    size = "phone" if phone else "pc"
    say(f"\n== scroll hold and new-lines count, {size}")
    page = open_page(browser, board, phone=phone, errors=errors)
    check(f"{size}: no new-lines button at the top", button(page) == "")
    scroll_to(page, 150)
    before = view(page)
    note(f"HOLD-{size}-1 note while reading down")
    ok = wait_button(page, "1 new line")
    check(f"{size}: one line waits: '1 new line'", ok, button(page))
    board.idea(f"hold-{size}-2")
    ok = wait_button(page, "2 new lines")
    check(f"{size}: two lines wait: '2 new lines'", ok, button(page))
    after = view(page)
    check(f"{size}: what is read did not move", before == after,
          {"top": (before["top"], after["top"]), "offset": (before["offset"], after["offset"]),
           "same first line": before["first"] == after["first"]})
    check(f"{size}: the waiting lines are not in the list", count(page, f"HOLD-{size}-1") == 0)
    page.locator(CARD).screenshot(path=str(SHOTS / f"new-lines-{size}.png"))
    page.locator(NEW).click()
    page.wait_for_timeout(500)
    got = lines(page)
    check(f"{size}: the button goes to the top and clears the count",
          view(page)["top"] == 0 and button(page) == "")
    check(f"{size}: the waiting lines are now at the top, newest first",
          f"hold-{size}-2" in got[0] and f"HOLD-{size}-1" in got[1], got[:2])
    scroll_to(page, 150)
    note(f"HOLD-{size}-3 again")
    check(f"{size}: it counts again", wait_button(page, "1 new line"), button(page))
    scroll_to(page, 0)
    check(f"{size}: back at the top by hand, the count clears and the line shows",
          button(page) == "" and count(page, f"HOLD-{size}-3") == 1)
    wide = page.evaluate("""() => ({ page: document.documentElement.scrollWidth,
        view: document.documentElement.clientWidth,
        list: document.querySelector('[data-scroll="activity"]').scrollWidth,
        box: document.querySelector('[data-scroll="activity"]').clientWidth })""")
    check(f"{size}: no sideways scroll", wide["page"] <= wide["view"] and wide["list"] <= wide["box"],
          wide)
    page.context.close()


def filtering(browser, board, errors) -> None:
    say("\n== filter and caret")
    page = open_page(browser, board, errors=errors)
    total = len(lines(page))
    for text, why in (("cr-145", "CR, any case"), ("CHIEF-of", "who"), ("express date", "event text"),
                      ("shop-api", "project"), ("<b>", "markup characters")):
        type_filter(page, text)
        got = lines(page)
        if why == "project":
            check(f"filter '{text}' ({why}): every line of the project", len(got) == total, len(got))
        elif why == "markup characters":
            check(f"filter '{text}' ({why}): no match on tag names of the markup",
                  got == ["No line matches the filter"], got[:2])
        else:
            check(f"filter '{text}' ({why}): only lines that hold it",
                  0 < len(got) < total and all(text.lower() in x.lower() for x in got),
                  f"{len(got)} of {total}")
    type_filter(page, "zzz nothing")
    check("no match says so", lines(page) == ["No line matches the filter"], lines(page))
    page.locator(CARD).screenshot(path=str(SHOTS / "filter-no-match.png"))
    type_filter(page, "")
    check("an empty filter shows all", len(lines(page)) == total, len(lines(page)))

    # the caret, in the middle of the text, while a line arrives
    page.click(INPUT)
    page.keyboard.type("CR-15")
    page.keyboard.press("ArrowLeft")
    page.keyboard.press("ArrowLeft")
    start = field(page)
    note("CARET line while editing", cr="CR-145")
    page.wait_for_timeout(2500)
    board.idea("caret-j")
    page.wait_for_timeout(1500)
    check("caret and focus kept across redraws", field(page) == start, field(page))
    # selection kept too
    page.keyboard.press("Shift+ArrowLeft")
    page.keyboard.press("Shift+ArrowLeft")
    sel = field(page)
    note("CARET3 line while a selection")
    page.wait_for_timeout(2500)
    check("a selection is kept across a redraw", field(page) == sel, field(page))

    # typing while lines keep arriving
    type_filter(page, "")
    page.click(INPUT)
    stop = threading.Event()
    sent = []

    def feed():
        while not stop.is_set():
            note(f"BURST-{len(sent)} round burst")
            sent.append(1)

    thread = threading.Thread(target=feed)
    thread.start()
    page.keyboard.type("round burst", delay=500)
    stop.set()
    thread.join()
    page.wait_for_timeout(2500)
    got = field(page)
    check("typing while lines arrive: the text is what was typed, caret at its end",
          got["value"] == "round burst" and got["start"] == got["end"] == 11 and got["focus"],
          {**got, "lines written meanwhile": len(sent)})
    check("the filtered list holds the lines that arrived",
          len([x for x in lines(page) if "BURST-" in x]) == len(sent),
          (len([x for x in lines(page) if "BURST-" in x]), len(sent)))
    # the kind chips do not filter the card
    type_filter(page, "")
    n = len(lines(page))
    cards = page.locator(".inbox-list > *").count()
    page.locator("[data-ik]").first.click()
    page.wait_for_timeout(300)
    check("the kind chips do not filter the card",
          len(lines(page)) == n and page.locator(".inbox-list > *").count() != cards,
          (n, len(lines(page))))
    check("the filter is not written in the browser's storage",
          "round burst" not in page.evaluate("JSON.stringify(localStorage)"))
    page.context.close()


def limits(browser, board, errors) -> None:
    say("\n== 40 record events, 2000 lines, long unbroken text")
    events = BATCH / "events.jsonl"
    with events.open("a", encoding="utf-8", newline="\n") as f:
        for i in range(45):
            f.write(json.dumps({"t": f"2026-06-18T11:{i:02d}:00Z", "actor": "driver", "kind": "note",
                                "cr": "CR-144", "note": f"CAP-{i:02d}"}) + "\n")
    time.sleep(8)
    page = open_page(browser, board, phone=True, errors=errors)
    got = lines(page)
    check("a fresh page shows the last 40 record events", len(got) == 40
          and "CAP-44" in got[0] and "CAP-05" in got[-1], (len(got), got[0][-8:], got[-1][-8:]))
    note("LONG " + "x" * 400)
    wait_line(page, "LONG")
    wide = page.evaluate("""() => ({ page: document.documentElement.scrollWidth,
        view: document.documentElement.clientWidth,
        list: document.querySelector('[data-scroll="activity"]').scrollWidth,
        box: document.querySelector('[data-scroll="activity"]').clientWidth })""")
    check("375px: a 400-letter word wraps, no sideways scroll",
          wide["page"] <= wide["view"] and wide["list"] <= wide["box"], wide)
    model = page.evaluate("""async () => {
        const m = await import(new URL('js/model/activity.js', location.href).href);
        const make = (n, p) => Array.from({length: n}, (_, i) => ({ id: p + i }));
        const a = m.capped(make(2500, 'a'), []), b = m.capped(make(1990, 'a'), make(30, 'u'));
        return { flow: m.FLOW, a: [a.lines.length, a.lines[0].id, a.unseen.length],
                 b: [b.lines.length, b.lines[0].id, b.unseen.length] };
    }""")
    check("the model keeps 2000 lines in all, the oldest dropped first",
          model == {"flow": 2000, "a": [2000, "a500", 0], "b": [1970, "a20", 30]}, model)
    page.context.close()


def closing(browser, board, errors) -> None:
    say("\n== the batch closes with the page open (batch.json and events.jsonl moved out)")
    page = open_page(browser, board, errors=errors)
    board.idea("close-j1")
    wait_line(page, "close-j1")
    kept = SCRATCH / "closed"
    kept.mkdir(exist_ok=True)

    def move(out: bool) -> None:
        for name in ("batch.json", "events.jsonl"):
            shutil.move((BATCH if out else kept) / name, (kept if out else BATCH) / name)

    def settled(cond) -> bool:
        end = time.monotonic() + 30
        while time.monotonic() < end:
            if cond():
                return True
            page.wait_for_timeout(300)
        return False

    head = lambda: page.locator(f"{CARD} h2").inner_text()  # noqa: E731
    move(True)
    check("closed batch: its record lines go, the journal line stays",
          settled(lambda: len(lines(page)) == 1 and "close-j1" in lines(page)[0]),
          lines(page)[:3])
    check("closed batch: the heading drops the batch id", head().strip() == "Recent activity",
          head())
    move(False)
    data = json.loads((BATCH / "batch.json").read_text(encoding="utf-8"))
    check("the batch back: its record lines show again, once",
          settled(lambda: len(lines(page)) == 41), len(lines(page)))
    data["id"] = "batch-04"
    (BATCH / "batch.json").write_text(json.dumps(data, indent=1), encoding="utf-8")
    check("another batch id: heading follows, no record line doubled",
          settled(lambda: "batch-04" in head()) and (page.wait_for_timeout(1500) or True)
          and len(lines(page)) == 41, (head(), len(lines(page))))

    # the known gap: the list emptied while the reader is scrolled down
    page.context.close()
    page = open_page(browser, board, errors=errors)
    scroll_to(page, 200)
    move(True)
    page.wait_for_timeout(3000)
    say("scrolled down, batch gone:", lines(page)[:2], "button:", repr(button(page)))
    note_target = "gap-j"
    board.idea(note_target)
    page.wait_for_timeout(3000)
    say("then a journal line:", lines(page)[:2], "button:", repr(button(page)))
    if button(page):
        page.locator(NEW).click()
        page.wait_for_timeout(500)
        say("after the button:", lines(page)[:2])
    check("after the empty list, the new line is reachable (shown, or behind the button)",
          count(page, note_target) == 1, lines(page)[:2])
    move(False)
    data["id"] = "batch-03"
    (BATCH / "batch.json").write_text(json.dumps(data, indent=1), encoding="utf-8")
    page.context.close()


def french(browser, board, errors) -> None:
    say("\n== French")
    page = open_page(browser, board, lang="fr", errors=errors)
    head = page.locator(f"{CARD} h2").inner_text()
    check("fr heading", head.startswith("Activité récente"), head)
    check("fr filter placeholder and label",
          page.get_attribute(INPUT, "placeholder") == "Filtrer par projet, CR, auteur ou événement"
          and page.get_attribute(INPUT, "aria-label") == "Filtrer l’activité",
          (page.get_attribute(INPUT, "placeholder"), page.get_attribute(INPUT, "aria-label")))
    say("fr lines:", lines(page)[:3])
    page.locator(CARD).screenshot(path=str(SHOTS / "french-pc.png"))
    type_filter(page, "zzz")
    check("fr no match", lines(page) == ["Aucune ligne ne correspond au filtre"], lines(page))
    type_filter(page, "")
    scroll_to(page, 150)
    note("FR-1")
    check("fr '1 nouvelle ligne'", wait_button(page, "1 nouvelle ligne"), button(page))
    note("FR-2")
    check("fr '2 nouvelles lignes'", wait_button(page, "2 nouvelles lignes"), button(page))
    page.locator('button[data-project], [data-menu="toggle"]').locator("visible=true").first.click()
    page.locator('button[data-project="mobile-app"]').locator("visible=true").first.click()
    page.wait_for_timeout(2000)
    got = lines(page)
    check("fr no batch (or the journal lines of the project)",
          got == ["Aucun batch ouvert : aucune ligne pour le moment"] or "board" in got[0], got[:2])
    page.context.close()
    page = open_page(browser, board, project="docs-portal", lang="fr", errors=errors)
    say("fr docs-portal (no batch):", lines(page))
    check("fr no batch", lines(page) == ["Aucun batch ouvert : aucune ligne pour le moment"],
          lines(page))
    page.context.close()
    # all projects with no batch anywhere: "no line yet"
    kept = SCRATCH / "closed"
    kept.mkdir(exist_ok=True)
    for lang, word in (("fr", "Aucune ligne pour le moment"), ("en", "No line yet")):
        for name in ("batch.json", "events.jsonl"):
            shutil.move(BATCH / name, kept / name)
        page = open_page(browser, board, project="*", lang=lang, errors=errors)
        check(f"{lang} All projects with no line", lines(page) == [word], lines(page))
        page.context.close()
        for name in ("batch.json", "events.jsonl"):
            shutil.move(kept / name, BATCH / name)


def many(browser, board, errors) -> None:
    say("\n== more than 15 projects")
    projects = LIVE / "projects"
    for i in range(12):
        shutil.copytree(projects / "mobile-app", projects / f"zz{i:02d}")
    wire: list[str] = []
    page = open_page(browser, board, project="*", errors=errors, wire=wire)
    page.wait_for_timeout(3000)
    more = page.locator(f"{CARD} .inbox-note")
    check("15 projects: no left-out line", more.count() == 0)

    def refused() -> list[str]:
        return [w for w in wire if w.startswith("got ") and re.search(r'"ok":\s*false', w)]

    for i, word in ((12, "1 more project is not shown"), (13, "2 more projects are not shown")):
        shutil.copytree(projects / "mobile-app", projects / f"zz{i:02d}")
        end = time.monotonic() + 40
        while time.monotonic() < end and not (more.count() and more.inner_text() == word):
            page.wait_for_timeout(500)
        check(f"{13 + i + 3 - 12} projects, list followed with the page open: '{word}'",
              more.count() == 1 and more.inner_text() == word, more.all_inner_texts())
    live = {}
    for w in wire:
        if w.startswith("sent "):
            f = json.loads(w[5:])
            if f.get("t") == "sub":
                live[f["id"]] = f["topic"]
            elif f.get("t") == "unsub":
                live.pop(f["id"], None)
    check("30 project/events subscriptions live, board besides, none refused",
          sorted(live.values()).count("events") == 15 and sorted(live.values()).count("project") == 15
          and not refused(), {"live": len(live), "refused": refused()[:2]})
    note("MANY-1")
    wait_line(page, "MANY-1")
    check("a line still arrives with 15 projects watched", count(page, "MANY-1") == 1)
    page.context.close()
    page = open_page(browser, board, project="*", lang="fr", errors=errors)
    page.wait_for_timeout(2000)
    got = page.locator(f"{CARD} .inbox-note").all_inner_texts()
    check("fr left-out line", got == ["2 autres projets ne sont pas affichés"], got)
    page.context.close()
    for i in range(14):
        shutil.rmtree(projects / f"zz{i:02d}")


def refusal(browser, board, errors) -> None:
    say("\n== a project the server refuses (the page's subscription rewritten to an unknown one)")

    def rewrite_socket(page):
        def route(ws):
            server = ws.connect_to_server()

            def up(message):
                f = json.loads(message)
                if f.get("t") == "sub" and f["args"].get("project") == "mobile-app":
                    f["args"]["project"] = "no-such"
                server.send(json.dumps(f))

            ws.on_message(up)
            server.on_message(lambda m: ws.send(m))

        page.route_web_socket("**/api/v1/ws", route)

    wire: list[str] = []
    page = open_page(browser, board, project="*", errors=errors, before=rewrite_socket)
    page.wait_for_timeout(2000)
    board.idea("ref-mob", "mobile-app")
    board.idea("ref-doc", "docs-portal")
    note("REF-1")
    wait_line(page, "ref-doc")
    wait_line(page, "REF-1")
    page.wait_for_timeout(1500)
    check("WebSocket: the refused project is dropped, the others go on",
          count(page, "ref-mob") == 0 and count(page, "ref-doc") == 1 and count(page, "REF-1") == 1)
    page.context.close()

    def rewrite_poll(page):
        def route(r):
            body = r.request.post_data.replace('"project":"mobile-app"', '"project":"no-such"')
            res = r.fetch(post_data=body, timeout=60000)
            wire.append(f"{res.status} {'no-such' in body}")
            r.fulfill(response=res)

        page.route("**/api/v1/poll", route)

    page = open_page(browser, board, project="*", errors=errors, extra="&transport=http",
                     before=rewrite_poll)
    page.wait_for_timeout(3000)
    board.idea("ref-http", "docs-portal")
    page.wait_for_timeout(8000)
    say("poll answers (status, holds the refused sub):", sorted(set(wire)))
    check("HTTP: the refused project fails the whole long poll (the known gap, as stated)",
          any(w.endswith("True") and not w.startswith("200") for w in wire)
          and count(page, "ref-http") == 0, lines(page)[:2])
    page.context.close()


def other_pages(browser, board, errors) -> None:
    say("\n== the redraw on another page (a number input, a text area)")
    page = open_page(browser, board, errors=errors)
    page.locator('button[data-view="config"]').locator("visible=true").first.click()
    page.locator('[data-tab="limits"]').locator("visible=true").first.click()
    page.wait_for_selector('input[type="number"]')
    page.locator('input[type="number"]').first.focus()
    before = len(errors)
    page.locator('button[data-view="home"]').locator("visible=true").first.focus()
    page.locator('input[type="number"]').first.focus()
    shutil.copy(BATCH / "events.jsonl", SCRATCH / "events.bak")
    note("OTHER-1")
    board.idea("other-j")
    page.wait_for_timeout(3000)
    check("Configuration with a number field focused: no page error", len(errors) == before,
          errors[before:])
    page.context.close()


def scopes(browser, board, errors) -> None:
    say("\n== each scope keeps its lines; leaving All projects ends both subscriptions")
    wire: list[str] = []
    page = open_page(browser, board, errors=errors, wire=wire)
    board.idea("scope-shop")
    wait_line(page, "scope-shop")

    def go(project: str) -> None:
        page.locator('button[data-project], [data-menu="toggle"]').locator("visible=true").first.click()
        page.locator(f'button[data-project="{project}"]').locator("visible=true").first.click()
        page.wait_for_timeout(2000)

    def live() -> list[str]:
        subs = {}
        for w in wire:
            if w.startswith("sent "):
                f = json.loads(w[5:])
                if f.get("t") == "sub":
                    subs[f["id"]] = f"{f['topic']} {f.get('args', {}).get('project', '')}"
                elif f.get("t") == "unsub":
                    subs.pop(f["id"], None)
        return sorted(subs.values())

    go("*")
    board.idea("scope-all", "docs-portal")
    wait_line(page, "scope-all")
    check("All projects keeps its own lines: no journal line of the project scope's",
          count(page, "scope-shop") == 0, lines(page)[:2])
    page.locator('button[data-view="home"]').locator("visible=true").first.click()
    page.wait_for_timeout(2000)
    check("leaving Notifications on All projects ends every project and events subscription",
          not [x for x in live() if x.startswith("events")]
          and not [x for x in live() if x.startswith("project ") and not x.endswith(" shop-api")],
          live())
    page.locator('button[data-view="inbox"]').locator("visible=true").first.click()
    page.wait_for_timeout(2000)
    check("back on All projects: its line is still there, once", count(page, "scope-all") == 1)
    go("shop-api")
    check("back on the project: its own line is still there, once, none of All's",
          count(page, "scope-shop") == 1 and count(page, "scope-all") == 0, lines(page)[:3])
    page.context.close()


def forge_words(browser, board, errors) -> None:
    say("\n== French event wording, then a GitLab project (the record's PR links turned into MR links)")
    page = open_page(browser, board, lang="fr", errors=errors)
    kinds = {}
    for x in lines(page):
        kinds.setdefault(x.split(" | ")[2][:1], x)
    say("fr, one line per mark:", list(kinds.values()))
    page.context.close()
    changed = 0
    for f in (LIVE / "projects" / "shop-api").rglob("*.json*"):
        s = f.read_text(encoding="utf-8")
        new = s.replace("github.com/example/shop-api/pull/", "gitlab.com/example/shop-api/-/merge_requests/")
        if new != s:
            f.write_text(new, encoding="utf-8", newline="\n")
            changed += 1
    say("files changed:", changed)
    time.sleep(8)
    for lang, project in (("en", "shop-api"), ("fr", "shop-api"), ("en", "*")):
        page = open_page(browser, board, project=project, lang=lang, errors=errors)
        got = sorted({x.split(" | ")[-1] for x in lines(page) if "\u21ea" in x})
        say(f"{lang} {project} ship lines:", got[:3])
        if project == "*":
            check("All projects: a GitLab project's ship line reads (observation)", bool(got), got[:2])
        else:
            check(f"{lang} on a GitLab project the card says MR, not PR",
                  bool(got) and all("MR !" in x and "PR " not in x for x in got), got[:2])
        page.context.close()


def caret_elsewhere(browser, board, errors) -> None:
    say("\n== the caret in a text field of another page, across redraws (Configuration, an agent)")
    page = open_page(browser, board, errors=errors)
    page.locator('button[data-view="config"]').locator("visible=true").first.click()
    sel = 'input[type="text"][data-key="agent"]'
    page.wait_for_selector(sel)
    box = page.locator(sel).first
    box.click()
    page.keyboard.type("abcdef")
    for _ in range(3):
        page.keyboard.press("ArrowLeft")
    page.evaluate("""() => { window.__muts = 0;
        new MutationObserver(m => window.__muts += m.length).observe(document.body,
            { subtree: true, childList: true, characterData: true, attributes: true }); }""")
    read = lambda: page.evaluate("""() => { const e = document.activeElement;
        return [e.value, e.selectionStart, e.selectionEnd]; }""")  # noqa: E731
    before = read()
    for i in range(3):
        note(f"CARET-CFG-{i}")
        page.wait_for_timeout(2500)
    check("Configuration: value and caret kept while the record changes", read() == before,
          (before, read(), "mutations seen", page.evaluate("window.__muts")))
    page.context.close()


def ime(browser, board, errors) -> None:
    say("\n== an input method composition (Chromium's Input.imeSetComposition, emulated)")
    for interrupted in (False, True):
        page = open_page(browser, board, errors=errors)
        cdp = page.context.new_cdp_session(page)
        page.click(INPUT)

        def compose(text):
            cdp.send("Input.imeSetComposition",
                     {"text": text, "selectionStart": len(text), "selectionEnd": len(text)})
            page.wait_for_timeout(300)

        compose("ro")
        say("composing:", field(page))
        if interrupted:
            note(f"IME line during composition")
            page.wait_for_timeout(2500)
            say("after a line arrived mid-composition:", field(page))
        compose("roun")
        cdp.send("Input.insertText", {"text": "round"})
        page.wait_for_timeout(800)
        got = field(page)
        say(("with" if interrupted else "without") + " a line mid-composition, committed:", got,
            "lines shown:", len(lines(page)))
        if not interrupted:
            check("composition committed with no line arriving: the filter holds the word",
                  got["value"] == "round" and all("round" in x.lower() for x in lines(page)), got)
        page.context.close()


def main() -> None:
    only = sys.argv[1:]
    surface()
    SHOTS.mkdir(parents=True, exist_ok=True)
    board = Board()
    board.start()
    errors: list[str] = []
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            sections = [(f.__name__, f) for f in (filtering, french, closing, many, refusal, limits,
                                                  other_pages, scopes, forge_words, caret_elsewhere, ime)]
            if not only or "hold" in only:
                hold_and_count(browser, board, errors, False)
                hold_and_count(browser, board, errors, True)
            for name, section in sections:
                if not only or name in only:
                    section(browser, board, errors)
            check("no page error in the whole run", not errors, errors)
            browser.close()
    finally:
        board.stop()
        done()


main()
