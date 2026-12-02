# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""CR-545 Verifier's own run. `vprobe.py before|after phone|desktop|history OUTDIR`.

Reuses scripts/docs_screenshots.py's functions (imported from the worktree), the demo surface and its
board. `before` serves the base's web client (git archive of 55f9b451, `serve --ui`), `after` the
worktree's files. Prints `name json` lines; screenshots (demo only) go in OUTDIR.
"""

import json
import shutil
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

WT = Path(r"C:\Users\gaeta\Projets\chantier.worktrees\batch-33-CR-545")
BASE = "55f9b451"
sys.path.insert(0, str(WT / "scripts"))
import docs_screenshots as d  # noqa: E402
from playwright.sync_api import sync_playwright  # noqa: E402

MODE, KIND, OUT = sys.argv[1], sys.argv[2], Path(sys.argv[3])
WEB = "skills/chantier/scripts/cli/src/chantier/clients/web"


def base_ui(work: Path) -> Path:
    tar = work / "web.tar"
    subprocess.run(["git", "-C", str(WT), "archive", "-o", str(tar), BASE, WEB], check=True)
    with tarfile.open(tar) as t:
        t.extractall(work / "base", filter="data")
    return work / "base" / WEB


def patch_ui(ui: Path) -> None:
    real = d.subprocess.Popen

    def popen(cmd, *a, **k):
        if "serve" in cmd:
            cmd = [*cmd, "--ui", str(ui)]
        return real(cmd, *a, **k)

    d.subprocess.Popen = popen


def out(name, value):
    print(name, json.dumps(value), flush=True)


def touch_scroll(page, cdp, x, y, dx=0, dy=0, steps=12):
    """A real touch swipe (CDP Input.dispatchTouchEvent: touchStart, touchMove steps, touchEnd) from
    (x, y) to (x - dx, y - dy): dy > 0 scrolls the content down, dx > 0 to the right."""
    cdp.send("Input.dispatchTouchEvent", {"type": "touchStart", "touchPoints": [{"x": x, "y": y}]})
    for i in range(1, steps + 1):
        cdp.send("Input.dispatchTouchEvent", {"type": "touchMove", "touchPoints": [{"x": x - dx * i / steps, "y": y - dy * i / steps}]})
        page.wait_for_timeout(16)
    cdp.send("Input.dispatchTouchEvent", {"type": "touchEnd", "touchPoints": []})
    page.wait_for_timeout(500)


def tap_el(page, cdp, sel):
    """A touch tap at the element's centre, with no scrolling into view first."""
    page.wait_for_timeout(1500)  # a fling in progress or a screenshot just taken swallows a tap
    x, y = page.evaluate("(s) => { const b = document.querySelector(s).getBoundingClientRect(); return [b.left + b.width / 2, b.top + b.height / 2]; }", sel)
    out("tap at", [round(x), round(y), page.evaluate("([x, y]) => { const e = document.elementFromPoint(x, y); return (e ? e.tagName + '.' + e.className : null) + ' main=' + document.querySelector('.main').scrollTop; }", [x, y])])
    cdp.send("Input.dispatchTouchEvent", {"type": "touchStart", "touchPoints": [{"x": x, "y": y}]})
    page.wait_for_timeout(60)
    cdp.send("Input.dispatchTouchEvent", {"type": "touchEnd", "touchPoints": []})


def touch_to_end(page, cdp, sel, x, y, axis="y"):
    key = "scrollTop" if axis == "y" else "scrollLeft"
    prev = -1
    for _ in range(40):
        cur = page.evaluate(f"() => document.querySelector('{sel}').{key}")
        if cur == prev:
            break
        prev = cur
        touch_scroll(page, cdp, x, y, dx=300 if axis == "x" else 0, dy=400 if axis == "y" else 0)
    return page.evaluate(f"() => document.querySelector('{sel}').{key}")


