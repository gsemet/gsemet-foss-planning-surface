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


out={}
work = Path(tempfile.mkdtemp(prefix="chantier-dagm-")); proc=None
try:
    D.set_scrub(work); surface = D.make_surface(work); home = work/"home"; home.mkdir()
    proc, url = D.start_board(surface, home); base = url.split("#",1)[0]
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        c = br.new_context(viewport=D.SIZES["pc"], locale="en-US", timezone_id="UTC", color_scheme="light", reduced_motion="reduce", device_scale_factor=1)
        c.route_web_socket("**/api/v1/ws", D.fix_board_socket); c.route("**/api/v1/call/board.get", D.fix_board_call)
        page=c.new_page(); page.goto(f"{base}{'&' if '?' in base else '?'}p=shop-api&v=batch&t=dag&lang=en"); page.wait_for_selector(".dagnode"); D.settle(page)
        out["cards"]=page.evaluate("""() => [...document.querySelectorAll('.dagnode')].map(n => {
          const r=n.getBoundingClientRect(); const no=n.querySelector('.dagno').getBoundingClientRect(); const bd=n.querySelector('.dagrow').children[1];
          const b=bd?bd.getBoundingClientRect():null; const sl=n.querySelector('.dagslug').getBoundingClientRect(); const t=n.querySelector('.card-title'); const tr=t.getBoundingClientRect();
          const lh=parseFloat(getComputedStyle(t).lineHeight); 
          return {id:n.dataset.id, w:r.width, h:r.height, sameRow: b? Math.abs((no.top+no.height/2)-(b.top+b.height/2))<3 : null, badge: bd?bd.innerText.trim():null,
                  badgeInside: b? (b.right<=r.right && b.left>=r.left):null, slugTop: sl.top-r.top, titleTop: tr.top-r.top, titleH: tr.height, titleBottom: tr.bottom-r.top, lh, lines: Math.round(t.scrollHeight/lh), clipped: t.scrollHeight>t.clientHeight+1, titleInside: tr.bottom<=r.bottom}; })""")
        c.close(); br.close()
finally:
    if proc is not None: D.stop(proc)
    shutil.rmtree(work, ignore_errors=True)
print(json.dumps(out))
