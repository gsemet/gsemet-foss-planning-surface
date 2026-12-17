# Verifier's helpers: a Chromium context on the demo board, as scripts/docs_screenshots.py makes it.
import json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
state = json.loads((HERE / (sys.argv[1] if len(sys.argv) > 1 and sys.argv[1].endswith(".json") else "state-after.json")).read_text(encoding="utf-8"))
URL, SURFACE = state["url"], Path(state["surface"])
CO = Path("C:/Users/gaeta/Projets/chantier.worktrees/batch-36-CR-648")
sys.path.insert(0, str(CO / "scripts"))
import docs_screenshots as ds
from playwright.sync_api import sync_playwright

ds.Cfg.root = CO


def ctx(browser, w=1400, h=860, touch=False, scale=1, clock=False):
    c = browser.new_context(
        viewport={"width": w, "height": h}, locale="en-US", timezone_id="UTC",
        color_scheme="light", reduced_motion="reduce", device_scale_factor=scale,
        is_mobile=touch, has_touch=touch,
    )
    if clock: c.clock.set_fixed_time("2026-06-18T10:30:00Z")
    c.route_web_socket("**/api/v1/ws", ds.fix_board_socket)
    c.route("**/api/v1/call/board.get", ds.fix_board_call)
    return c


def goto(page, view, project, extra=""):
    base = URL.split("#", 1)[0]
    sep = "&" if "?" in base else "?"
    page.goto(f"{base}{sep}p={project}&v={view}&lang=en{extra}")
    page.wait_for_selector("[data-key]", state="attached")
    page.wait_for_load_state("networkidle")
    page.evaluate("document.fonts.ready")
    page.wait_for_timeout(600)

MEASURE = """
() => {
  const box = document.querySelector('.gbox'); if (!box) return {nobox:true};
  const br = box.getBoundingClientRect();
  const head = box.querySelector('.bhd');
  const hh = head ? head.offsetHeight : 0;
  const view = document.querySelector('.gview');
  const paged = view.classList.contains('paged');
  const bands = {};
  for (const col of box.querySelectorAll('.bcol')) {
    for (const b of col.querySelectorAll('.band')) {
      const r = b.getBoundingClientRect();
      (bands[b.dataset.band] ||= []).push([Math.round((r.top)*10)/10, Math.round(r.height*10)/10]);
    }
  }
  const prog = box.querySelector('.band[data-band=progress]').getBoundingClientRect();
  let region;
  if (paged) { const h=document.querySelector('.main > .head'); const bar=document.querySelector('.bnav'); const bb=bar&&bar.getBoundingClientRect();
     region=[h?Math.max(0,h.getBoundingClientRect().bottom):0, bb&&bb.height?Math.min(innerHeight,bb.top):innerHeight]; }
  else region=[br.top+box.clientTop+hh, br.top+box.clientTop+box.clientHeight];
  const mid = prog.top+prog.height/2;
  let sc = box; if (paged) { sc = document.scrollingElement; for (let e = box.parentElement; e; e = e.parentElement) { const y = getComputedStyle(e).overflowY; if ((y==='auto'||y==='scroll') && e.scrollHeight > e.clientHeight) { sc = e; break; } } }
  return {paged, bands, region, mid, regionMid:(region[0]+region[1])/2, delta: mid-(region[0]+region[1])/2,
    scrollTop: sc.scrollTop, max: sc.scrollHeight-sc.clientHeight, boxScrollLeft: box.scrollLeft, boxMaxLeft: box.scrollWidth-box.clientWidth,
    shade: document.querySelector('.gframe')?.dataset.shade, following: document.querySelector('[data-recentre]')?.dataset.on,
    recentreVisible: (()=>{const e=document.querySelector('[data-recentre]'); if(!e) return null; const cs=getComputedStyle(e); return {vis:cs.visibility,op:cs.opacity,disp:cs.display}})(),
    cols:[...box.querySelectorAll('.bcol')].map(c=>Math.round(c.getBoundingClientRect().width)),
    docScrollX: document.documentElement.scrollWidth - document.documentElement.clientWidth};
}
"""
def m(p): return p.evaluate(MEASURE)
def tops(me):
    out = {}
    for k, v_ in me["bands"].items():
        ts = [t for t, h in v_]; hs = [h for t, h in v_]
        out[k] = (max(ts) - min(ts), max(hs) - min(hs), len(v_))
    return out

