"""Verifier's browser helper for CR-677. The board's address (with its key) is the first argument of
each script; it is never written to a file."""

from __future__ import annotations

import sys
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

from playwright.sync_api import sync_playwright

VERIFIER = Path(__file__).resolve().parent
SURFACE = VERIFIER.parent / "scratch" / "s"
PROJECT = SURFACE / "projects" / "shop-api"
FILE = PROJECT / "chantier.yaml"
ROOT_FILE = SURFACE / "chantier.yaml"
EV = VERIFIER / "evidence"

URL = sys.argv[1]
ORIGIN = "{0.scheme}://{0.netloc}".format(urlsplit(URL))
KEY = parse_qs(urlsplit(URL).query)["k"][0]


class Board:
    def __init__(self, width=1400, height=900, phone=False, errors=None):
        self.pw = sync_playwright().start()
        self.browser = self.pw.chromium.launch()
        self.ctx = self.browser.new_context(
            viewport={"width": width, "height": height},
            is_mobile=phone,
            has_touch=phone,
            locale="en-US",
            reduced_motion="reduce",
        )
        self.page = self.ctx.new_page()
        self.errors = [] if errors is None else errors
        self.page.on("pageerror", lambda e: self.errors.append(str(e)))
        self.page.on(
            "console", lambda m: m.type == "error" and self.errors.append("console: " + m.text)
        )

    def open(self, hash_="", project="shop-api", host=None):
        base = URL.split("#", 1)[0]
        self.page.goto("about:blank")
        self.page.goto(f"{base}&p={project}&v=config&lang=en{hash_}")
        self.page.wait_for_selector('.config[data-key="config"]')
        self.page.wait_for_timeout(400)
        if host:
            self.host(host)
        return self.page

    def host(self, host):
        self.page.click(f'[data-host-pick="{host}"]')
        self.page.wait_for_timeout(250)

    def view(self, project="shop-api"):
        res = self.page.request.post(
            ORIGIN + "/api/v1/call/config.get",
            headers={"X-Chantier-Board-Key": KEY, "Origin": ORIGIN},
            data={"project": project},
        )
        body = res.json()
        return body.get("data", body)

    def put(self, changes, sha, dry, project="shop-api"):
        res = self.page.request.post(
            ORIGIN + "/api/v1/call/config.put",
            headers={"X-Chantier-Board-Key": KEY, "Origin": ORIGIN},
            data={"project": project, "changes": changes, "base_sha256": sha, "dry_run": dry},
        )
        return res.status, res.json()

    def settle(self, ms=1800):
        # the HTTP binding polls, so the network never goes idle: a fixed wait
        self.page.wait_for_timeout(ms)

    def card(self, role):
        return self.page.locator(f'[data-role-card="{role}"]')

    def focus(self, role):
        if self.card(role).get_attribute("aria-expanded") != "true":
            self.card(role).click()
            self.page.wait_for_timeout(150)

    def text(self, selector):
        return self.page.locator(selector).inner_text()

    def dock(self):
        return " | ".join(self.page.locator(".dock").inner_text().split("\n"))

    def rows(self, key="model"):
        """The words of the editor's rows of a list, as the buttons read."""
        return [
            " ".join(t.split())
            for t in self.page.locator(f'.ed [data-pick="{key}"]').all_inner_texts()
        ]

    def choose(self, key, index, word):
        """Open the menu of a row (index == len: Add a choice) and click the option `word`."""
        if self.page.locator(f'.ed [data-pick="{key}"]').count() > index:
            self.page.click(f'.ed [data-pick="{key}"][data-index="{index}"]')
        else:
            self.page.click(f'.ed [data-add="{key}"]')
        self.page.wait_for_selector(".mdl-menu")
        if self.page.locator(f'.mdl-menu [data-choose="{word}"]').count() == 0:
            self.page.click(".mdl-menu [data-exact]")
        self.page.click(f'.mdl-menu [data-choose="{word}"]')
        self.settle()

    def save(self):
        self.page.click("[data-save]")
        self.settle(1000)

    def cancel(self):
        self.page.click("[data-cancel]")
        self.settle()

    def close(self):
        self.browser.close()
        self.pw.stop()


def read(path=FILE):
    return path.read_text(encoding="utf-8") if path.is_file() else "(no file)"
