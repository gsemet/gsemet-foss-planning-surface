# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""C4: each refusal on its row with the server's text, nothing written."""

import json
import sys

from lib import board, capture, click, dock, put, root_file, sha, state, to_section, wait
from setup_text import ROOT_FILE

url, name = sys.argv[1], sys.argv[2]
path = root_file(name)
path.write_bytes(ROOT_FILE.encode())
original = path.read_bytes()


def check(page, label):
    state(page, name, label)
    print("  file unchanged:", path.read_bytes() == original)


def cancel(page):
    click(page, "[data-cancel]")
    wait(page)


with board(url, name, height=1500) as page:
    click(page, "[data-env-add]")
    put(page, 3, "slots", "2")
    check(page, "no name (added row)")
    cancel(page)

    put(page, 1, "name", "")
    check(page, "name of a file row emptied")
    cancel(page)

    click(page, "[data-env-add]")
    put(page, 3, "name", "laptop")
    put(page, 3, "slots", "1")
    check(page, "two equal names")
    to_section(page)
    capture(page, "refusal-pc")
    print("  Save button disabled:", page.locator("[data-save]").is_disabled())
    el = page.locator('[data-set="batch.slots"]')
    el.fill("6")
    el.press("Tab")
    wait(page, 2500)
    print("  with a project change pending:", dock(page))
    page.locator(".envrow").nth(3).locator("[data-env-rm]").click()
    wait(page, 2500)
    check(page, "refused row removed")
    cancel(page)

    put(page, 1, "slots", "many")
    check(page, "slots not a number")
    cancel(page)
    put(page, 1, "slots", "0")
    check(page, "slots 0")
    cancel(page)
    put(page, 1, "slots", "")
    check(page, "slots emptied")
    cancel(page)

    for f in ("name", "tags", "slots", "about"):
        put(page, 2, f, "")
    check(page, "a file row wholly emptied")
    cancel(page)

    # two marks can only be sent by a client
    body = page.evaluate(
        """async () => {
      const call = async (op, args) => {
        const r = await fetch('api/v1/call/' + op, {method: 'POST',
          headers: {'Content-Type': 'application/json'}, body: JSON.stringify(args)});
        return [r.status, await r.json()];
      };
      const [, got] = await call('config.get', {project: 'shop-api'});
      const view = got.data ?? got;
      const value = view.surface.environments.map((e, i) => ({name: e.name, slots: e.slots,
        main: i < 2}));
      const out = [];
      for (const dry of [true, false]) {
        const [status, answer] = await call('config.put', {project: 'shop-api',
          changes: [{key: 'environments', value}], base_sha256: view.surface.sha256, dry_run: dry});
        out.push([dry, status, answer.data ?? answer]);
      }
      return out;
    }"""
    )
    for dry, status, answer in body:
        print("two marks, dry" if dry else "two marks, write", status, json.dumps(answer)[:400])
    print("  file unchanged:", path.read_bytes() == original)
