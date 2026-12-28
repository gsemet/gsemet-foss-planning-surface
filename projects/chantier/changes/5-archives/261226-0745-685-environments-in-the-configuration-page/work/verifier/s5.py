# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""C7: keyboard only, a read-only key, 375 px; comments on removing the middle and the first entry;
rename line and Save bar captures; French words."""

import sys

from lib import board, capture, click, put, root_file, state, to_section, wait
from setup_text import ROOT_FILE

url, ro, name = sys.argv[1], sys.argv[2], sys.argv[3]
path = root_file(name)
path.write_bytes(ROOT_FILE.encode())

WHERE = """() => { const e = document.activeElement; if (!e) return null;
  const r = e.closest('.envrow'); const all = [...document.querySelectorAll('.envrow')];
  const label = e.getAttribute('aria-label') || [...(e.labels || [])].map(l => l.textContent.trim()).join(' ')
    || e.textContent.trim();
  const box = getComputedStyle(e);
  return (r ? 'row' + all.indexOf(r) + ' ' : '') + e.tagName.toLowerCase()
    + (e.dataset.field ? '[' + e.dataset.field + ']' : '') + ' "' + label.slice(0, 40) + '"'
    + ' outline=' + box.outlineStyle + '/' + box.outlineWidth; }"""


def where(page):
    return page.evaluate(WHERE)


def tab(page, n=1, shift=False):
    for _ in range(n):
        page.keyboard.press("Shift+Tab" if shift else "Tab")
        print("  focus:", where(page))


with board(url, name, height=1500) as page:
    print("=== keyboard only")
    page.locator('[data-set="surface.slots"]').focus()
    print("  from:", where(page))
    tab(page, 8)
    for _ in range(20):
        page.keyboard.press("Tab")
        if page.evaluate("document.activeElement.matches('[data-env-add]')"):
            break
    print("  reached:", where(page))
    page.keyboard.press("Enter")
    wait(page)
    print("  after Enter on Add:", where(page))
    # typed without waiting for any dry run
    page.keyboard.type("Rig", delay=40)
    page.keyboard.press("Tab")
    page.keyboard.type("gpu, windows", delay=40)
    page.keyboard.press("Tab")
    page.keyboard.type("4", delay=40)
    page.keyboard.press("Tab")
    page.keyboard.type("under the stairs", delay=40)
    page.keyboard.press("Tab")
    wait(page)
    print("  focus after typing:", where(page))
    state(page, name, "added by keyboard, typed with no wait")
    page.keyboard.press("Space")  # the mark, on the new row
    wait(page)
    print("  after Space:", where(page))
    state(page, name, "marked by keyboard")
    page.keyboard.press("Space")
    wait(page)
    print("  after Space again:", where(page))
    # to the first Remove, back with Shift+Tab
    for _ in range(30):
        page.keyboard.press("Shift+Tab")
        if page.evaluate("document.activeElement.matches('[data-env-rm]')"):
            break
    print("  back to:", where(page))
    page.keyboard.press("Enter")
    wait(page)
    print("  after Enter on Remove:", where(page))
    state(page, name, "removed by keyboard")
    for _ in range(40):
        page.keyboard.press("Tab")
        if page.evaluate("document.activeElement.matches('[data-save]')"):
            break
    print("  reached:", where(page))
    page.keyboard.press("Enter")
    wait(page)
    state(page, name, "saved by keyboard")
    print(path.read_text("utf-8"))

    print("=== comments: remove the middle entry, then the first")
    path.write_bytes(ROOT_FILE.encode())
    page.reload()
    page.wait_for_selector(".envrow")
    wait(page)
    page.locator(".envrow").nth(1).locator("[data-env-rm]").click()
    wait(page)
    click(page, "[data-save]")
    print(path.read_text("utf-8"))
    path.write_bytes(ROOT_FILE.encode())
    page.reload()
    page.wait_for_selector(".envrow")
    wait(page)
    page.locator(".envrow").nth(0).locator("[data-env-main]").uncheck()
    wait(page)
    page.locator(".envrow").nth(0).locator("[data-env-rm]").click()
    wait(page)
    click(page, "[data-save]")
    print(path.read_text("utf-8"))

    print("=== captures: Save bar, rename line")
    path.write_bytes(ROOT_FILE.encode())
    page.reload()
    page.wait_for_selector(".envrow")
    wait(page)
    page.set_viewport_size({"width": 1400, "height": 860})
    put(page, 1, "name", "Notebook")
    state(page, name, "renamed")
    to_section(page)
    capture(page, "rename-savebar-pc")

print("=== read-only key")
path.write_bytes(ROOT_FILE.encode())
original = path.read_bytes()
with board(ro, name, height=1500) as page:
    print("controls:", page.eval_on_selector_all(
        ".envs input, .envs button",
        "els => els.map(e => (e.dataset.field || e.textContent || e.type) + (e.disabled ? ':disabled' : ':ENABLED'))"))
    state(page, name, "read-only page")
    page.locator(".envrow").nth(0).locator('[data-field="name"]').click(force=True)
    page.keyboard.type("Zed")
    page.locator("[data-env-add]").click(force=True)
    wait(page)
    state(page, name, "after trying to type and add")
    for dry in (True, False):
        got = page.evaluate(
            """async (dry) => { const r = await fetch('api/v1/call/config.put', {method: 'POST',
              headers: {'Content-Type': 'application/json'},
              body: JSON.stringify({project: 'shop-api', dry_run: dry,
                changes: [{key: 'environments', value: null}]})});
              return [r.status, (await r.text()).slice(0, 300)]; }""", dry)
        print("config.put dry_run", dry, "with the read key:", got)
    print("file unchanged:", path.read_bytes() == original)
    to_section(page)
    capture(page, "readonly-pc")

print("=== 375 px")
for who, link in (("write", url), ("read", ro)):
    with board(link, name, size="phone", height=1900) as page:
        if who == "write":
            put(page, 1, "name", "Notebook-with-a-very-long-machine-name-and-no-space-in-it")
            put(page, 0, "slots", "many")
        metrics = page.evaluate(
            """() => { const d = document.documentElement;
              const wide = [...document.querySelectorAll('.config .envs *, .config .dock *')]
                .filter(e => e.getBoundingClientRect().right > d.clientWidth + 0.5
                  || e.getBoundingClientRect().left < -0.5).map(e => e.tagName + '.' + e.className);
              const scrollers = [...document.querySelectorAll('.config, .config *')]
                .filter(e => e.scrollWidth > e.clientWidth + 1
                  && ['auto', 'scroll'].includes(getComputedStyle(e).overflowX))
                .map(e => e.tagName + '.' + e.className + ' ' + e.scrollWidth + '>' + e.clientWidth);
              return {vw: innerWidth, client: d.clientWidth, scroll: d.scrollWidth, wide, scrollers}; }""")
        print(who, metrics)
        print(" labels:", page.eval_on_selector_all(
            ".envrow", "r => [...r[0].querySelectorAll('input, button')].map(e => (e.getAttribute('aria-label') || "
            "[...e.labels].map(l => l.textContent.trim()).join(' ')) + ' h=' + Math.round(e.getBoundingClientRect().height))"))
        to_section(page)
        if who == "write":
            capture(page, "phone-long-name-refusal")

print("=== French")
path.write_bytes(ROOT_FILE.encode())
with board(url, name, lang="fr", height=1500) as page:
    put(page, 1, "name", "Portable")
    print(page.locator(".envs").inner_text())
    print("aria:", page.eval_on_selector_all(".envs [aria-label]", "els => els.map(e => e.getAttribute('aria-label'))"))
    state(page, name, "french")
    to_section(page)
    capture(page, "rename-fr-pc")
    click(page, "[data-cancel]")
path.write_bytes(ROOT_FILE.encode())
