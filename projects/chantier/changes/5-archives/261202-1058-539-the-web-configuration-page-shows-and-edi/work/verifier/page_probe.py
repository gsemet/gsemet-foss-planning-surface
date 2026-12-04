# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""The Verifier's probe of CR-539's Models tab in headless Chromium, on the scratch board served
from the head. Run: uv run --script page_probe.py <scratch surface root> <evidence folder>.
Records the config.put frames the page sends, checks the block's place and controls, saves, and
takes one element screenshot of the Copilot block (no path, no username in it)."""

from __future__ import annotations

import json
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(sys.argv[1])
EVIDENCE = Path(sys.argv[2])
FILE = ROOT / "projects" / "demo" / "chantier.yaml"
SERVER = json.loads((ROOT / ".git" / "chantier" / "server.json").read_text("utf-8"))
URL = f"http://127.0.0.1:{SERVER['server']['port']}/?k={SERVER['key']}&p=demo&v=config&lang=en"
FAILS: list[str] = []
SENT: list[dict] = []


def check(name: str, cond: bool, shown: object = "") -> None:
    print(("ok   " if cond else "FAIL ") + name + (f"  | {shown}" if shown != "" else ""))
    if not cond:
        FAILS.append(name)


def on_ws(ws) -> None:
    def sent(payload) -> None:
        try:
            frame = json.loads(payload)
        except (TypeError, ValueError):
            return
        if frame.get("op") == "config.put":
            SENT.append(frame["args"])

    ws.on("framesent", sent)


def on_request(req) -> None:
    if req.url.endswith("/api/v1/call/config.put"):
        SENT.append(json.loads(req.post_data or "{}"))


def last() -> dict:
    return SENT[-1] if SENT else {}


FILE.write_bytes(b"specifying:\n  parallel: 3\n")
with sync_playwright() as p:
    exe = Path.home() / "AppData/Local/ms-playwright/chromium_headless_shell-1248/chrome-headless-shell-win64/chrome-headless-shell.exe"
    browser = p.chromium.launch(executable_path=str(exe) if exe.is_file() else None)
    page = browser.new_page(viewport={"width": 1400, "height": 900})
    page.on("websocket", on_ws)
    page.on("request", on_request)
    page.goto(URL)
    page.wait_for_selector('.config[data-key="config"]')
    page.wait_for_selector("[data-fallback]")

    def settle() -> None:
        page.wait_for_load_state("networkidle")
        page.wait_for_timeout(700)

    place = page.evaluate(
        """() => [...document.querySelectorAll('section.host')].map((s) => {
          const b = s.querySelector(':scope > [data-fallback]');
          return {host: b?.dataset.fallback, afterTable: b?.previousElementSibling?.matches('div.scroll')
            && !!b.previousElementSibling.querySelector('table'),
            title: b?.querySelector('h3')?.textContent, text: b?.querySelector('.cap')?.textContent,
            eff: b?.querySelector('.eff')?.textContent,
            select: !!b?.querySelector('select[data-fb-add]'), input: !!b?.querySelector('input[data-fb-text]')};
        })"""
    )
    print("blocks:", json.dumps(place))
    by = {x["host"]: x for x in place}
    check("a block under each host's role table", set(by) == {"claude", "copilot", "t3code"} and all(x["afterTable"] for x in place))
    check("catalogue hosts have the add select, t3code the add input",
          by["claude"]["select"] and by["copilot"]["select"] and not by["claude"]["input"]
          and by["t3code"]["input"] and not by["t3code"]["select"])  # fmt: skip
    check("no list: the none line", all("none: a refused limit stops the start" in x["eff"] for x in place), [x["eff"] for x in place])

    cop = '[data-fallback="copilot"]'
    page.select_option(f"{cop} select[data-fb-add]", "gpt-6.1-sol")
    settle()
    check("add (select) sends one list change through the dry run",
          last().get("dry_run") is True and last()["changes"][-1] == {"host": "copilot", "key": "fallback", "value": ["gpt-6.1-sol"]}, last())  # fmt: skip
    page.select_option(f"{cop} select[data-fb-add]", "gpt-6.1-terra")
    settle()
    check("a second add appends; the pending change replaces the first",
          [c for c in last()["changes"] if c.get("key") == "fallback"] == [{"host": "copilot", "key": "fallback", "value": ["gpt-6.1-sol", "gpt-6.1-terra"]}], last())  # fmt: skip
    rows = page.locator(f"{cop} li.frow")
    check("two rows shown", rows.count() == 2, rows.all_inner_texts())
    up0 = page.locator(f'{cop} li[data-fb-row="0"] [data-fb-act="up"]')
    down1 = page.locator(f'{cop} li[data-fb-row="1"] [data-fb-act="down"]')
    check("first row cannot move up, last cannot move down", up0.is_disabled() and down1.is_disabled())
    labels = page.locator(f'{cop} li[data-fb-row="0"] button').evaluate_all("bs => bs.map(b => [b.getAttribute('aria-label'), b.title])")
    check("controls carry aria-label and title", labels == [["Move up", "Move up"], ["Move down", "Move down"], ["Remove", "Remove"]], labels)
    page.click(f'{cop} li[data-fb-row="0"] [data-fb-act="down"]')
    settle()
    check("down sends the reordered list", last()["changes"][-1]["value"] == ["gpt-6.1-terra", "gpt-6.1-sol"], last())
    page.click(f'{cop} li[data-fb-row="1"] [data-fb-act="up"]')
    settle()
    check("up sends the reordered list", last()["changes"][-1]["value"] == ["gpt-6.1-sol", "gpt-6.1-terra"], last())
    check("the file is untouched before Save", FILE.read_bytes() == b"specifying:\n  parallel: 3\n")
    page.locator(cop).screenshot(path=str(EVIDENCE / "models-tab-fallback-copilot-efc9df7.png"))
    page.click("[data-save]")
    settle()
    check("Save writes the list", FILE.read_bytes() == b"specifying:\n  parallel: 3\nhosts:\n  copilot:\n    fallback:\n      - gpt-6.1-sol\n      - gpt-6.1-terra\n", FILE.read_bytes())
    eff = page.locator(f"{cop} .eff").inner_text()
    check("in effect line with its layer after save", "gpt-6.1-sol, gpt-6.1-terra" in eff and "surface project" in eff, eff)
    check("inherit control shown when the project holds a list", page.locator(f'{cop} [data-fb-act="inherit"]').count() == 1)
    page.click(f'{cop} li[data-fb-row="0"] [data-fb-act="remove"]')
    settle()
    check("remove sends the shorter list", last()["changes"][-1]["value"] == ["gpt-6.1-terra"], last())
    page.click(f'{cop} li[data-fb-row="0"] [data-fb-act="remove"]')
    settle()
    check("removing the last model sends null", last()["changes"][-1] == {"host": "copilot", "key": "fallback", "value": None}, last())
    page.click("[data-save]")
    settle()
    check("Save of null removes the key", FILE.read_bytes() == b"specifying:\n  parallel: 3\n", FILE.read_bytes())

    t3 = '[data-fallback="t3code"]'
    page.fill(f"{t3} input[data-fb-text]", "openai/gpt-6")
    page.click(f'{t3} [data-fb-act="add"]')
    settle()
    check("add (input) on t3code sends the free identifier", last()["changes"][-1] == {"host": "t3code", "key": "fallback", "value": ["openai/gpt-6"]}, last())
    page.fill(f"{t3} input[data-fb-text]", "inherit")
    page.click(f'{t3} [data-fb-act="add"]')
    settle()
    refused = page.locator(".note.bad").all_inner_texts()
    check("inherit typed is sent; the CLI's refusal shown; the list kept",
          last()["changes"][-1]["value"] == ["openai/gpt-6", "inherit"]
          and any('"inherit" is the parent' in r for r in refused)
          and page.locator(f"{t3} li.frow").count() == 1, (refused, last()))  # fmt: skip
    page.click("[data-save]")
    settle()
    check("Save writes the t3code list", b"t3code:\n    fallback:\n      - openai/gpt-6\n" in FILE.read_bytes(), FILE.read_bytes())
    page.click(f'{t3} [data-fb-act="inherit"]')
    settle()
    check("inherit sends null", last()["changes"][-1] == {"host": "t3code", "key": "fallback", "value": None}, last())
    page.click("[data-save]")
    settle()
    check("Save of inherit removes the key", FILE.read_bytes() == b"specifying:\n  parallel: 3\n", FILE.read_bytes())
    css = page.evaluate("() => [...document.styleSheets].some(s => (s.href||'').endsWith('css/views/config-fallback.css'))")
    check("config-fallback.css loaded by the page", css)
    browser.close()

print(f"\n{len(FAILS)} failed: {FAILS}")
