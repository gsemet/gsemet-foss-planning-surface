# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""CR-546 verifier: the Batch page in Chromium, on a copy of the demo's shop-api batch patched so
that two CRs are finished (CR-141, CR-142), five in progress (one blocked) and two coming.

Usage: uv run --script shoot.py <worktree> <before|after> <sha7> <out folder>
Everything runs on a temporary copy of docs/demo (the repository's own harness, scripts/
docs_screenshots.py of the worktree), never on the live planning folder."""

from __future__ import annotations

import json
import shutil
import sys
import tempfile
import time
from pathlib import Path

WT = Path(sys.argv[1]).resolve()
MODE = sys.argv[2]
SHA = sys.argv[3]
OUT = Path(sys.argv[4]).resolve()
OUT.mkdir(parents=True, exist_ok=True)
sys.path.insert(0, str(WT / "scripts"))
import docs_screenshots as ds  # noqa: E402
from playwright.sync_api import sync_playwright  # noqa: E402

assert ds.ROOT == WT, (ds.ROOT, WT)
AFTER = MODE == "after"
PHONE = ds.SIZES["phone"]
PC = ds.SIZES["pc"]


def p(label, value=""):
    print(f"{label}: {value}" if value != "" else label, flush=True)


def patch(surface: Path) -> Path:
    b4 = surface / "projects" / "shop-api" / "changes" / "4-batch"
    data = json.loads((b4 / "batch.json").read_text(encoding="utf-8"))
    for c in data["crs"]:
        if c["id"] == "CR-142":
            c["status"] = "merged"
            c["merged_at"] = "2026-06-18T09:40:00Z"
            c["updated"] = "2026-06-18T09:40:00Z"
            c["path"] = "4-batch/3-done/142-persistent-cart"
        if c["id"] == "CR-147":
            c["after"] = []  # a queued CR that waits for nobody is the batch's "next" one (the tag)
            c["updated"] = "2026-06-18T10:27:00Z"  # a burst (under ten minutes before the clock)
    (b4 / "batch.json").write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    shutil.move(str(b4 / "2-actives" / "142-persistent-cart"), str(b4 / "3-done" / "142-persistent-cart"))
    return b4 / "batch.json"


def edit(batch_json: Path, fn) -> None:
    data = json.loads(batch_json.read_text(encoding="utf-8"))
    fn(data)
    batch_json.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def ctx_for(browser, viewport, phone, storage=None):
    ctx = browser.new_context(viewport=viewport, locale="en-US", timezone_id="UTC", color_scheme="light",
                              reduced_motion="reduce", device_scale_factor=1, is_mobile=phone, has_touch=phone)
    ctx.clock.set_fixed_time(ds.CLOCK)
    ctx.route_web_socket("**/api/v1/ws", ds.fix_board_socket)
    ctx.route("**/api/v1/call/board.get", ds.fix_board_call)
    if storage:
        ctx.add_init_script("for (const [k, v] of Object.entries(%s)) localStorage.setItem(k, v)" % json.dumps(storage))
    return ctx


def shot(page, name, full=False):
    path = OUT / f"{MODE}-{SHA}-{name}.png"
    if full:
        vp = page.viewport_size
        page.set_viewport_size({"width": vp["width"], "height": 2600})
        page.wait_for_timeout(500)
        page.screenshot(path=str(path), animations="disabled")
        page.set_viewport_size(vp)
        page.wait_for_timeout(400)
    else:
        page.screenshot(path=str(path), animations="disabled")
    p("  shot", path.name)


def open_batch(page, url, tab=None):
    ds.goto(page, url, "batch" + (f"&t={tab}" if tab else ""), "shop-api")
    page.wait_for_timeout(700)


STATE = """() => {
  const main = document.querySelector('.main');
  const head = document.querySelector('.main > .head').getBoundingClientRect();
  const nav = document.querySelector('.bnav').getBoundingClientRect();
  const band = document.querySelector('[data-band="progress"]');
  const bh = band ? band.querySelector('.bandh').getBoundingClientRect() : null;
  const sel = document.querySelector('[role=tab][aria-selected=true]');
  return {scrollTop: Math.round(main.scrollTop), headBottom: Math.round(head.bottom), navTop: nav.height ? Math.round(nav.top) : null,
          progressHeadingTop: bh && Math.round(bh.top), progressHeadingBottom: bh && Math.round(bh.bottom),
          tab: sel && sel.dataset.tab};
}"""

LAYOUT = """() => {
  const r = (e) => { if (!e) return null; const b = e.getBoundingClientRect(); return [Math.round(b.left), Math.round(b.top), Math.round(b.right), Math.round(b.bottom)]; };
  const vis = (e) => !!e && getComputedStyle(e).display !== 'none' && e.getBoundingClientRect().height > 0;
  const kpis = [...document.querySelectorAll('.batch .bhead .kpi')];
  const tabs = document.querySelector('.batch .tabs');
  const graph = document.querySelector('.graph');
  const bwrap = document.querySelector('.bwrap');
  const prs = [...bwrap.children].find((c) => !c.classList.contains('gcol'));
  const gcol = bwrap.querySelector('.gcol');
  return {
    kpis: kpis.map((k) => ({label: k.querySelector('.l').textContent, box: r(k), subVisible: vis(k.querySelector('.sub')),
                            meterVisible: vis(k.querySelector('.meter'))})),
    kpiTops: [...new Set(kpis.map((k) => Math.round(k.getBoundingClientRect().top)))],
    tabs: r(tabs), tabSelected: document.querySelector('[role=tab][aria-selected=true]')?.dataset.tab,
    graph: r(graph), graphWidth: graph && Math.round(graph.getBoundingClientRect().width),
    gscrollOverflowsX: (() => { const g = document.querySelector('.gscroll'); return g ? g.scrollWidth > g.clientWidth + 1 : null; })(),
    gcol: r(gcol), prs: r(prs), prsVisible: vis(prs),
    docOverflowX: document.querySelector('.main').scrollWidth > document.querySelector('.main').clientWidth
  };
}"""

NODES = """() => {
  const vis = (e) => !!e && getComputedStyle(e).display !== 'none' && e.getBoundingClientRect().height > 0 && e.getBoundingClientRect().width > 0;
  return [...document.querySelectorAll('.graph .node')].map((n) => {
    const chip = n.querySelector('.card-top > .chip, .card-top > .pri, .card-top > [class*="priority"], .card-top > .card-drop');
    const meta = n.querySelector('.card-meta');
    const items = meta ? [...meta.children] : [];
    return {id: n.dataset.id, band: n.closest('.band').dataset.band,
            chipVisible: vis(chip), chipText: chip && chip.textContent.trim(),
            metaVisible: vis(meta), metaText: meta && meta.textContent.replace(/\\s+/g, ' ').trim(),
            metaItemsVisible: items.filter(vis).map((i) => i.textContent.trim()),
            next: vis(n.querySelector('.tag.queued')) ? n.querySelector('.tag.queued').textContent : null,
            folderLabel: vis(n.querySelector('.lbl')) ? n.querySelector('.lbl').textContent : null,
            burst: vis(n.querySelector('.spark')), badge: vis(n.querySelector('.sb')),
            title: vis(n.querySelector('.card-title, h3, .title')), step: vis(n.querySelector('.np')),
            h: Math.round(n.getBoundingClientRect().height)};
  });
}"""

GRAPH = """() => {
  const g = document.querySelector('.graph');
  const gr = g.getBoundingClientRect();
  const bands = [...g.querySelectorAll('.band')].map((b) => ({id: b.dataset.band, heading: b.querySelector('.bandh').textContent,
    top: Math.round(b.getBoundingClientRect().top), cards: [...b.querySelectorAll('.node')].map((n) => n.dataset.id)}));
  const nodes = [...g.querySelectorAll('.node')].map((n) => ({id: n.dataset.id, r: n.getBoundingClientRect()}));
  const finished = new Set(bands.find((b) => b.id === 'finished')?.cards ?? []);
  const arrows = [...g.querySelectorAll('svg.edges:not(.top) path[data-from]')].map((a) => {
    const len = a.getTotalLength();
    let crossing = [];
    for (let i = 0; i <= 200; i++) {
      const pt = a.getPointAtLength(len * i / 200);
      const x = pt.x + gr.left, y = pt.y + gr.top;
      for (const n of nodes) {
        if (n.id === a.dataset.from || n.id === a.dataset.to) continue;
        if (x > n.r.left + 1 && x < n.r.right - 1 && y > n.r.top + 1 && y < n.r.bottom - 1 && !crossing.includes(n.id)) crossing.push(n.id);
      }
      // the end points on their own cards are on the right edge; interior of own cards is not checked
    }
    const bb = a.getBBox();
    return {from: a.dataset.from, to: a.dataset.to, fromFinished: finished.has(a.dataset.from), toFinished: finished.has(a.dataset.to),
            laneRightOfCards: Math.round(bb.x + bb.width + gr.left) > Math.max(...nodes.map((n) => Math.round(n.r.right))),
            crossesCards: crossing};
  });
  const cardsLeft = Math.min(...nodes.map((n) => n.r.left)), cardsRight = Math.max(...nodes.map((n) => n.r.right));
  const main = document.querySelector('.main').getBoundingClientRect();
  return {bands, arrows, heads: [...g.querySelectorAll('svg.edges:not(.top) path.head')].map((h) => h.dataset.to),
          gbar: !!document.querySelector('.gbar'), lvl: !!document.querySelector('.lvl'),
          graphBox: [Math.round(gr.left), Math.round(gr.right), Math.round(gr.width)],
          cardsBox: [Math.round(cardsLeft), Math.round(cardsRight), Math.round(cardsRight - cardsLeft)],
          mainBox: [Math.round(main.left), Math.round(main.right)],
          centreOffset: Math.round(((cardsLeft + cardsRight) / 2) - ((main.left + main.right) / 2))};
}"""

LIT = """() => ({cards: [...document.querySelectorAll('.graph .node')].map((n) => n.dataset.id + ':' +
  (n.classList.contains('card-highlight') ? 'hl' : n.classList.contains('card-dim') ? 'dim' : '-')).join(' '),
  arrowsLit: [...document.querySelectorAll('.graph svg.edges.top path[data-from]')].map((a) => a.dataset.from + '>' + a.dataset.to)})"""


def pj(label, value):
    p(label, json.dumps(value, indent=None))


def run(url: str, batch_json: Path) -> None:
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        # ---------------------------------------------------------------- PHONE, fresh context, no t=
        for name, vp, phone in (("phone", PHONE, True), ("pc", PC, False)):
            p(f"== [{name}] {vp['width']}x{vp['height']} fresh context, no t= ({MODE} {SHA})")
            ctx = ctx_for(browser, vp, phone)
            page = ctx.new_page()
            open_batch(page, url)
            pj(f"[{name}] opening STATE", page.evaluate(STATE))
            lay = page.evaluate(LAYOUT)
            pj(f"[{name}] layout", lay)
            shot(page, f"{name}-open")
            if name == "phone":
                s = page.evaluate(STATE)
                if AFTER:
                    ok = s["progressHeadingTop"] >= s["headBottom"] and (s["navTop"] is None or s["progressHeadingBottom"] <= s["navTop"])
                    p(f"[phone] In progress heading fully visible below the sticky bar and above the bottom bar: {ok}")
                    p(f"[phone] selected tab {lay['tabSelected']}; four tiles in one row (same top): {len(lay['kpis'])} tiles, tops {lay['kpiTops']}")
                    p(f"[phone] tiles with sub-line visible: {[k['label'] for k in lay['kpis'] if k['subVisible']]}; with meter visible: {[k['label'] for k in lay['kpis'] if k['meterVisible']]}")
                    kb = lay["kpis"][-1]["box"][3]
                    p(f"[phone] tab bar top {lay['tabs'][1]} vs tiles bottom {kb}; PR column top {lay['prs'] and lay['prs'][1]} vs graph bottom {lay['graph'][3]} (document coordinates differ: scrolled by {s['scrollTop']})")
            has_graph = page.evaluate("!!document.querySelector('.graph')")
            if AFTER and has_graph:
                nodes = page.evaluate(NODES)
                for n in nodes:
                    pj(f"[{name}] node", n)
            if AFTER and has_graph:
                g = page.evaluate(GRAPH)
                pj(f"[{name}] bands", g["bands"])
                pj(f"[{name}] gbar/lvl present", {"gbar": g["gbar"], "lvl": g["lvl"]})
                pj(f"[{name}] arrows", g["arrows"])
                pj(f"[{name}] heads (data-to)", g["heads"])
                p(f"[{name}] graph box (left,right,width) {g['graphBox']}; cards box {g['cardsBox']}; main {g['mainBox']}; cards' centre minus main's centre {g['centreOffset']}")
                a = g["arrows"]
                p(f"[{name}] arrows leaving a finished CR: {[x for x in a if x['fromFinished']]}; arrows entering a finished CR: {[x for x in a if x['toFinished']]}")
                p(f"[{name}] arrows crossing a card: {[x for x in a if x['crossesCards']]}")
                p(f"[{name}] lane right of every card for each arrow: {[ (x['from'], x['to'], x['laneRightOfCards']) for x in a]}")
            if name == "phone":
                shot(page, "phone-full", full=True)
                # page scrolled back to the top: the Finished band and the first cards
                page.evaluate("document.querySelector('.main').scrollTop = 0")
                page.wait_for_timeout(300)
                shot(page, "phone-top")
            else:
                if AFTER:
                    shot(page, "pc-kanban-default")
                    tabsel = page.evaluate(STATE)["tab"]
                    p(f"[pc] default tab with no t= and nothing kept: {tabsel}")
                    page.click('[data-tab="graph"]')
                    page.wait_for_selector(".graph svg.edges path.head", state="attached")
                    page.wait_for_timeout(700)
                    pj("[pc] after clicking Graph: STATE", page.evaluate(STATE))
                    lay = page.evaluate(LAYOUT)
                    pj("[pc] layout on Graph", lay)
                    p(f"[pc] kpi tiles {len(lay['kpis'])}, sub-lines visible {[k['label'] for k in lay['kpis'] if k['subVisible']]}, meters visible {[k['label'] for k in lay['kpis'] if k['meterVisible']]}")
                    p(f"[pc] graph width {lay['graphWidth']}; gcol box {lay['gcol']}; PR column box {lay['prs']} (right of the graph column: {lay['prs'][0] >= lay['gcol'][2]})")
                    g = page.evaluate(GRAPH)
                    p(f"[pc] after Graph click: cards box {g['cardsBox']}, graph box {g['graphBox']}, main {g['mainBox']}, centre offset {g['centreOffset']}")
                    pj("[pc] arrows on Graph", g["arrows"])
                    p(f"[pc] arrows crossing a card: {[x for x in g['arrows'] if x['crossesCards']]}")
                    nodes = page.evaluate(NODES)
                    for n in nodes:
                        pj("[pc] node on Graph", n)
                    page.mouse.move(262, 400)
                    page.wait_for_timeout(500)
                    shot(page, "pc-graph")
                    shot(page, "pc-graph-full", full=True)
                else:
                    shot(page, "pc-kanban-default")
                    page.click('[data-tab="graph"]')
                    page.mouse.move(262, 400)
                    page.wait_for_timeout(1200)
                    shot(page, "pc-graph")
                    shot(page, "pc-graph-full", full=True)
            ctx.close()
        for width, height in ((1024, 768), (1800, 900)):
            p(f"== [{width}x{height}] layout on the Graph tab")
            ctx = ctx_for(browser, {"width": width, "height": height}, False)
            page = ctx.new_page()
            open_batch(page, url, "graph")
            page.wait_for_timeout(500)
            lay = page.evaluate(LAYOUT)
            p(f"[{width}] graph box {lay['graph']} width {lay['graphWidth']}; gcol {lay['gcol']}; PR column {lay['prs']}; tiles {len(lay['kpis'])} in tops {lay['kpiTops']}")
            if AFTER:
                g = page.evaluate(GRAPH)
                p(f"[{width}] cards box {g['cardsBox']} graph box {g['graphBox']} main {g['mainBox']} gcol-centre {(lay['gcol'][0] + lay['gcol'][2]) / 2} graph-centre {(g['graphBox'][0] + g['graphBox'][1]) / 2}")
            shot(page, f"w{width}-graph")
            ctx.close()
        if not AFTER:
            # before: the phone's graph tab (not the default there), top and full
            ctx = ctx_for(browser, PHONE, True)
            page = ctx.new_page()
            open_batch(page, url, "graph")
            page.wait_for_timeout(1000)
            shot(page, "phone-graph-tab")
            shot(page, "phone-graph-tab-full", full=True)
            ctx.close()
            browser.close()
            return

        # ------------------------------------------------------------ tap / hover lighting, both widths
        for name, vp, phone in (("phone", PHONE, True), ("pc", PC, False)):
            p(f"== [{name}] light of CR-148 (waits for CR-141, 142, 143, 145, 146)")
            ctx = ctx_for(browser, vp, phone)
            page = ctx.new_page()
            open_batch(page, url, "graph")
            target = page.locator('.graph .node[data-id="CR-148"]')
            target.scroll_into_view_if_needed()
            if phone:
                page.evaluate("""() => { window.__lit = []; const lit = %s;
                  for (const t of ['pointerdown','mouseover','click'])
                    document.addEventListener(t, () => window.__lit.push(t + ': ' + JSON.stringify(lit())), true); }""" % LIT)
                target.tap(position={"x": 10, "y": 30})
                page.wait_for_timeout(500)
                for line in page.evaluate("window.__lit"):
                    p(f"[phone] light seen at the tap's event {line}")
                shot(page, "phone-tap-panel")
                page.keyboard.press("Escape")
                page.wait_for_timeout(500)
                target.hover()
                page.wait_for_timeout(500)
                pj("[phone] lit after a hover (what a tap's mouse events do, kept for the picture)", page.evaluate(LIT))
                shot(page, "phone-lit")
            else:
                target.hover()
                page.wait_for_timeout(500)
                pj("[pc] lit", page.evaluate(LIT))
                shot(page, "pc-lit")
            ctx.close()

        for name, vp, phone in (("phone", PHONE, True), ("pc", PC, False)):
            tall = {"width": vp["width"], "height": 1500 if not phone else 1300}
            ctx = ctx_for(browser, tall, phone)
            page = ctx.new_page()
            open_batch(page, url, "graph")
            page.locator('.graph .node[data-id="CR-148"]').hover()
            page.wait_for_timeout(500)
            pj(f"[{name}] lit in a tall window {tall['width']}x{tall['height']}: CR-148 hovered", page.evaluate(LIT))
            shot(page, f"{name}-lit-tall")
            ctx.close()

        # ------------------------------------------------------------------ scroll behaviour
        for name, vp, phone, tab in (("phone", PHONE, True, None), ("pc", PC, False, "graph")):
            p(f"== [{name}] scrollTop assertions")
            ctx = ctx_for(browser, vp, phone)
            page = ctx.new_page()
            open_batch(page, url, tab)
            page.wait_for_function("() => document.querySelector('.graph svg.edges path.head')", timeout=10000)
            page.wait_for_timeout(700)
            first = page.evaluate(STATE)
            p(f"[{name}] after the first show of the Graph: scrollTop {first['scrollTop']} (nonzero: {first['scrollTop'] > 0})")
            page.evaluate("""() => { window.__siv = 0; const f = Element.prototype.scrollIntoView;
              Element.prototype.scrollIntoView = function (...a) { window.__siv += 1; return f.apply(this, a); };
              window.__scrollEvents = 0; document.querySelector('.main').addEventListener('scroll', () => window.__scrollEvents += 1);
              window.__win = 0; window.addEventListener('scroll', () => window.__win += 1); }""")
            S = first["scrollTop"]
            w, h = vp["width"], vp["height"]
            page.set_viewport_size({"width": h, "height": w})
            page.wait_for_timeout(600)
            p(f"[{name}] (b0) at the opening position {S}: rotate {w}x{h} -> {h}x{w}: scrollTop {page.evaluate(STATE)['scrollTop']}")
            page.set_viewport_size(vp)
            page.wait_for_timeout(600)
            p(f"[{name}] (b0) ... and back: scrollTop {page.evaluate(STATE)['scrollTop']} (opened at {S}); scrollIntoView calls {page.evaluate('window.__siv')}")
            page.evaluate("document.querySelector('.main').scrollTop = %d; document.querySelector('.main').style.overflowAnchor = 'none'" % S)
            page.wait_for_timeout(300)
            page.set_viewport_size({"width": h, "height": w})
            page.wait_for_timeout(600)
            p(f"[{name}] (b0) same with overflow-anchor: none, while rotated to {h}x{w}: scrollTop {page.evaluate(STATE)['scrollTop']}")
            page.set_viewport_size(vp)
            page.wait_for_timeout(600)
            p(f"[{name}] (b0) same with overflow-anchor: none: opened at {S}, after rotate and back {page.evaluate(STATE)['scrollTop']}; scrollIntoView calls {page.evaluate('window.__siv')}")
            page.evaluate("document.querySelector('.main').style.overflowAnchor = ''; document.querySelector('.main').scrollTop = 40")
            page.wait_for_timeout(300)
            base = page.evaluate(STATE)["scrollTop"]
            p(f"[{name}] user scrolls to {base}")
            # (a) refresh of data: heartbeat + spend, then a CR changing state (queued CR-147 -> working)
            def beat(d):
                d["heartbeat"] = "2026-06-18T10:29:40Z"
                d["spent_usd"] = 63.5
            edit(batch_json, beat)
            page.wait_for_function("() => document.body.textContent.includes('$63.50')", timeout=15000)
            page.wait_for_timeout(500)
            p(f"[{name}] (a1) refresh (spent $63.50 shown): scrollTop {base} -> {page.evaluate(STATE)['scrollTop']}")
            BANDS = "[...document.querySelectorAll('.graph .band')].map((b) => b.dataset.band + ':' + [...b.querySelectorAll('.node')].map((n) => n.dataset.id).join(',')).join(' | ')"
            def change(d):
                for c in d["crs"]:
                    if c["id"] == "CR-147":
                        c["status"] = "queued" if c["status"] == "working" else "working"
                        c["updated"] = "2026-06-18T10:29:50Z"
            before_bands = page.evaluate(BANDS)
            edit(batch_json, change)
            page.wait_for_function("(b) => [...document.querySelectorAll('.graph .band')].map((b) => b.dataset.band + ':' + [...b.querySelectorAll('.node')].map((n) => n.dataset.id).join(',')).join(' | ') !== b", arg=before_bands, timeout=15000)
            page.wait_for_timeout(700)
            after_bands = page.evaluate(BANDS)
            p(f"[{name}] (a2) bands before {before_bands}")
            p(f"[{name}] (a2) bands after  {after_bands}")
            p(f"[{name}] (a2) a CR changing state (CR-147 queued -> working): scrollTop {base} -> {page.evaluate(STATE)['scrollTop']}")
            # (b) resize and rotation
            w, h = vp["width"], vp["height"]
            page.set_viewport_size({"width": w, "height": h - 100})
            page.wait_for_timeout(500)
            p(f"[{name}] (b1) resize height {h} -> {h - 100}: scrollTop {base} -> {page.evaluate(STATE)['scrollTop']}")
            page.set_viewport_size({"width": h, "height": w})
            page.wait_for_timeout(600)
            p(f"[{name}] (b2) rotate {w}x{h} -> {h}x{w}: scrollTop {base} -> {page.evaluate(STATE)['scrollTop']}")
            page.set_viewport_size(vp)
            page.wait_for_timeout(600)
            back = page.evaluate(STATE)["scrollTop"]
            p(f"[{name}] (b3) rotate back to {w}x{h}: scrollTop {base} -> {back}")
            p(f"[{name}] scrollIntoView calls since the opening: {page.evaluate('window.__siv')}")
            # the same with the browser's scroll anchoring off, to tell the page's moves from Chromium's
            page.evaluate("document.querySelector('.main').style.overflowAnchor = 'none'; document.querySelector('.main').scrollTop = 40")
            page.wait_for_timeout(300)
            page.set_viewport_size({"width": h, "height": w})
            page.wait_for_timeout(600)
            page.set_viewport_size(vp)
            page.wait_for_timeout(600)
            p(f"[{name}] (b4) rotate and back with overflow-anchor: none, scrollTop 40 -> {page.evaluate(STATE)['scrollTop']}; scrollIntoView calls {page.evaluate('window.__siv')}")
            page.evaluate("document.querySelector('.main').style.overflowAnchor = ''; document.querySelector('.main').scrollTop = 40")
            page.wait_for_timeout(300)
            # (c) tab re-entry
            page.click('[data-tab="kanban"]')
            page.wait_for_timeout(600)
            p(f"[{name}] (c1) on Kanban: STATE {page.evaluate(STATE)}")
            page.evaluate("document.querySelector('.main').scrollTop = 40")
            page.wait_for_timeout(200)
            page.click('[data-tab="graph"]')
            page.wait_for_selector(".graph svg.edges path.head", state="attached")
            page.wait_for_timeout(800)
            p(f"[{name}] (c2) back on Graph (scrollTop was 40 on Kanban): STATE {page.evaluate(STATE)}; scrollIntoView calls {page.evaluate('window.__siv')}")
            ctx.close()

        # no CR in progress: the page does not scroll
        p("== [phone] no CR in progress: no scroll")
        def none_in_progress(d):
            for c in d["crs"]:
                if c["status"] in ("working", "blocked", "ready"):
                    c["status"] = "merged"
                    c["merged_at"] = "2026-06-18T09:41:00Z"
                    c["path"] = c["path"].replace("2-actives", "3-done")
        edit(batch_json, none_in_progress)
        time.sleep(1)
        ctx = ctx_for(browser, PHONE, True)
        page = ctx.new_page()
        open_batch(page, url)
        page.wait_for_timeout(800)
        pj("[phone] bands with none in progress", page.evaluate("[...document.querySelectorAll('.graph .band')].map((b) => b.dataset.band)"))
        p(f"[phone] STATE: {page.evaluate(STATE)}")
        ctx.close()
        browser.close()


def run_rest(url: str) -> None:
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        # ------------------------------------------------------------------ default-tab rule
        p("== default-tab rule")
        for name, vp, phone, storage, tab in (
            ("phone, kept tab kanban", PHONE, True, {"chantier.batchTab": "kanban"}, None),
            ("phone, kept tab gantt, address t=graph", PHONE, True, {"chantier.batchTab": "gantt"}, "graph"),
            ("phone, kept kanban, address t=gantt", PHONE, True, {"chantier.batchTab": "kanban"}, "gantt"),
            ("phone, nothing kept, address t=gantt", PHONE, True, None, "gantt"),
            ("phone, nothing kept, no t=", PHONE, True, None, None),
            ("pc, nothing kept, no t=", PC, False, None, None),
            ("pc, kept tab graph, no t=", PC, False, {"chantier.batchTab": "graph"}, None),
            ("pc, kept tab gantt, address t=cards", PC, False, {"chantier.batchTab": "gantt"}, "cards"),
        ):
            ctx = ctx_for(browser, vp, phone, storage)
            page = ctx.new_page()
            open_batch(page, url, tab)
            sel = page.evaluate("document.querySelector('[role=tab][aria-selected=true]')?.dataset.tab")
            kept = page.evaluate("localStorage.getItem('chantier.batchTab')")
            p(f"[{name}] selected tab: {sel}; localStorage chantier.batchTab afterwards: {kept}; address now: {page.evaluate('location.search')[:80]}")
            ctx.close()
        # ------------------------------------------------------------------ Gantt and a closed record
        p("== Gantt and a closed batch's record")
        for name, vp, phone in (("phone", PHONE, True), ("pc", PC, False)):
            ctx = ctx_for(browser, vp, phone)
            page = ctx.new_page()
            open_batch(page, url, "gantt")
            page.wait_for_selector(".gt-svg", state="attached", timeout=10000)
            page.wait_for_timeout(800)
            info = page.evaluate("""() => ({svgChildren: document.querySelector('.gt-svg').children.length,
              rows: document.querySelectorAll('.gt-labels > *').length, segments: document.querySelectorAll('.gt-svg rect, .gt-svg line, .gt-svg path').length,
              arrowPaths: document.querySelectorAll('.gt-svg path[data-from]').length, tab: document.querySelector('[role=tab][aria-selected=true]').dataset.tab})""")
            pj(f"[{name}] Gantt", info)
            shot(page, f"{name}-gantt")
            ctx.close()
            ctx = ctx_for(browser, vp, phone)
            page = ctx.new_page()
            base = url.split("#", 1)[0]
            sep = "&" if "?" in base else "?"
            page.goto(f"{base}{sep}p=mobile-app&v=batch&b=batch-01&t=graph&lang=en")
            page.wait_for_selector("[data-key]", state="attached")
            ds.settle(page)
            page.wait_for_timeout(800)
            rec = page.evaluate("""() => ({tab: document.querySelector('[role=tab][aria-selected=true]')?.dataset.tab,
              bands: [...document.querySelectorAll('.graph .band')].map((b) => b.dataset.band + ':' + [...b.querySelectorAll('.node')].map((n) => n.dataset.id).join(',')),
              nodes: document.querySelectorAll('.graph .node').length, arrows: document.querySelectorAll('.graph svg.edges path[data-from]').length,
              figures: document.querySelectorAll('.batch .bhead .kpi').length,
              title: document.querySelector('.main > .head')?.textContent.replace(/\\s+/g, ' ').trim().slice(0, 100)})""")
            pj(f"[{name}] closed record batch-01 (mobile-app)", rec)
            shot(page, f"{name}-record")
            ctx.close()
        browser.close()


def main() -> None:
    work = Path(tempfile.mkdtemp(prefix="cr546-verify-"))
    proc = None
    try:
        surface = ds.make_surface(work)
        bj = patch(surface)
        home = work / "home"
        home.mkdir()
        proc, url = ds.start_board(surface, home)
        run(url, bj)
        if AFTER:
            # a fresh copy of the demo for the rest: the scroll runs above changed the batch
            pass
    finally:
        if proc is not None:
            ds.stop(proc)
        time.sleep(1)
        shutil.rmtree(work, ignore_errors=True)
    if not AFTER:
        return
    work = Path(tempfile.mkdtemp(prefix="cr546-verify2-"))
    proc = None
    try:
        surface = ds.make_surface(work)
        patch(surface)
        home = work / "home"
        home.mkdir()
        proc, url = ds.start_board(surface, home)
        run_rest(url)
    finally:
        if proc is not None:
            ds.stop(proc)
        time.sleep(1)
        shutil.rmtree(work, ignore_errors=True)


if __name__ == "__main__":
    main()