SHELL = """() => {
  const q = (s) => document.querySelector(s);
  const r = (e) => { const b = e.getBoundingClientRect(); return { top: Math.round(b.top), bottom: Math.round(b.bottom), h: Math.round(b.height) }; };
  const m = q('.main'), bar = q('.bnav');
  const items = [...document.querySelectorAll('#view *')].filter((e) => {
    const b = e.getBoundingClientRect(); return b.height > 0 && getComputedStyle(e).position !== 'fixed'; });
  const last = Math.max(...items.map((e) => e.getBoundingClientRect().bottom));
  return { appH: getComputedStyle(q('.app')).height, appRect: r(q('.app')), token: getComputedStyle(document.documentElement).getPropertyValue('--bar-height').trim(),
    bar: r(bar), barPos: getComputedStyle(bar).position, main: r(m), mainSh: m.scrollHeight, mainCh: m.clientHeight, mainScrollTop: Math.round(m.scrollTop),
    atEnd: Math.abs(m.scrollTop + m.clientHeight - m.scrollHeight) <= 1, lastBottom: Math.round(last), lastAboveBar: Math.round(last) <= Math.round(bar.getBoundingClientRect().top),
    padB: getComputedStyle(m).paddingBottom, visual: Math.round(visualViewport.height) };
}"""

LAYER = """(sel) => { const e = document.querySelector(sel); const bar = document.querySelector('.bnav').getBoundingClientRect();
  if (!e) return null; const b = e.getBoundingClientRect();
  return { bottom: Math.round(b.bottom), barTop: Math.round(bar.top), gap: Math.round(bar.top - b.bottom), clears: b.bottom <= bar.top }; }"""

TRI = """() => { const q = (s) => document.querySelector(s);
  const bodies = [...document.querySelectorAll('.tri > .column > .column-body')];
  return { main: q('.main').scrollTop, mainSh: q('.main').scrollHeight, mainCh: q('.main').clientHeight,
    tri: q('.tri').scrollLeft, triH: Math.round(q('.tri').getBoundingClientRect().height), viewH: Math.round(q('#view').getBoundingClientRect().height),
    bodies: bodies.map((b) => b.scrollTop), p1: [...document.querySelectorAll('[data-fold="P1"]')].map((h) => h.getAttribute('aria-expanded') ?? h.className), cards: document.querySelectorAll('.tri .pi').length, folded: localStorage.getItem('chantier.triageFolded'), p1box: (() => { const h = document.querySelector('[data-fold="P1"]'); const b = h.getBoundingClientRect(); return [Math.round(b.left), Math.round(b.top), Math.round(b.width), Math.round(b.height)]; })() }; }"""


def shells(page, cdp, url, views, mid_x=187):
    for view, proj in views:
        d.goto(page, url, view, proj)
        pre = page.evaluate(SHELL)
        y0 = round(page.evaluate("() => innerHeight") * 0.8)
        end = touch_to_end(page, cdp, ".main", mid_x, y0)
        post = page.evaluate(SHELL)
        out(f"shell {view} {proj} before-scroll", pre)
        out(f"shell {view} {proj} after-touch-scroll-to-end (scrollTop {end})", post)
        page.screenshot(path=str(OUT / f"{view}-{'all' if proj == '*' else proj}-end-{KIND}.png"), animations="disabled", caret="hide")


