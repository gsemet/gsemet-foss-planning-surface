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
        go(page, "p=shop-api&v=batch&t=dag")
        page.wait_for_selector(".dagnode")
        res = page.evaluate("""() => [...document.querySelectorAll('.dagnode[data-id]')].map(n => { const g = s => n.querySelector(s); const r = e => { const b = e.getBoundingClientRect(); return [Math.round(b.top - n.getBoundingClientRect().top), Math.round(b.bottom - n.getBoundingClientRect().top), Math.round(b.left-n.getBoundingClientRect().left), Math.round(b.right-n.getBoundingClientRect().left)]; };
          const t = g('.card-title'); return {id: n.dataset.id, h: n.getBoundingClientRect().height, tag: r(g('.dagno')), sb: r(g('.sb')), slug: r(g('.dagslug')), title: r(t), tscroll: t.scrollHeight, tclient: t.clientHeight, sbw: g('.sbw').scrollWidth + '/' + g('.sbw').clientWidth}; })""")
        for r in res: print(r)
        page.locator('.dagnode[data-id="CR-634"]').screenshot(path=str(OUT / "c634.png"))
        page.screenshot(path=str(OUT / "dag.png"))
        br.close()
finally:
    if proc: proc.terminate()
