# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""Live probe (CR-620): record events and journal lines in the open card, leave and reopen, server
restart, over the transport given by argv[1] (`ws` or `http`), on a project and on All projects."""

from __future__ import annotations

import json
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

from probe_lib import (
    FEED, HOME, Board, check, cli, count, done, lines, note, say, surface, wait_line,
)

TRANSPORT = sys.argv[1]
TAG = "w" if TRANSPORT == "ws" else "h"


def nav(page, view: str) -> None:
    """A move inside the page (no reload): the bar's button of the view."""
    page.locator(f'button[data-view="{view}"]').locator("visible=true").first.click()


def pick(page, project: str) -> None:
    page.locator('[data-menu="toggle"]').locator("visible=true").first.click()
    page.locator(f'button[data-project="{project}"]').locator("visible=true").first.click()


def once(page, markers: list[str], when: str) -> None:
    found = {m: count(page, m) for m in markers}
    check(f"{when}: each line exactly once", all(v == 1 for v in found.values()), found)


def journal_by_cli(slug: str, project: str = "shop-api") -> None:
    """A journal line written while no server runs, through the one append function."""
    import subprocess

    from probe_lib import ENV, LIVE, TREE

    subprocess.run(
        ["uv", "run", "--no-sync", "--project", str(TREE), "python", "-I",
         str(Path(__file__).with_name("append_line.py")),
         str(LIVE / "projects" / project), slug],
        cwd=LIVE, env=ENV, check=True,
    )