def phone(page, cdp, url):
    shells(page, cdp, url, [("inbox", "shop-api"), ("inbox", "*"), ("prs", "shop-api"), ("prs", "*"), ("dashboard", "*"), ("dashboard", "shop-api")])
    # toast and selection bar against the bar
    d.goto(page, url, "triage", "shop-api")
    page.evaluate("async () => { const m = await import(new URL('js/ui/toast.js', location.href)); m.toast('probe toast'); }")
    page.wait_for_timeout(300)
    out("toast vs bar", page.evaluate(LAYER, ".toast"))
    page.wait_for_timeout(5000)
    page.locator(".tri .pi").first.tap(position={"x": 12, "y": 12})
    page.wait_for_timeout(400)
    out("selbar vs bar", page.evaluate(LAYER, ".selbar"))
    page.screenshot(path=str(OUT / "selbar-phone.png"), animations="disabled", caret="hide")

    # Home
    d.goto(page, url, "home", "shop-api")
    out("home tiles", page.evaluate("""() => [...document.querySelectorAll('.home .tiles > .kpi')].map((k) => { const b = k.getBoundingClientRect();
        return { top: Math.round(b.top), left: Math.round(b.left), w: Math.round(b.width), h: Math.round(b.height), scrollW: k.scrollWidth, clientW: k.clientWidth, text: k.innerText.replace(/\\n/g, ' | ') }; })"""))
    page.screenshot(path=str(OUT / "home-phone.png"), animations="disabled", caret="hide")

    # Triage
    d.goto(page, url, "triage", "shop-api")
    out("triage at load", page.evaluate(TRI))
    page.screenshot(path=str(OUT / "triage-phone.png"), animations="disabled", caret="hide")
    # swipe to column 2 by touch (page.evaluate for the position of a column)
    tri_box = page.evaluate("() => { const b = document.querySelector('.tri').getBoundingClientRect(); return [b.left, b.top, b.width, b.height]; }")
    out("tri box", tri_box)
    touch_scroll(page, cdp, 340, tri_box[1] + 18, dx=304)
    # scroll column 2's body by touch
    page.evaluate("() => { const b = document.querySelectorAll('.tri > .column')[1].querySelector(':scope > .column-body'); b.scrollTop = 120; }")
    page.wait_for_timeout(300)
    page.evaluate("() => { document.querySelector('.main').scrollTop = 40; }")
    page.wait_for_timeout(200)
    b4 = page.evaluate(TRI)
    out("triage scrolled (swipe, column body 120)", b4)
    heads = page.evaluate("""() => { const col = document.querySelectorAll('.tri > .column')[1]; const body = col.querySelector(':scope > .column-body');
      const bt = body.getBoundingClientRect().top; const ct = col.getBoundingClientRect().top;
      return { columnHead: (() => { const h = col.querySelector(':scope > .column-head'); const b = h.getBoundingClientRect(); return { top: Math.round(b.top - ct), pos: getComputedStyle(h).position, inBody: body.contains(h) }; })(),
        laneHeads: [...body.querySelectorAll('.column-lane > .column-head')].map((h) => ({ pos: getComputedStyle(h).position, topInBody: Math.round(h.getBoundingClientRect().top - bt), text: h.innerText.replace(/\\n/g, ' ') })), bodyScrollTop: body.scrollTop, bodyScrollH: body.scrollHeight }; }""")
    out("sticky heads while column body scrolled 120", heads)
    page.screenshot(path=str(OUT / "triage-scrolled-phone.png"), animations="disabled", caret="hide")
    was = page.evaluate("() => localStorage.getItem('chantier.triageFolded')")
    for attempt in (1, 2, 3):
        tap_el(page, cdp, '.column-head[data-fold="P1"]')
        page.wait_for_timeout(600)
        if page.evaluate("() => localStorage.getItem('chantier.triageFolded')") != was:
            break
        out("fold tap did not register, attempt", attempt)
    a4 = page.evaluate(TRI)
    out("triage after P1 fold", a4)
    out("triage fold kept", {"main": b4["main"] == a4["main"], "tri": b4["tri"] == a4["tri"], "bodies": b4["bodies"] == a4["bodies"], "before": b4, "after": a4})
    page.evaluate("() => { localStorage.removeItem('chantier.triageFolded'); }")
    d.goto(page, url, "triage", "shop-api")
    # last column
    touch_to_end(page, cdp, '.tri', 340, tri_box[1] + 18, axis='x')
    page.wait_for_timeout(600)
    last = page.evaluate("""() => { const tri = document.querySelector('.tri'); const col = document.querySelector('[data-key="tri-last"]');
      return { triScrollLeft: tri.scrollLeft, triMax: tri.scrollWidth - tri.clientWidth, triH: Math.round(tri.getBoundingClientRect().height),
        lanes: [...col.querySelectorAll(':scope .column-lane')].map((l) => { const b = l.querySelector(':scope > .column-body'); const r = l.getBoundingClientRect();
          return { head: l.querySelector('.column-head').innerText.replace(/\\n/g, ' '), top: Math.round(r.top), h: Math.round(r.height), bodySh: b && b.scrollHeight, bodyCh: b && b.clientHeight, ovf: b && getComputedStyle(b).overflowY }; }) }; }""")
    out("last column", last)
    page.screenshot(path=str(OUT / "triage-last-column-phone.png"), animations="disabled", caret="hide")
    # each half scrolled by touch
    res = []
    for i in range(len(last["lanes"])):
        info = page.evaluate("(i) => { const l = document.querySelectorAll('[data-key=\"tri-last\"] .column-lane')[i]; const b = l.querySelector(':scope > .column-body'); const r = b.getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2, b.scrollHeight - b.clientHeight]; }", i)
        touch_scroll(page, cdp, info[0], info[1], dy=60)
        st = page.evaluate("(i) => document.querySelectorAll('[data-key=\"tri-last\"] .column-lane')[i].querySelector(':scope > .column-body').scrollTop", i)
        res.append({"lane": i, "overflow": info[2], "scrollTopAfterTouch": st})
    out("last column halves touch-scrolled", res)
    page.screenshot(path=str(OUT / "triage-last-column-scrolled-phone.png"), animations="disabled", caret="hide")

    # Batch redraws
    for tab, sel in [("kanban", ".board"), ("graph", ".gscroll")]:
        d.goto(page, url, f"batch&t={tab}", "shop-api")
        page.wait_for_timeout(300)
        page.evaluate(f"() => {{ const e = document.querySelector('{sel}'); e.scrollLeft = e.scrollWidth; e.__mark = 1; }}")
        page.wait_for_timeout(200)
        b0 = page.evaluate(f"() => {{ const e = document.querySelector('{sel}'); return [e.scrollLeft, e.scrollWidth, e.clientWidth]; }}")
        page.evaluate("""async () => { const p = await import(new URL('js/core/paint.js', location.href));
          const s = await import(new URL('js/core/store.js', location.href));
          p.forget(document.querySelector('#view')); s.update({ minute: s.snapshot().minute + 1 }); }""")
        page.wait_for_timeout(500)
        b1 = page.evaluate(f"() => {{ const e = document.querySelector('{sel}'); return [e.scrollLeft, e.scrollWidth, e.clientWidth, e.__mark === 1]; }}")
        out(f"batch {tab} {sel} scrollLeft across a forced redraw", {"before": b0, "after": b1, "kept": b0[0] == b1[0], "sameElement(false means element was replaced)": b1[3]})


