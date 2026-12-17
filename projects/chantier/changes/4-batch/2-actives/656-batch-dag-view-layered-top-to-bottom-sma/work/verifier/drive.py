# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
import json, shutil, sys, tempfile
from pathlib import Path
ROOT = Path(sys.argv[1]); DEMO = Path(sys.argv[2]); OUT = Path(sys.argv[3]); MOCK = Path(sys.argv[4])
sys.path.insert(0, str(ROOT / "scripts"))
import docs_screenshots as D
from playwright.sync_api import sync_playwright
D.Cfg.root = ROOT; D.Cfg.demo = DEMO
OUT.mkdir(parents=True, exist_ok=True)

METRICS = """() => {
  const st = document.querySelector('.dagstage, #stage');
  const z = parseFloat(getComputedStyle(st).zoom) || 1;
  const s = st.getBoundingClientRect();
  const line = document.querySelector('.dagline, .layer.free');
  const lineBottom = line ? line.getBoundingClientRect().bottom : -1;
  const cards = [...document.querySelectorAll('.dagnode[data-id], .node[data-id]')].map(n => {
    const r = n.getBoundingClientRect();
    return {id: n.dataset.id.replace('CR-',''), x: Math.round((r.left - s.left)/z), y: Math.round((r.top - s.top)/z),
            w: Math.round(r.width/z*10)/10, h: Math.round(r.height/z*10)/10, text: n.innerText.replace(/\\s+/g,' ').trim()};
  });
  return {zoom: z, cards, lineBottom: (lineBottom - s.top)/z};
}"""

def summarize(m, mockmode=False):
    cards = m["cards"]
    ys = sorted({c["y"] for c in cards})
    strip, rows = [], {}
    if mockmode:
        ys_all = sorted({c["y"] for c in cards})
    # strip: cards above the separator / the free layer
    lb = m["lineBottom"]
    for c in cards:
        (strip if c["y"] < lb else rows.setdefault(c["y"], [])).append(c)
    layers = [[c["id"] for c in sorted(v, key=lambda c: c["x"])] for _, v in sorted(rows.items())]
    return {"strip": [c["id"] for c in sorted(strip, key=lambda c: (c["y"], c["x"]))], "layers": layers,
            "sizes": sorted({f'{c["w"]}x{c["h"]}' for c in cards}), "n": len(cards)}

def dagstate(page):
    return page.evaluate("""() => {
      const q = (s) => [...document.querySelectorAll(s)];
      const base = 'svg.edges:not(.top)';
      const edges = q(base + ' path[data-from]:not(.head)').map(e => ({e: e.dataset.from+'>'+e.dataset.to, met: e.classList.contains('met'), hl: e.classList.contains('hl'), dim: e.classList.contains('dim')}));
      return {
        edges, rings: q(base + ' circle').length, heads: q(base + ' path.head').length,
        topEdges: q('svg.edges.top > *').map(e => e.dataset.from + '>' + e.dataset.to + (e.classList.contains('head') ? ' head' : '')),
        highlight: q('.dagnode.card-highlight').map(n => n.dataset.id), dim: q('.dagnode.card-dim').length,
        lit: q('.dagnode[data-id]').filter(n => !n.classList.contains('card-dim')).map(n => n.dataset.id),
        z: getComputedStyle(document.querySelector('.dagstage')).zoom,
        search: location.search, hist: history.length,
        tabs: q('[role=tab]').map(t => t.dataset.tab),
        prcol: !!document.querySelector('.prs, [data-key="prs"], .batch aside'),
        openable: q('.dagnode[data-open]').length, links: q('.dagview a[href]').length,
        cardsN: q('.dagnode').length, legend: (document.querySelector('.dagview .legend, .dagview [class*=legend]')||{}).innerText,
      };}""")

