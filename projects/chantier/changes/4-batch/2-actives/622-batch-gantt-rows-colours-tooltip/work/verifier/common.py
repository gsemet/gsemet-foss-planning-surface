"""Verifier probe helpers: open the scratch board's Gantt tab with Playwright (made-up paths)."""

import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
CHECKOUT = Path("C:/Users/gaeta/Projets/chantier.worktrees/batch-35-CR-622")
sys.path.insert(0, str(CHECKOUT / "scripts"))
import docs_screenshots as ds  # noqa: E402

PC = {"width": 1400, "height": 860}
PHONE = {"width": 375, "height": 812}
CLOCK = "2026-06-18T10:30:00Z"
seen = {}  # the last batch snapshot the page got
errors = []


def find_batch(data):
    if isinstance(data, dict):
        if "batch" in data and isinstance(data["batch"], dict) and "crs" in data["batch"]:
            return data
        for value in data.values():
            found = find_batch(value)
            if found:
                return found
    return None


def socket(edit=None):
    def handler(ws):
        server = ws.connect_to_server()
        board_calls = set()

        def from_page(message):
            if isinstance(message, str):
                frame = json.loads(message)
                if frame.get("t") == "call" and frame.get("op") == "board.get":
                    board_calls.add(frame["id"])
            server.send(message)

        def from_server(message):
            if isinstance(message, str):
                frame = json.loads(message)
                board = (frame.get("t") == "result" and frame.get("id") in board_calls) or (
                    frame.get("t") == "event" and frame.get("topic") == "board"
                )
                if board and isinstance(frame.get("data"), dict):
                    ds.fix_board(frame["data"])
                found = find_batch(frame.get("data"))
                if found:
                    if edit:
                        edit(found["batch"])
                    seen.clear()
                    seen.update(found)
                message = json.dumps(frame)
            ws.send(message)

        ws.on_message(from_page)
        server.on_message(from_server)

    return handler


def open_page(browser, url, size=PC, lang="en", edit=None, phone=None):
    phone = size == PHONE if phone is None else phone
    ctx = browser.new_context(
        viewport=size,
        locale="en-US",
        timezone_id="UTC",
        color_scheme="light",
        reduced_motion="reduce",
        device_scale_factor=1,
        is_mobile=phone,
        has_touch=phone,
    )
    ctx.clock.set_fixed_time(CLOCK)
    ctx.route_web_socket("**/api/v1/ws", socket(edit))
    ctx.route("**/api/v1/call/board.get", ds.fix_board_call)
    ctx.route(
        "https://github.com/**",
        lambda route: route.fulfill(status=200, content_type="text/html", body="<title>pr</title>"),
    )
    page = ctx.new_page()
    page.on("pageerror", lambda e: errors.append(f"pageerror {e}"))
    page.on(
        "console",
        lambda m: errors.append(f"console {m.type} {m.text}") if m.type in ("error", "warning") else None,
    )
    sep = "&" if "?" in url else "?"
    page.goto(f"{url}{sep}p=shop-api&v=batch&t=gantt&lang={lang}")
    page.wait_for_selector(".gt-svg *, .gt-row", state="attached")
    ds.settle(page)
    return ctx, page