def batchmain(page, url):
    """The Batch view at head f365afc: its graph is one vertical column, so the page's own scroller
    (.main) is what a redraw must keep. Scroll .main, force a redraw (no markup change and a changed
    minute), compare."""
    for tab in ("graph", "kanban", "cards"):
        d.goto(page, url, f"batch&t={tab}", "shop-api")
        page.wait_for_selector({"graph": ".graph [data-band]", "kanban": ".board .column", "cards": ".batch .paper, .batch .tcard, .batch [data-key]"}[tab], state="attached", timeout=20000)
        page.wait_for_timeout(1500)
        page.screenshot(path=str(OUT / f"batch-{tab}-phone.png"), animations="disabled", caret="hide")
        info = page.evaluate("() => { const m = document.querySelector('.main'); return [m.scrollHeight, m.clientHeight, m.scrollTop]; }")
        out(f"batch {tab} main before", info)
        page.evaluate("() => { const m = document.querySelector('.main'); m.scrollTop = Math.min(120, m.scrollHeight - m.clientHeight); }")
        page.wait_for_timeout(300)
        b0 = page.evaluate("() => document.querySelector('.main').scrollTop")
        page.evaluate("""async () => { const p = await import(new URL('js/core/paint.js', location.href));
          const s = await import(new URL('js/core/store.js', location.href));
          p.forget(document.querySelector('#view')); s.update({ minute: s.snapshot().minute + 1 }); }""")
        page.wait_for_timeout(600)
        b1 = page.evaluate("() => document.querySelector('.main').scrollTop")
        out(f"batch {tab} .main scrollTop across a forced redraw", {"before": b0, "after": b1, "kept": b0 == b1, "scrollable": info[0] > info[1]})


