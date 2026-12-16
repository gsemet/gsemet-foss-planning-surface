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


def ctx(browser, w=1400, h=860, touch=False, scale=1):
    c = browser.new_context(
        viewport={"width": w, "height": h}, locale="en-US", timezone_id="UTC",
        color_scheme="light", reduced_motion="reduce", device_scale_factor=scale,
        is_mobile=touch, has_touch=touch,
    )
    c.clock.set_fixed_time("2026-06-18T10:30:00Z")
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
  const sc = paged ? document.scrollingElement : box;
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
