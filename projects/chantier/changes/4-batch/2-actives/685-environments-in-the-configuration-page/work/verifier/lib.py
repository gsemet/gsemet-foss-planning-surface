"""Drive the Configuration page of a scratch board in Chromium (the real flow)."""

import os
import getpass
import hashlib
import json
import sys
from contextlib import contextmanager
from pathlib import Path

HERE = Path(__file__).resolve().parent
WORKTREE = Path(os.environ["VERIFIED_WORKTREE"])
sys.path.insert(0, str(WORKTREE / "scripts"))
sys.dont_write_bytecode = True
import docs_screenshots as ds  # noqa: E402
from playwright.sync_api import sync_playwright  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
EVID = HERE / "evidence"


def surface(name):
    return HERE.parent / "scratch" / name / "s"


def root_file(name):
    return surface(name) / "chantier.yaml"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()[:12] if path.exists() else None


def journal(name, project="shop-api"):
    path = surface(name) / "projects" / project / "changes" / "forge-journal.jsonl"
    if not path.exists():
        return []
    lines = [json.loads(x) for x in path.read_text("utf-8").splitlines()]
    return [e for e in lines if e["type"] == "config@1"]


@contextmanager
def board(url, name, size="pc", lang="en", height=None, project="shop-api"):
    ds.set_scrub(HERE.parent / "scratch" / name)
    viewport = dict(ds.SIZES[size])
    if height:
        viewport["height"] = height
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        ctx = browser.new_context(
            viewport=viewport, locale="fr-FR" if lang == "fr" else "en-US", timezone_id="UTC",
            color_scheme="light", reduced_motion="reduce", device_scale_factor=1,
            is_mobile=size == "phone", has_touch=size == "phone",
        )
        ctx.route_web_socket("**/api/v1/ws", ds.fix_board_socket)
        ctx.route("**/api/v1/call/board.get", ds.fix_board_call)
        page = ctx.new_page()
        OPEN.clear()
        page.on("websocket", _watch)
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        base = url.split("#", 1)[0]
        page.goto(f"{base}&p={project}&v=config&lang={lang}")
        page.wait_for_selector('.config[data-key="config"]')
        ds.settle(page)
        try:
            yield page
        finally:
            if errors:
                print("PAGE ERRORS:", errors)
            browser.close()


OPEN = {}


def _sent(payload):
    f = json.loads(payload)
    if f.get("t") == "call" and f["op"].startswith("config"):
        OPEN[f["id"]] = f["op"]


def _got(payload):
    f = json.loads(payload)
    if f.get("t") == "result":
        OPEN.pop(f.get("id"), None)


def _watch(ws):
    ws.on("framesent", _sent)
    ws.on("framereceived", _got)


def wait(page, ms=800):
    """Until no config call is out for `ms`."""
    quiet = 0
    for _ in range(600):
        page.wait_for_timeout(100)
        quiet = 0 if OPEN else quiet + 100
        if quiet >= ms:
            return
    print("calls still out:", OPEN)


def headings(page):
    return page.eval_on_selector_all(
        ".config .settings h2, .config .settings h3", "els => els.map(e => e.textContent)"
    )


def rows(page):
    return page.eval_on_selector_all(
        ".envrow",
        """els => els.map(r => {
          const v = f => r.querySelector(`[data-field="${f}"]`).value;
          const out = [v('name'), v('tags'), v('slots'), v('about'),
            r.querySelector('[data-env-main]').checked ? 'BOARD' : '-',
            r.querySelector('[data-env-rm]') ? 'rm' : 'no-rm'].join(' | ');
          const said = [...r.querySelectorAll('.env-say')].map(p => p.textContent);
          return said.length ? out + '  << ' + said.join(' / ') : out;
        })""",
    )


def dock(page):
    return page.eval_on_selector(
        ".config .dock",
        """d => ({bar: d.querySelector('.savebar .what b')?.textContent ?? null,
          applies: d.querySelector('.savebar .what span')?.textContent ?? null,
          save: d.querySelector('[data-save]') ? !d.querySelector('[data-save]').disabled : null,
          notes: [...d.querySelectorAll('.note')].map(n => n.className + ': ' + n.textContent),
          text: d.querySelector('.savebar') ? null : d.textContent.trim()})""",
    )


def state(page, name, label):
    print(f"--- {label}")
    print("  file sha:", sha(root_file(name)))
    for r in rows(page):
        print("  row:", r)
    print("  dock:", dock(page))


def field(page, i, f):
    return page.locator(".envrow").nth(i).locator(f'[data-field="{f}"]')


def put(page, i, f, value):
    """Type a value as a user does, then leave the field with Tab."""
    el = field(page, i, f)
    el.click()
    el.press("Control+A")
    el.press("Delete")
    if value:
        el.press_sequentially(value, delay=15)
    el.press("Tab")
    wait(page)


def click(page, selector):
    page.locator(selector).first.click()
    wait(page)


def capture(page, name):
    if os.environ.get("NOCAPTURE"):  # a re-run whose images are carried
        return
    text = page.inner_text("body") + " ".join(
        page.eval_on_selector_all("input", "els => els.map(e => e.value)")
    )
    for private in (getpass.getuser(), str(Path.home())):
        if private.lower() in text.lower():
            raise SystemExit(f"{name}: the page shows {private!r}")
    EVID.mkdir(parents=True, exist_ok=True)
    page.screenshot(path=str(EVID / f"{name}.png"), animations="disabled", caret="hide")
    print("captured", name)


def to_section(page):
    page.locator(".envs").evaluate("el => el.scrollIntoView({block: 'start'})")
    wait(page, 300)
