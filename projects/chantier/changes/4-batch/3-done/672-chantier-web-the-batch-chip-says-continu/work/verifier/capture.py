# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""Verifier capture for the batch chip: the title row of the real board, on a temporary copy of the
demo under the scratch folder. Usage: capture.py <side> <checkout> <head> <scratch> <evidence>.

It reuses `scripts/docs_screenshots.py` of the head (demo copy, board start, made-up paths) and
stops the board it started with that board's own `board.stop`."""

import json
import os
import shutil
import subprocess
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

from playwright.sync_api import sync_playwright

side, checkout, head, scratch, evidence = sys.argv[1], *map(Path, sys.argv[2:6])
sys.dont_write_bytecode = True
sys.path.insert(0, str(head / "scripts"))
import docs_screenshots as ds  # noqa: E402

for name in [n for n in os.environ if n.startswith("CHANTIER_")]:
    del os.environ[name]

work = scratch / side
work.mkdir(parents=True)
home = work / "home"
home.mkdir()
os.environ["CHANTIER_CONFIG_HOME"] = str(home / "cfg")
os.environ["CHANTIER_T3CODE_DATA"] = str(home / "t3")
os.environ["GH_CONFIG_DIR"] = str(home / "gh")
ds.Cfg.root = checkout.resolve()
ds.Cfg.demo = checkout.resolve() / "docs" / "demo"
ds.set_scrub(work)
surface = ds.make_surface(work)
batch_file = surface / "projects" / "shop-api" / "changes" / "4-batch" / "batch.json"
original = json.loads(batch_file.read_text(encoding="utf-8"))
evidence.mkdir(parents=True, exist_ok=True)

SIZES = {"pc": (1400, 860), "phone": (375, 812), "phone320": (320, 700)}


def record(**changes):
    data = dict(original)
    for key, value in changes.items():
        if value is None:
            data.pop(key, None)
        else:
            data[key] = value
    batch_file.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


MEASURE = """() => {
  const box = (e) => { const r = e.getBoundingClientRect();
    return {l: Math.round(r.left), t: Math.round(r.top), r: Math.round(r.right),
            b: Math.round(r.bottom), w: Math.round(r.width)}; };
  const slot = document.querySelector('#batch-mode');
  const items = [...slot.querySelectorAll('.mpill, .lgpill, .lghint, .ms')]
    .filter((e) => e.offsetParent !== null && e.getBoundingClientRect().width > 0)
    .map((e) => ({cls: e.className.split(' ')[0],
                  text: [...e.childNodes].filter((n) => !(n.classList && n.classList.contains('tip')))
                        .map((n) => n.textContent).join('').trim(), ...box(e),
                  clipped: e.scrollWidth > e.clientWidth + 1 && getComputedStyle(e).overflow !== 'visible'}));
  const over = [];
  for (let i = 0; i < items.length; i++) for (let j = i + 1; j < items.length; j++) {
    const a = items[i], c = items[j];
    if (a.l < c.r && c.l < a.r && a.t < c.b && c.t < a.b) over.push(a.cls + '/' + c.cls);
  }
  const tip = document.querySelector('#mtip');
  const sw = slot.querySelector('.ms');
  return {chip: items.find((i) => i.cls === 'mpill')?.text ?? null,
    tip: tip?.textContent ?? null,
    switch: sw ? [...sw.children].map((c) => c.childNodes[0].textContent) : null,
    items, overlap: over,
    outside: items.filter((i) => i.l < 0 || i.r > innerWidth).map((i) => i.cls),
    scrollWidth: document.documentElement.scrollWidth, innerWidth,
    title: box(document.querySelector('#title')), slot: box(slot)};
}"""


def open_page(browser, url, size, lang, view="batch", project="shop-api"):
    width, height = SIZES[size]
    ctx = browser.new_context(
        viewport={"width": width, "height": height},
        locale="fr-FR" if lang == "fr" else "en-US",
        timezone_id="UTC",
        color_scheme="light",
        reduced_motion="reduce",
        is_mobile=size.startswith("phone"),
        has_touch=size.startswith("phone"),
    )
    ctx.clock.set_fixed_time(ds.CLOCK)
    ctx.route_web_socket("**/api/v1/ws", ds.fix_board_socket)
    ctx.route("**/api/v1/call/board.get", ds.fix_board_call)
    page = ctx.new_page()
    ds.Cfg.lang = lang
    ds.goto(page, url, view, project)
    page.wait_for_selector("#batch-mode .mpill")
    ds.settle(page)
    return ctx, page


def keep(page, name, size):
    """The title row: at laptop size the row's own box, on a phone the screen from the top to
    under the row, so the screen's edges are in the picture."""
    row = page.locator("#batch-mode").locator("..").bounding_box()
    width = SIZES[size][0]
    if size == "pc":
        clip = {"x": row["x"] - 8, "y": row["y"] - 8, "width": row["width"] + 16,
                "height": row["height"] + 16}
    else:
        clip = {"x": 0, "y": 0, "width": width, "height": row["y"] + row["height"] + 8}
    page.screenshot(path=str(evidence / f"{name}-{size}.png"), clip=clip, animations="disabled")


def look(browser, url, label, size, lang, image=None, **kw):
    ctx, page = open_page(browser, url, size, lang, **kw)
    got = page.evaluate(MEASURE)
    if image:
        keep(page, image, size)
    ctx.close()
    print(json.dumps({"side": side, "case": label, "size": size, "lang": lang, **got},
                     ensure_ascii=False))