def history(page, url):
    for hp in ("", "&hp=week", "&hp=month"):
        d.goto(page, url, f"history{hp}", "shop-api")
        import time as _t
        _t0 = _t.time()
        try:
            page.wait_for_selector(".hrow", timeout=20000)
        except Exception as e:
            out("history rows never appeared in 20s", str(e)[:80])
        out(f"history{hp or ' day'} rows after wait (s)", round(_t.time() - _t0, 1))
        out(f"history{hp or ' day'} chronological", page.evaluate("""() => ({ viewH: Math.round(document.querySelector('#view').getBoundingClientRect().height), mainSh: document.querySelector('.main').scrollHeight,
          title: document.querySelector('.histview h2, .histview h1')?.innerText, kinds: [...document.querySelectorAll('.hrow')].length,
          switch: [...document.querySelectorAll('[data-hv]')].map((b) => [b.dataset.hv, b.innerText, b.getAttribute('aria-pressed')]) })"""))
        if hp == "":
            page.screenshot(path=str(OUT / "history-chronological-phone.png"), animations="disabled", caret="hide")
        if not page.locator('[data-hv="state"]').count():
            continue
        page.locator('[data-hv="state"]').tap()
        page.wait_for_timeout(400)
        out(f"history{hp or ' day'} by state", page.evaluate("""() => ({ viewH: Math.round(document.querySelector('#view').getBoundingClientRect().height), mainSh: document.querySelector('.main').scrollHeight,
          groups: [...document.querySelectorAll('.hgroup')].map((g) => [g.querySelector('h3').innerText.replace(/\\n/g, ' '), g.querySelectorAll('.hrow').length]),
          pref: localStorage.getItem('chantier.historyView'), pressed: [...document.querySelectorAll('[data-hv]')].map((b) => [b.dataset.hv, b.getAttribute('aria-pressed')]), url: location.search.replace(/key=[^&]*/, 'key=X') })"""))
        if hp == "":
            page.screenshot(path=str(OUT / "history-by-state-phone.png"), animations="disabled", caret="hide")
        page.reload()
        d.settle(page)
        out(f"history{hp or ' day'} after reload", page.evaluate("""() => ({ pressed: [...document.querySelectorAll('[data-hv]')].map((b) => [b.dataset.hv, b.getAttribute('aria-pressed')]),
          groups: [...document.querySelectorAll('.hgroup h3')].map((h) => h.innerText.replace(/\\n/g, ' ')) })"""))
        # a different page of the same view keeps it
        page.evaluate("() => { const b = document.querySelector('[data-hp=\"week\"]'); if (b) b.click(); }")
        page.wait_for_timeout(500)
        out(f"history{hp or ' day'} after period chip click", page.evaluate("() => ({ pressed: [...document.querySelectorAll('[data-hv]')].map((b) => [b.dataset.hv, b.getAttribute('aria-pressed')]) })"))
        # back to chronological, and persists
        page.locator('[data-hv="chronological"]').tap()
        page.wait_for_timeout(300)
        out(f"history{hp or ' day'} switched back", page.evaluate("() => ({ pref: localStorage.getItem('chantier.historyView'), groups: document.querySelectorAll('.hgroup').length, days: document.querySelectorAll('.hday').length })"))
        page.evaluate("() => localStorage.removeItem('chantier.historyView')")


def scan(page, url):
    """Look through the demo's History pages (each project, All projects, month by month) for a
    page that holds a dropped or a releases event, By state."""
    for proj in ("*", "shop-api", "mobile-app", "docs-portal"):
        d.goto(page, url, "history&hp=month", proj)
        page.evaluate("() => localStorage.setItem('chantier.historyView', 'state')")
        page.reload()
        d.settle(page)
        for i in range(8):
            r = page.evaluate("""() => ({ title: document.querySelector('.histview h2, .histview h1')?.innerText, groups: [...document.querySelectorAll('.hgroup')].map((g) => [g.querySelector('h3').innerText.replace(/[ ]*[^ -~]+[ ]*/g, ' '), g.querySelectorAll('.hrow').length]),
              figs: [...document.querySelectorAll('.histview .kpi')].map((k) => k.innerText.replace(/[ ]*[^ -~]+[ ]*/g, ' ')) })""")
            out(f"scan {proj} month-{i}", r)
            if len(r["groups"]) >= 3:
                page.screenshot(path=str(OUT / f"scan-{proj.replace('*', 'all')}-{i}.png"), animations="disabled", caret="hide")
            prev = page.locator('[data-hd]').first
            if not prev.get_attribute("data-hd"):
                break
            prev.click()
            page.wait_for_timeout(700)


SYNTH = {}


def synth_socket(ws):
    """d.fix_board_socket's job, plus: the History answer gets one dropped and one release event
    added (the demo holds none), cloned from a real event of the answer, so the four groups can be
    seen. The page's WebSocket frames are the only thing changed; the demo and the server are not."""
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
            data = frame.get("data")
            board = (frame.get("t") == "result" and frame.get("id") in board_calls) or (frame.get("t") == "event" and frame.get("topic") == "board")
            if board and isinstance(data, dict):
                d.fix_board(data)
                message = json.dumps(frame)
            elif isinstance(data, dict) and isinstance(data.get("days"), list) and data["days"] and data["days"][0]["items"]:
                day = data["days"][0]
                first = day["items"][0]
                SYNTH["first"] = first
                drop = {**first, "kind": "dropped", "cr": "CR-900", "title": "A dropped item of the demo (added by the check)", "to": "6-trash", "at": first["at"]}
                rel = {**first, "kind": "release", "cr": "v1.4.0", "title": "Release 1.4.0 (added by the check)", "version": "1.4.0", "batch": None, "to": None}
                day["items"] = [*day["items"], drop, rel]
                day["counts"] = {**day["counts"], "dropped": day["counts"].get("dropped", 0) + 1, "releases": day["counts"].get("releases", 0) + 1}
                data["totals"] = {**data["totals"], "dropped": data["totals"]["dropped"] + 1, "releases": data["totals"]["releases"] + 1}
                message = json.dumps(frame)
        ws.send(message)

    ws.on_message(from_page)
    server.on_message(from_server)