def mutate(project, cr, **fields):
    f = SURFACE / "projects" / project / "changes" / "4-batch" / "batch.json"
    r = json.loads(f.read_text(encoding="utf-8"))
    for c in r["crs"]:
        if c["id"] == cr:
            c.update(fields)
    f.write_text(json.dumps(r, indent=2) + "\n", encoding="utf-8")


def states(p):
    return p.evaluate("[...document.querySelectorAll('.bcol')].map(c=>c.dataset.col+': '+[...c.querySelectorAll('.band')].map(b=>b.dataset.band+'='+b.querySelectorAll('.node').length).join(' '))")

BG = """
() => { const r=document.querySelector('.gbox').getBoundingClientRect(); const hh=(document.querySelector('.bhd')||{offsetHeight:0}).offsetHeight; const out=[];
 for (let y=r.top+hh+20; y<r.bottom-20; y+=8) for (let x=r.left+10; x<r.right-30; x+=8) { const e=document.elementFromPoint(x,y); if(!e) continue;
   if (e.closest('.node,a,button,.bhd,.gshade')) continue; out.push([x,y,e.tagName+'.'+e.className]); }
 return out; }
"""
def bgpoints(p): return p.evaluate(BG)
def cardpoint(p): return p.evaluate("(()=>{const e=[...document.querySelectorAll('.gbox .node')].find(n=>{const r=n.getBoundingClientRect();const b=document.querySelector('.gbox').getBoundingClientRect();return r.top>b.top+150&&r.bottom<b.bottom-40});const r=e.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2,e.dataset.id]})()")

GEOM = """
() => {
  const out = {cols: [], cut: [], arrowsOff: 0, arrows: 0, lanesOut: 0};
  const box = document.querySelector('.gbox');
  for (const col of box.querySelectorAll('.bcol')) {
    const cr = col.getBoundingClientRect(); const g = col.querySelector('.graph'); const gr = g.getBoundingClientRect();
    out.cols.push(Math.round(cr.width));
    for (const n of col.querySelectorAll('.node')) {
      const r = n.getBoundingClientRect();
      if (r.right > gr.right + 0.5 || r.left < gr.left - 0.5 || n.scrollWidth > n.clientWidth + 1) out.cut.push([n.dataset.id, Math.round(r.right - gr.right), n.scrollWidth - n.clientWidth]);
      // text cut: title element overflowing its card vertically? check the node's content clipped
      for (const el of n.querySelectorAll('*')) { const er = el.getBoundingClientRect(); if (er.width && er.right > r.right + 1) { out.cut.push([n.dataset.id, el.className, Math.round(er.right - r.right)]); break; } }
    }
    const svg = col.querySelector('svg.edges:not(.top)'); const sr = svg.getBoundingClientRect();
    for (const path of svg.querySelectorAll('path[data-from]')) {
      out.arrows++;
      const d = path.getAttribute('d'); const mm = d.match(/^M([\d.-]+),([\d.-]+)/); const end = d.match(/H([\d.-]+)$/); const ys = [...d.matchAll(/ ?V?[\d.-]+,([\d.-]+)/g)];
      const from = col.querySelector(`.node[data-id="${path.dataset.from}"]`).getBoundingClientRect();
      const to = col.querySelector(`.node[data-id="${path.dataset.to}"]`).getBoundingClientRect();
      const x1 = +mm[1] + sr.left, y1 = +mm[2] + sr.top;
      const x2 = +end[1] + sr.left;
      const ym = d.match(/Q[\d.-]+,[\d.-]+ [\d.-]+,[\d.-]+ V[\d.-]+ Q[\d.-]+,[\d.-]+ [\d.-]+,([\d.-]+) H/);
      const y2 = ym ? +ym[1] + sr.top : null;
      const ok = Math.abs(x1 - from.right) <= 1 && y1 >= from.top - 1 && y1 <= from.bottom + 1 && Math.abs(x2 - to.right) <= 1 && (y2 === null || (y2 >= to.top - 1 && y2 <= to.bottom + 1));
      if (!ok) out.arrowsOff++;
      if (+d.match(/V|Q([\d.-]+),/)[0] && false) {}
      const lane = Math.max(...[...d.matchAll(/[HQ ]([\d.-]+)[, ]/g)].map(a => +a[1]));
      if (lane + sr.left > cr.right + 1) out.lanesOut++;
    }
  }
  return out;
}
"""
def geom(p): return p.evaluate(GEOM)