def stop_board(url):
    key = urllib.parse.parse_qs(urllib.parse.urlsplit(url).query)["k"][0]
    base = url.split("?", 1)[0]
    request = urllib.request.Request(
        base + "api/v1/call/board.stop",
        data=b"{}",
        method="POST",
        headers={"X-Chantier-Board-Key": key, "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=30) as answer:
        print("board.stop:", answer.status, answer.read().decode("utf-8"))


record(delivery="continuous-stack")
proc, url = ds.start_board(surface, home)
print("board started: launcher pid", proc.pid, url.split("?", 1)[0])
try:
    state = surface / ".git" / "chantier" / "board.json"
    for _ in range(100):
        if state.exists():
            break
        time.sleep(0.1)
    entry = json.loads(state.read_text(encoding="utf-8")).get("board", {})
    print("board.json entry: pid", entry.get("pid"), "port", entry.get("port"))
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        langs = ("en", "fr")
        for delivery, tag in (("continuous-stack", "continuous"), ("final", "final")):
            record(delivery=delivery)
            for lang in langs:
                for size in ("pc", "phone"):
                    look(browser, url, tag, size, lang, image=f"{side}-{tag}-{lang}")
                look(browser, url, tag, "phone320", lang,
                     image=f"{side}-{tag}-{lang}" if side == "after" and lang == "fr" else None)

        if side == "after":
            for lang in langs:
                for size in ("pc", "phone"):
                    for label, changes in (
                        ("no-delivery", {"delivery": None}),
                        ("series+final", {"mode": "series", "delivery": "final"}),
                        ("parallel+continuous", {"mode": "parallel", "delivery": "continuous-stack"}),
                        ("direct+final", {"steering": "direct", "delivery": "final"}),
                    ):
                        record(**changes)
                        look(browser, url, label, size, lang)
                    look(browser, url, "closed batch-01", size, lang,
                         view="batch&b=batch-01", project="mobile-app",
                         image=f"after-closed-{lang}" if size == "pc" else None)

            # the tooltip, shown
            for delivery, tag in (("continuous-stack", "continuous"), ("final", "final")):
                record(delivery=delivery)
                for lang in langs:
                    for size in ("pc", "phone"):
                        ctx, page = open_page(browser, url, size, lang)
                        page.locator("#batch-mode .mpill").first.focus()
                        page.wait_for_timeout(500)
                        tip = page.locator("#mtip").bounding_box()
                        row = page.locator("#batch-mode").bounding_box()
                        print(json.dumps({"case": f"tooltip {tag}", "size": size, "lang": lang,
                                          "visible": page.locator("#mtip").is_visible(),
                                          "box": {k: round(v) for k, v in tip.items()}}))
                        bottom = max(tip["y"] + tip["height"], row["y"] + row["height"]) + 8
                        page.screenshot(
                            path=str(evidence / f"after-tooltip-{tag}-{lang}-{size}.png"),
                            clip={"x": 0, "y": 0, "width": SIZES[size][0], "height": bottom},
                        )
                        ctx.close()

            # a switch of the delivery while a page is open, with no reload
            record(delivery="continuous-stack")
            ctx, page = open_page(browser, url, "pc", "en")
            before = page.evaluate(MEASURE)["chip"]
            env = {k: v for k, v in os.environ.items() if k != "VIRTUAL_ENV"}
            done = subprocess.run(
                ["uv", "run", "--no-sync", "--project", str(checkout), "chantier", "--project",
                 str(surface / "projects" / "shop-api"), "order", "delivery", "--note", "final"],
                cwd=surface, env=env, capture_output=True, text=True, encoding="utf-8",
                check=False, timeout=90,
            )
            print("order delivery exit", done.returncode, ds.scrubbed(done.stdout + done.stderr))
            written = json.loads(batch_file.read_text(encoding="utf-8")).get("delivery")
            print("batch.json delivery after the command:", written)
            if written != "final":
                record(delivery="final")
                print("batch.json edited by hand instead")
            page.wait_for_function(
                "() => document.querySelector('#batch-mode .mpill').textContent.startsWith('Final')",
                timeout=90000,
            )
            print("open page, no reload:", before, "->", page.evaluate(MEASURE)["chip"])
            ctx.close()

            # one more pill in the row: the surface's slots figure (a surface limit set)
        (surface / "chantier.yaml").write_text("surface:\n  slots: 6\n", encoding="utf-8")
        for delivery, tag in (("continuous-stack", "continuous"), ("final", "final")):
            record(delivery=delivery)
            for lang in langs:
                for size in ("phone", "phone320"):
                    look(browser, url, f"surface-limit {tag}", size, lang,
                         image=f"{side}-surface-{tag}-{lang}" if size == "phone" and side == "after" else None)
        browser.close()
finally:
    stop_board(url)
    try:
        proc.wait(timeout=60)
        print("launcher pid", proc.pid, "ended, exit", proc.returncode)
    except subprocess.TimeoutExpired:
        print("launcher pid", proc.pid, "STILL RUNNING")
    left = json.loads((surface / ".git" / "chantier" / "board.json").read_text(encoding="utf-8"))
    print("board.json has a board entry after stop:", "board" in left)