def groups4(page, url):
    d.goto(page, url, "history", "shop-api")
    page.evaluate("() => localStorage.setItem('chantier.historyView', 'state')")
    page.reload()
    d.settle(page)
    out("event keys", sorted(SYNTH.get("first", {})))
    out("synthetic four groups", page.evaluate("""() => ({ pressed: [...document.querySelectorAll('[data-hv]')].map((b) => [b.dataset.hv, b.getAttribute('aria-pressed')]),
      groups: [...document.querySelectorAll('.hgroup')].map((g) => [g.querySelector('h3').innerText.replace(/[ ]*[^ -~]+[ ]*/g, ' '), g.querySelectorAll('.hrow').length]),
      rowsInGroup: [...document.querySelectorAll('.hgroup')].map((g) => [...g.querySelectorAll('.hrow .hat')].map((e) => e.innerText)), viewH: Math.round(document.querySelector('#view').getBoundingClientRect().height) })"""))
    page.screenshot(path=str(OUT / "history-four-groups.png"), animations="disabled", caret="hide")
    page.evaluate("() => localStorage.setItem('chantier.historyView', 'chronological')")
    page.reload()
    d.settle(page)
    out("synthetic chronological", page.evaluate("""() => ({ days: document.querySelectorAll('.hday').length, rows: document.querySelectorAll('.hrow').length })"""))
    # a filter hides a kind: By state keeps the same filters
    page.evaluate("() => localStorage.setItem('chantier.historyView', 'state')")
    page.reload()
    d.settle(page)
    page.locator('[data-hfk="opened"]').click()
    page.wait_for_timeout(400)
    out("synthetic by state with PR opened filtered off", page.evaluate("""() => ({ groups: [...document.querySelectorAll('.hgroup h3')].map((h) => h.innerText.replace(/[ ]*[^ -~]+[ ]*/g, ' ')) })"""))
    # a row opens what it opens in chronological: its key
    rows = page.evaluate("() => [...document.querySelectorAll('.hgroup .hrow')].map((r) => [r.dataset.key, r.getAttribute('data-open') ?? r.getAttribute('data-opener'), r.getAttribute('tabindex'), r.title])")
    out("by state rows attributes", rows)