def main() -> None:
    surface()
    board = Board()
    board.start()
    errors: list[str] = []
    wire: list[str] = []
    try:
        board.idea(f"vj{TAG}-before")  # written before any page opens: must never show
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            ctx = browser.new_context(viewport={"width": 1400, "height": 1500}, locale="en-US")
            page = ctx.new_page()
            page.on("pageerror", lambda e: errors.append(str(e)))

            def socket_seen(ws) -> None:
                wire.append("websocket opened")
                ws.on("framesent", lambda f: wire.append("sent " + str(f)))

            page.on("websocket", socket_seen)
            page.on(
                "request",
                lambda r: wire.append("POST poll " + (r.post_data or ""))
                if r.url.endswith("/api/v1/poll") else None,
            )
            extra = "&transport=http" if TRANSPORT == "http" else ""
            sep = "&" if "?" in board.url else "?"
            page.goto(f"{board.url.split('#')[0]}{sep}p=shop-api&v=inbox&lang=en{extra}")
            page.wait_for_selector(f"{FEED} li .act-who")
            page.wait_for_timeout(1500)
            page.evaluate("window.__same = 'same document'")
            first = lines(page)
            say(f"first draw: {len(first)} lines; top: {first[0]}")
            check("journal line written before the page opened is not shown",
                  count(page, f"vj{TAG}-before") == 0)
            uses = [w for w in wire if "websocket" in w or w.startswith("POST poll")]
            if TRANSPORT == "http":
                check("link is the HTTP long-poll: no websocket, /api/v1/poll used",
                      "websocket opened" not in wire and any(w.startswith("POST poll") for w in wire))
            else:
                check("link is the WebSocket: no /api/v1/poll",
                      "websocket opened" in wire and not any(w.startswith("POST poll") for w in wire),
                      uses[:1])

            # ---- one project: live
            say("\n== project shop-api: live")
            note(f"VN{TAG}1 <b>not bold</b> & 'q'")
            say(f"record event shown after {wait_line(page, f'VN{TAG}1'):.1f} s")
            board.idea(f"vj{TAG}-1")
            say(f"journal line shown after {wait_line(page, f'vj{TAG}-1'):.1f} s")
            for x in lines(page)[:2]:
                say("   line:", x)
            check("newest first (the journal line is above the note)",
                  f"vj{TAG}-1" in lines(page)[0] and f"VN{TAG}1" in lines(page)[1])
            check("markup in a note is shown as text, not made into elements",
                  "<b>not bold</b> & 'q'" in lines(page)[1])
            check("no reload", page.evaluate("window.__same") == "same document")
            markers = [f"VN{TAG}1", f"vj{TAG}-1"]
            once(page, markers, "after live lines")
            total = len(lines(page))
            check("two lines added to the first draw", total == len(first) + 2, f"{len(first)} -> {total}")

            # ---- leave the page and come back
            say("\n== leave the page, write, come back")
            mark = len(wire)
            nav(page, "home")
            page.wait_for_selector(FEED, state="detached")
            page.wait_for_timeout(1000)
            note(f"VN{TAG}2 while away")
            board.idea(f"vj{TAG}-2")
            page.wait_for_timeout(2500)
            left = wire[mark:]
            if TRANSPORT == "ws":
                say("frames on leaving:", [w for w in left if '"unsub"' in w])
                check("leaving unsubscribes", any('"unsub"' in w for w in left))
            else:
                polls = [w for w in left if w.startswith("POST poll")]
                check("leaving drops the events topic from the long poll",
                      bool(polls) and '"events"' not in polls[-1], polls[-1][:200] if polls else "")
            mark = len(wire)
            nav(page, "inbox")
            page.wait_for_selector(f"{FEED} li .act-who")
            wait_line(page, f"VN{TAG}2")
            wait_line(page, f"vj{TAG}-2")
            page.wait_for_timeout(1500)
            resub = [w for w in wire[mark:] if '"events"' in w]
            check("the new events subscription carries `after`", any('"after"' in w for w in resub),
                  resub[0][:220] if resub else "")
            markers += [f"VN{TAG}2", f"vj{TAG}-2"]
            once(page, markers, "after leave and reopen")
            check("no line lost or doubled", len(lines(page)) == len(first) + 4, len(lines(page)))
            check("no reload", page.evaluate("window.__same") == "same document")

            # ---- project switch and back
            say("\n== switch to mobile-app and back")
            pick(page, "mobile-app")
            page.wait_for_timeout(2000)
            empty = lines(page)
            say("mobile-app card:", empty)
            check("a project with no batch says so",
                  empty == ["No batch is open: no line yet"], empty)
            board.idea(f"vj{TAG}-mob", "mobile-app")
            wait_line(page, f"vj{TAG}-mob")
            say("mobile-app card after a journal line:", lines(page))
            board.idea(f"vj{TAG}-3")  # shop-api's, while its card is not shown
            pick(page, "shop-api")
            wait_line(page, f"vj{TAG}-3")
            page.wait_for_timeout(1500)
            markers += [f"vj{TAG}-3"]
            once(page, markers, "after project switch and back")
            check("the other project's line is not in this card", count(page, f"vj{TAG}-mob") == 0)

            # ---- restart the server with the page open
            say("\n== restart the server, page open")
            board.stop()
            page.wait_for_timeout(1500)
            note(f"VN{TAG}4 while the server is down")
            journal_by_cli(f"vj{TAG}-4")
            page.wait_for_timeout(1500)
            check("nothing new while the server is down", count(page, f"VN{TAG}4") == 0)
            board.start()
            say(f"record event of the downtime shown after {wait_line(page, f'VN{TAG}4', 90):.1f} s")
            say(f"journal line of the downtime shown after {wait_line(page, f'vj{TAG}-4', 90):.1f} s")
            note(f"VN{TAG}5 after the restart")
            board.idea(f"vj{TAG}-5")
            wait_line(page, f"VN{TAG}5", 60)
            wait_line(page, f"vj{TAG}-5", 60)
            page.wait_for_timeout(3000)
            markers += [f"VN{TAG}4", f"vj{TAG}-4", f"VN{TAG}5", f"vj{TAG}-5"]
            once(page, markers, "after the restart")
            check("no line lost or doubled", len(lines(page)) == len(first) + 9,
                  f"{len(lines(page))} vs {len(first) + 9}")
            check("no reload", page.evaluate("window.__same") == "same document")

            # ---- all projects
            say("\n== All projects")
            mark = len(wire)
            pick(page, "*")
            page.wait_for_selector(f"{FEED} li .act-project")
            page.wait_for_timeout(2500)
            if TRANSPORT == "ws":
                subs = [json.loads(w[5:]) for w in wire[mark:] if w.startswith("sent ") and '"sub"' in w]
                got = sorted((s["topic"], s["args"].get("project", "")) for s in subs)
            else:
                last = [w for w in wire if w.startswith("POST poll")][-1]
                got = sorted((s["topic"], s["args"].get("project", ""))
                             for s in json.loads(last[10:])["subs"])
            say("subscriptions on All projects:", got)
            projects = ["docs-portal", "mobile-app", "shop-api"]
            check("`project` and `events` of each of the three projects",
                  all(("project", p) in got and ("events", p) in got for p in projects))
            start = lines(page)
            say(f"first draw: {len(start)} lines")
            board.idea(f"vj{TAG}-all-mob", "mobile-app")
            board.idea(f"vj{TAG}-all-doc", "docs-portal")
            note(f"VN{TAG}6 on all")
            for m in (f"vj{TAG}-all-mob", f"vj{TAG}-all-doc", f"VN{TAG}6"):
                say(f"{m} shown after {wait_line(page, m):.1f} s")
            for x in lines(page)[:3]:
                say("   line:", x)
            for m, p in ((f"vj{TAG}-all-mob", "mobile-app"), (f"vj{TAG}-all-doc", "docs-portal"),
                         (f"VN{TAG}6", "shop-api")):
                row = next(x for x in lines(page) if m in x)
                check(f"{m} carries its project {p}", row.split(" | ")[1] == p, row)
            allm = [f"vj{TAG}-all-mob", f"vj{TAG}-all-doc", f"VN{TAG}6"]
            nav(page, "home")
            page.wait_for_selector(FEED, state="detached")
            board.idea(f"vj{TAG}-all-away", "mobile-app")
            note(f"VN{TAG}7 away from all")
            nav(page, "inbox")
            wait_line(page, f"vj{TAG}-all-away")
            wait_line(page, f"VN{TAG}7")
            page.wait_for_timeout(1500)
            allm += [f"vj{TAG}-all-away", f"VN{TAG}7"]
            once(page, allm, "All projects, leave and reopen")
            check("All projects: no line lost or doubled", len(lines(page)) == len(start) + 5,
                  f"{len(lines(page))} vs {len(start) + 5}")
            board.stop()
            page.wait_for_timeout(1500)
            journal_by_cli(f"vj{TAG}-all-down", "docs-portal")
            note(f"VN{TAG}8 all, server down")
            board.start()
            wait_line(page, f"vj{TAG}-all-down", 90)
            wait_line(page, f"VN{TAG}8", 90)
            page.wait_for_timeout(3000)
            allm += [f"vj{TAG}-all-down", f"VN{TAG}8"]
            once(page, allm, "All projects, server restart")
            check("All projects: no line lost or doubled", len(lines(page)) == len(start) + 7,
                  f"{len(lines(page))} vs {len(start) + 7}")
            check("no reload", page.evaluate("window.__same") == "same document")
            check("no page error", not errors, errors)
            browser.close()
    finally:
        board.stop()
        done()


main()