out = {}
work = Path(tempfile.mkdtemp(prefix="chantier-dagv-"))
proc = None
try:
    D.set_scrub(work)
    surface = D.make_surface(work)
    home = work / "home"; home.mkdir()
    proc, url = D.start_board(surface, home)
    base = url.split("#", 1)[0]
    def go(page, q):
        page.goto(f"{base}{'&' if '?' in base else '?'}{q}&lang=en")
        page.wait_for_selector("[data-key]", state="attached"); D.settle(page)
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        def ctx(size, **kw):
            c = br.new_context(viewport=D.SIZES[size], locale="en-US", timezone_id="UTC", color_scheme="light",
                               reduced_motion="reduce", device_scale_factor=1, is_mobile=size == "phone", has_touch=size == "phone", **kw)
            c.clock.set_fixed_time("2026-06-18T10:30:00Z")
            c.route_web_socket("**/api/v1/ws", D.fix_board_socket)
            c.route("**/api/v1/call/board.get", D.fix_board_call)
            return c
        c = ctx("pc"); page = c.new_page()
        errs = []; page.on("pageerror", lambda e: errs.append(str(e))); page.on("console", lambda m: m.type == "error" and errs.append(m.text))
        # mock
        mp = c.new_page(); mp.goto(MOCK.as_uri()); mp.wait_for_selector(".node")
        mm = mp.evaluate(METRICS); out["mock"] = summarize(mm, True)
        mp.set_viewport_size({"width": 1400, "height": 860}); mp.screenshot(path=str(OUT / "mock-pc.png")); mp.close()
        # live dag
        go(page, "p=shop-api&v=batch&t=dag")
        page.wait_for_selector(".dagnode")
        m = page.evaluate(METRICS); out["dag"] = summarize(m)
        out["same_layers"] = out["dag"]["layers"] == out["mock"]["layers"] or [sorted(l) for l in out["dag"]["layers"]] == [sorted(l) for l in out["mock"]["layers"]]
        out["same_strip"] = out["dag"]["strip"] == out["mock"]["strip"]
        out["card_sample_dag"] = [c for c in m["cards"] if c["id"] in ("638", "634")]
        out["card_sample_mock"] = [c for c in mm["cards"] if c["id"] in ("638", "634")]
        st = dagstate(page); out["state0"] = {k: st[k] for k in ("rings", "heads", "tabs", "prcol", "openable", "cardsN", "z", "search", "legend")}
        out["edges"] = {e["e"]: e["met"] for e in st["edges"]}
        out["fills_window"] = page.evaluate("() => { const b = document.querySelector('.dagbox').getBoundingClientRect(); return [Math.round(b.top), Math.round(b.bottom), innerHeight]; }")
        page.screenshot(path=str(OUT / "after-batch-dag-pc.png"), animations="disabled", caret="hide")
        # hover 638
        page.hover('.dagnode[data-id="CR-638"]'); page.wait_for_timeout(300)
        h = dagstate(page)
        out["hover638"] = {"lit": sorted(h["lit"]), "highlight": h["highlight"], "hl_edges": sorted(e["e"] for e in h["edges"] if e["hl"]), "top": sorted(h["topEdges"]), "dim_cards": h["dim"], "dim_edges": sum(e["dim"] for e in h["edges"])}
        page.screenshot(path=str(OUT / "after-batch-dag-hover-pc.png"), animations="disabled", caret="hide")
        page.mouse.move(5, 5); page.wait_for_timeout(300)
        h = dagstate(page); out["hover_cleared"] = {"dim": h["dim"], "top": h["topEdges"]}
        # focus
        page.focus('.dagnode[data-id="CR-649"]'); page.wait_for_timeout(200)
        h = dagstate(page); out["focus649"] = sorted(h["lit"])
        page.evaluate("document.activeElement.blur()"); page.wait_for_timeout(200)
        h = dagstate(page); out["blur_cleared"] = h["dim"]
        # zoom
        n0 = dagstate(page)["hist"]
        page.click('[data-zoom="in"]'); page.wait_for_timeout(300)
        s = dagstate(page); out["zoomin"] = {"search": s["search"], "z": s["z"], "hist_delta": s["hist"] - n0}
        zurl = base + ("&" if "?" in base else "?") + page.evaluate("location.search").lstrip("?") + "&lang=en"
        page.reload(); page.wait_for_selector(".dagnode"); D.settle(page)
        s = dagstate(page); out["reload"] = {"search": s["search"], "z": s["z"]}
        page.screenshot(path=str(OUT / "after-batch-dag-zoom-pc.png"), animations="disabled", caret="hide")
        # fresh context at the address: preference is empty, address wins
        c2 = ctx("pc"); p2 = c2.new_page(); p2.goto(zurl); p2.wait_for_selector(".dagnode"); D.settle(p2)
        s = dagstate(p2); out["fresh_address"] = {"search": s["search"], "z": s["z"]}; c2.close()
        # bad zoom value
        c3 = ctx("pc"); p3 = c3.new_page(); p3.goto(base + ("&" if "?" in base else "?") + "p=shop-api&v=batch&t=dag&z=900&lang=en"); p3.wait_for_selector(".dagnode"); D.settle(p3)
        s = dagstate(p3); out["z900"] = {"search": s["search"], "z": s["z"]}; c3.close()
        # change of tab
        page.click('[data-tab="graph"]'); page.wait_for_timeout(500)
        out["tab_graph"] = page.evaluate("location.search")
        page.click('[data-tab="dag"]'); page.wait_for_selector(".dagnode"); page.wait_for_timeout(300)
        out["tab_back_dag"] = page.evaluate("location.search")

        out["dag_after_tab_back"] = page.evaluate("() => getComputedStyle(document.querySelector('.dagstage')).zoom")
        go(page, "p=shop-api&v=batch&t=kanban"); page.wait_for_selector(".bkanban .board")
        page.click('[data-zoom="out"]'); page.wait_for_timeout(300)
        k1 = page.evaluate("location.search")
        page.click('[data-tab="graph"]'); page.wait_for_timeout(500); page.click('[data-tab="kanban"]'); page.wait_for_timeout(600)
        out["kanban_zoom_back"] = [k1, page.evaluate("location.search")]
        go(page, "p=shop-api&v=batch&t=dag"); page.wait_for_selector(".dagnode")
        out["dag_fresh_load_pref"] = [page.evaluate("location.search"), page.evaluate("() => getComputedStyle(document.querySelector('.dagstage')).zoom")]
        page.click('[data-zoom="out"]'); page.wait_for_timeout(200); page.click('[data-zoom="out"]'); page.wait_for_timeout(200)
        out["zoomout2"] = [page.evaluate("location.search"), page.evaluate("() => getComputedStyle(document.querySelector('.dagstage')).zoom")]
        go(page, "p=shop-api&v=batch&t=dag"); page.wait_for_selector(".dagnode")
        out["styles"] = page.evaluate("""() => { const n = document.querySelector('.dagnode[data-id=\"CR-638\"]'); const cs = getComputedStyle(n);
          const met = document.querySelector('svg.edges:not(.top) path[data-to=\"CR-638\"]:not(.head)'); const open = document.querySelector('svg.edges:not(.top) path[data-from=\"CR-638\"]:not(.head)');
          return {w: cs.width, h: cs.height, border: cs.borderTopColor, met: [getComputedStyle(met).strokeDasharray, getComputedStyle(met).opacity], open: [getComputedStyle(open).strokeDasharray, getComputedStyle(open).opacity], cur: cs.cursor}; }""")
        page.hover('.dagnode[data-id="CR-638"]'); page.wait_for_timeout(300)
        out["styles_hover"] = page.evaluate("""() => { const g = (s) => getComputedStyle(document.querySelector(s));
          return {border: g('.dagnode[data-id=\"CR-638\"]').borderTopColor, dimOpacity: g('.dagnode[data-id=\"CR-634\"]').opacity, hlCard: g('.dagnode[data-id=\"CR-642\"]').borderTopColor,
          hlPath: g('svg.edges.top path:not(.head)').stroke, dimPath: g('svg.edges:not(.top) path.dim').opacity}; }""")
        page.mouse.move(5, 5)
        # full page
        page.click('[data-fullpage]'); page.wait_for_timeout(400)
        out["fullpage"] = page.evaluate("() => [document.querySelector('.app').hasAttribute('data-fullpage'), location.search, !!document.querySelector('[data-browserfs]')]")
        page.screenshot(path=str(OUT / "after-batch-dag-fullpage-pc.png"), animations="disabled", caret="hide")
        page.click('.dagnode[data-id="CR-640"]'); page.wait_for_timeout(600)
        out["fullpage_card_panel"] = page.evaluate("() => [!!document.querySelector('[data-key^=\"file-\"]'), !!document.querySelector('.app').hasAttribute('data-fullpage')]")
        page.screenshot(path=str(OUT / "after-batch-dag-fullpage-panel-pc.png"), animations="disabled", caret="hide")
        page.keyboard.press("Escape"); page.wait_for_timeout(300)
        out["esc1"] = page.evaluate("() => [document.querySelector('.app').hasAttribute('data-fullpage'), !!document.querySelector('[data-key^=\"file-\"]')]")
        page.keyboard.press("Escape"); page.wait_for_timeout(300)
        out["esc2"] = page.evaluate("() => [document.querySelector('.app').hasAttribute('data-fullpage'), !!document.querySelector('[data-key^=\"file-\"]')]")
        # normal-mode click opens folder
        go(page, "p=shop-api&v=batch&t=dag"); page.wait_for_selector(".dagnode")
        page.click('.dagnode[data-id="CR-638"]'); page.wait_for_timeout(600)
        out["click638"] = page.evaluate("() => [!!document.querySelector('[data-key^=\"file-\"]'), document.querySelector('[data-key^=\"file-\"]')?.innerText?.slice(0,60)]")
        page.screenshot(path=str(OUT / "after-batch-dag-panel-pc.png"), animations="disabled", caret="hide")
        # keyboard Enter
        go(page, "p=shop-api&v=batch&t=dag"); page.wait_for_selector(".dagnode")
        page.focus('.dagnode[data-id="CR-645"]'); page.keyboard.press("Enter"); page.wait_for_timeout(600)
        out["enter645"] = page.evaluate("() => !!document.querySelector('[data-key^=\"file-\"]')")
        # closed batch
        go(page, "p=mobile-app&v=batch&b=batch-01&t=dag"); page.wait_for_selector(".dagnode")
        s = dagstate(page)
        out["closed"] = {k: s[k] for k in ("cardsN", "openable", "links", "prcol", "rings", "heads")}
        out["closed"]["edges"] = {e["e"]: e["met"] for e in s["edges"]}
        out["closed"]["layout"] = summarize(page.evaluate(METRICS))
        page.screenshot(path=str(OUT / "after-batch-dag-closed-pc.png"), animations="disabled", caret="hide")
        go(page, "p=mobile-app&v=batch&b=batch-02&t=dag"); page.wait_for_selector(".dagnode")
        s2 = dagstate(page); out["closed2"] = {k: s2[k] for k in ("cardsN", "openable", "links", "prcol", "rings", "heads")}
        page.screenshot(path=str(OUT / "after-batch-dag-closed2-pc.png"), animations="disabled", caret="hide")
        # Batches page: no dag
        go(page, "p=*&v=batches"); page.wait_for_selector(".batches")
        out["batches_dag"] = page.evaluate("() => [document.querySelectorAll('.dagnode,.dagview').length, [...document.querySelectorAll('.batches [role=tab]')].length]")
        out["errors"] = errs
        c.close()
        # phone
        c = ctx("phone"); pp = c.new_page()
        pp.goto(f"{base}{'&' if '?' in base else '?'}p=shop-api&v=batch&t=dag&lang=en"); pp.wait_for_selector(".dagnode"); D.settle(pp)
        pp.screenshot(path=str(OUT / "after-batch-dag-phone-top.png"), animations="disabled", caret="hide")
        pp.locator(".vframe, .dagview").first.evaluate("el => el.scrollIntoView({block: 'start'})"); pp.wait_for_timeout(300)
        pp.screenshot(path=str(OUT / "after-batch-dag-phone.png"), animations="disabled", caret="hide")
        out["phone"] = pp.evaluate("() => { const b = document.querySelector('.dagbox'); return [b.scrollWidth, b.clientWidth, document.documentElement.scrollWidth, innerWidth]; }")
        out["phone_cards"] = pp.locator(".dagnode").count()
        c.close(); br.close()
finally:
    if proc is not None: D.stop(proc)
    shutil.rmtree(work, ignore_errors=True)
print(json.dumps(out, indent=1))