def desktop(page, cdp, url):
    d.goto(page, url, "triage", "shop-api")
    page.wait_for_selector(".tri .column", state="attached")
    page.wait_for_timeout(500)
    out("desktop triage", page.evaluate("""() => { const q = (s) => document.querySelector(s);
      return { main: [q('.main').scrollHeight, q('.main').clientHeight], tri: Math.round(q('.tri').getBoundingClientRect().height), triScrollW: [q('.tri').scrollWidth, q('.tri').clientWidth],
        columns: [...document.querySelectorAll('.tri > .column')].map((c) => { const b = c.querySelector(':scope > .column-body'); const r = c.getBoundingClientRect();
          return { key: c.dataset.key, left: Math.round(r.left), w: Math.round(r.width), bottom: Math.round(r.bottom), bodySh: b ? b.scrollHeight : null, bodyCh: b ? b.clientHeight : null, ovf: b ? getComputedStyle(b).overflowY : null }; }),
        lastLanes: [...document.querySelectorAll('[data-key="tri-last"] .column-lane')].map((l) => Math.round(l.getBoundingClientRect().height)), viewport: [innerWidth, innerHeight] }; }"""))
    page.screenshot(path=str(OUT / "desktop-triage.png"), animations="disabled", caret="hide")
    page.evaluate("() => { const b = document.querySelectorAll('.tri > .column')[1].querySelector(':scope > .column-body'); b.scrollTop = 150; }")
    page.wait_for_timeout(300)
    out("desktop triage col2 scrolled head positions", page.evaluate("""() => { const col = document.querySelectorAll('.tri > .column')[1]; const body = col.querySelector(':scope > .column-body');
      const bt = body.getBoundingClientRect().top; const ch = col.querySelector(':scope > .column-head').getBoundingClientRect();
      return { bodyScrollTop: body.scrollTop, colHeadTop: Math.round(ch.top), colHeadBottom: Math.round(ch.bottom), bodyTop: Math.round(bt),
        laneHeads: [...body.querySelectorAll('.column-lane > .column-head')].map((h) => Math.round(h.getBoundingClientRect().top - bt)) }; }"""))
    page.screenshot(path=str(OUT / "desktop-triage-scrolled.png"), animations="disabled", caret="hide")
    page.locator('.column-head[data-fold="P1"]').first.click()
    page.wait_for_timeout(500)
    out("desktop triage after P1 fold", page.evaluate("() => ({ body2: document.querySelectorAll('.tri > .column')[1].querySelector(':scope > .column-body').scrollTop, main: document.querySelector('.main').scrollTop })"))
    page.screenshot(path=str(OUT / "desktop-triage-folded.png"), animations="disabled", caret="hide")
    for tab in ("kanban", "graph"):
        d.goto(page, url, f"batch&t={tab}", "shop-api")
        page.wait_for_timeout(300)
        out(f"desktop batch {tab}", page.evaluate("""() => { const q = (s) => document.querySelector(s); const m = q('.main'); const bd = q('.board') || q('.gscroll');
          return { main: [m.scrollHeight, m.clientHeight], board: bd && [bd.scrollWidth, bd.clientWidth, Math.round(bd.getBoundingClientRect().height)], viewH: Math.round(q('#view').getBoundingClientRect().height), vp: [innerWidth, innerHeight] }; }"""))
        page.screenshot(path=str(OUT / f"desktop-batch-{tab}.png"), animations="disabled", caret="hide")
    for view in ("home", "inbox", "history"):
        d.goto(page, url, view, "shop-api")
        out(f"desktop {view}", page.evaluate("() => ({ main: [document.querySelector('.main').scrollHeight, document.querySelector('.main').clientHeight], bar: document.querySelector('.bnav') ? getComputedStyle(document.querySelector('.bnav')).display : null })"))


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    work = Path(tempfile.mkdtemp(prefix="chantier-vprobe-"))
    proc = None
    try:
        if MODE == "before":
            patch_ui(base_ui(work))
        surface = d.make_surface(work)
        (work / "home").mkdir()
        proc, url = d.start_board(surface, work / "home")
        with sync_playwright() as pw:
            br = pw.chromium.launch()
            if KIND == "desktop":
                ctx = br.new_context(viewport={"width": 1400, "height": 860}, locale="en-US", timezone_id="UTC", device_scale_factor=1, reduced_motion="reduce")
            elif KIND == "short":
                ctx = br.new_context(viewport={"width": 375, "height": 420}, locale="en-US", timezone_id="UTC", is_mobile=True, has_touch=True, device_scale_factor=1, reduced_motion="reduce")
            else:
                ctx = br.new_context(viewport={"width": 375, "height": 812}, locale="en-US", timezone_id="UTC", is_mobile=True, has_touch=True, device_scale_factor=1, reduced_motion="reduce")
            ctx.clock.set_fixed_time(d.CLOCK)
            ctx.route_web_socket("**/api/v1/ws", synth_socket if KIND == "groups4" else d.fix_board_socket)
            ctx.route("**/api/v1/call/board.get", d.fix_board_call)
            page = ctx.new_page()
            cdp = ctx.new_cdp_session(page)
            {"groups4": lambda: groups4(page, url), "batchmain": lambda: batchmain(page, url), "scan": lambda: scan(page, url), "short": lambda: shells(page, cdp, url, [("inbox", "shop-api"), ("inbox", "*"), ("prs", "shop-api"), ("prs", "*"), ("dashboard", "shop-api"), ("dashboard", "*")]), "phone": lambda: phone(page, cdp, url), "history": lambda: history(page, url), "desktop": lambda: desktop(page, cdp, url)}[KIND]()
            br.close()
    finally:
        if proc:
            d.stop(proc)
        shutil.rmtree(work, ignore_errors=True)


main()
