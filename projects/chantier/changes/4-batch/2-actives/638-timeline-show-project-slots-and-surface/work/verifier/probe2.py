# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""Probe 2: geometry at zooms/scroll over a folded pause, `x/?`, `order slots` 0, empty and closed. Args: <checkout> <out> <limit>"""
import json, shutil, subprocess, sys, tempfile
from pathlib import Path

checkout = Path(sys.argv[1]).resolve()
out = Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
limit = sys.argv[3]
sys.path.insert(0, str(checkout / "scripts"))
import docs_screenshots as d
from playwright.sync_api import sync_playwright

d.Cfg.root = checkout
d.Cfg.demo = checkout / "docs" / "demo"
subprocess.run([sys.executable, "-m", "playwright", "install", "chromium"], check=True)
work = Path(tempfile.mkdtemp(prefix="chantier-vp-"))
d.set_scrub(work)
proc = None

def mutate(surface):
    f = surface / "projects" / "shop-api" / "changes" / "4-batch" / "events.jsonl"
    ev = [json.loads(l) for l in f.read_text(encoding="utf-8").splitlines()]
    ev += [
        {"t": "2026-06-18T08:55:00Z", "actor": "chief-of-staff", "kind": "pause", "cr": None},
        {"t": "2026-06-18T09:50:00Z", "actor": "chief-of-staff", "kind": "reopen", "cr": None},
        {"t": "2026-06-18T09:20:00Z", "actor": "chief-of-staff", "kind": "order", "cr": None, "order": "O-8", "order_kind": "slots", "note": "2"},
        {"t": "2026-06-18T10:10:00Z", "actor": "chief-of-staff", "kind": "order", "cr": None, "order": "O-9", "order_kind": "slots", "note": "0"},
        {"t": "2026-06-18T10:20:00Z", "actor": "chief-of-staff", "kind": "order", "cr": None, "order": "O-10", "order_kind": "slots", "note": "4"},
    ]
    ev.sort(key=lambda e: e["t"])
    f.write_text("\n".join(json.dumps(e) for e in ev) + "\n", encoding="utf-8")
    # empty: docs-portal keeps only its open and add events
    g = surface / "projects" / "docs-portal" / "changes" / "4-batch" / "events.jsonl"
    keep = [l for l in g.read_text(encoding="utf-8").splitlines() if json.loads(l)["kind"] in ("open", "add")]
    g.write_text("\n".join(keep) + "\n", encoding="utf-8")

JS = """() => {
 const R = e => { const b = e.getBoundingClientRect(); return {l: b.left, t: b.top, r: b.right, b: b.bottom, w: b.width, h: b.height}; };
 const cv = document.querySelector('.tl-canvas'); const c = R(cv);
 const lines = [...document.querySelectorAll('.slotline')];
 const lead = document.querySelector('.lane.lead'); const axis = document.querySelector('.tl-canvas > .axis, .tl-canvas .axis');
 const res = {problems: [], boxes: 0, texts: []};
 let prevBottom = axis ? R(axis).b : 0;
 for (const l of lines) {
   const lr = R(l);
   if (lr.t < prevBottom - 0.5) res.problems.push('line '+l.dataset.slots+' overlaps above ('+lr.t+' < '+prevBottom+')');
   prevBottom = lr.b;
   const bs = [...l.querySelectorAll('.slot')].map(s => [s, R(s)]).sort((a,b)=>a[1].l-b[1].l);
   let prev = null;
   for (const [s, r] of bs) { res.boxes++;
     if (r.l < c.l - 0.5 || r.r > c.r + 0.5) res.problems.push('box outside canvas '+s.title);
     if (prev && r.l < prev.r - 0.01) res.problems.push('boxes overlap in '+l.dataset.slots+': '+prev.r+' > '+r.l);
     const sp = s.querySelector('span'); if (sp.textContent) { if (sp.scrollWidth > s.clientWidth + 0.5) res.problems.push('text clipped '+sp.textContent+' in '+s.title); res.texts.push(sp.textContent); }
     if (s.hasAttribute('data-nav') || s.hasAttribute('tabindex')) res.problems.push('box in navigation');
     prev = r; }
   const lab = R(l.querySelector('.slabel')); if (lab.b > lr.t + 17) res.problems.push('label taller than its row');
 }
 if (lead && lines.length && R(lead).t < prevBottom - 0.5) res.problems.push('lead overlaps the slot lines ('+R(lead).t+' < '+prevBottom+')');
 // lead line and fork points meet
 const rails = [...document.querySelectorAll('svg .rail')].map(p => p.getBBox().y);
 const forks = [...document.querySelectorAll('svg circle.fork, svg circle.join')].map(p => +p.getAttribute('cy'));
 const leadMid = lead ? (R(lead).t - c.t + R(lead).h/2) : null;
 res.rail = [...new Set(rails)]; res.forkCy = [...new Set(forks)]; res.leadTop = lead ? R(lead).t - c.t : null; res.leadH = lead ? R(lead).h : null;
 if (rails.length && (new Set(rails).size > 1)) res.problems.push('rail y differs');
 if (forks.length && rails.length && forks.some(y => Math.abs(y - rails[0]) > 0.6)) res.problems.push('fork/join points off the lead line');
 if (rails.length && lead) { const y = rails[0]; if (y < R(lead).t - c.t || y > R(lead).b - c.t) res.problems.push('lead line outside lead lane: y='+y+' lane '+(R(lead).t-c.t)+'..'+(R(lead).b-c.t)); }
 // curves end at their lane: the first path's end y within the lane block
 const svg = document.querySelector('.tl-canvas svg'); res.svgH = svg ? svg.getBoundingClientRect().height : null; res.canvasH = c.h;
 // the lanes below: each lane's top >= lead bottom
 const lanes = [...document.querySelectorAll('.tl-canvas .lane:not(.lead)')];
 if (lanes.length && lead && R(lanes[0]).t < R(lead).b - 0.5) res.problems.push('first lane overlaps lead');
 res.bands = [...document.querySelectorAll('.tl-canvas .band')].map(b => [R(b).t - c.t, R(b).h]);
 res.scroll = document.querySelector('.tl-scroll').scrollLeft;
 return res; }"""

def run(page, name, vp):
    page.wait_for_selector(".tl .blk", state="attached"); d.settle(page)
    steps = [("open", None)]
    for _ in range(12):
        if page.locator('[data-zoom="out"]').is_disabled(): break
        page.click('[data-zoom="out"]')
    steps.append(("zoom-min", None))
    r = page.evaluate(JS); steps[-1] = ("zoom-min", r)
    print(name, "zoom-min", r["boxes"], r["problems"], r["bands"], flush=True)
    page.locator(".vframe.tl").screenshot(path=str(out / f"{name}-zoommin.png"), animations="disabled")
    for _ in range(12):
        if page.locator('[data-zoom="in"]').is_disabled(): break
        page.click('[data-zoom="in"]')
    for pos in (0, 0.33, 0.66, 1.0):
        page.evaluate("p => { const b = document.querySelector('.tl-scroll'); b.scrollLeft = (b.scrollWidth - b.clientWidth) * p; }", pos)
        page.wait_for_timeout(150)
        r = page.evaluate(JS)
        print(name, "zoom-max scroll", pos, r["boxes"], r["problems"], r["texts"][:6], flush=True)
        if pos in (0.33,): page.locator(".vframe.tl").screenshot(path=str(out / f"{name}-zoommax.png"), animations="disabled")
    # sticky text of a box wider than the window: the text span stays inside the view
    wide = page.evaluate("""() => { const b = document.querySelector('.tl-scroll').getBoundingClientRect(); return [...document.querySelectorAll('.slot')].filter(s => { const r = s.getBoundingClientRect(); return r.width > b.width * 0.8; }).map(s => { const r = s.querySelector('span').getBoundingClientRect(); return [s.title, r.width > 0 && r.left >= b.left - 1 && r.right <= b.right + 1]; }); }""")
    print(name, "wide boxes text in view:", wide, flush=True)

try:
    surface = d.make_surface(work)
    mutate(surface)
    if limit != "none":
        (surface / "chantier.yaml").write_text(f"surface:\n  slots: {limit}\n", encoding="utf-8")
    home = work / "home"; home.mkdir()
    proc, url = d.start_board(surface, home)
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        for size, vp in (("pc", {"width": 1400, "height": 860}), ("narrow", {"width": 375, "height": 812})):
            ctx = br.new_context(viewport=vp, locale="en-US", timezone_id="UTC", reduced_motion="reduce", has_touch=size == "narrow", is_mobile=size == "narrow")
            ctx.clock.set_fixed_time("2026-06-18T10:30:00Z")
            ctx.route_web_socket("**/api/v1/ws", d.fix_board_socket)
            ctx.route("**/api/v1/call/board.get", d.fix_board_call)
            page = ctx.new_page()
            d.goto(page, url, "batch&t=timeline", "shop-api")
            run(page, f"mut-{size}", vp)
            page.evaluate("document.querySelector('.tl-scroll').scrollLeft = 0")
            # the slots' boxes and tooltips (first read at the pc size only)
            info = page.evaluate("() => [...document.querySelectorAll('.slot')].map(s => [s.className.split(' ').slice(1).join(' '), s.textContent, s.title])")
            (out / f"mut-{size}-boxes.json").write_text(json.dumps(info, indent=1), encoding="utf-8")
            # hover read-out, arrow navigation
            if size == "pc":
                s = page.locator('.slot').nth(1); s.scroll_into_view_if_needed(); s.hover()
                print("readout on hover:", page.inner_text('[data-key="tl-readout"]'), flush=True)
                page.locator('[data-nav]').first.focus()
                seen = set()
                for _ in range(40):
                    page.keyboard.press("ArrowRight"); seen.add(page.evaluate("document.activeElement.className.split(' ')[0] + '|' + (document.activeElement.dataset.nav ?? '')"))
                for _ in range(40):
                    page.keyboard.press("ArrowDown"); seen.add(page.evaluate("document.activeElement.className.split(' ')[0] + '|' + (document.activeElement.dataset.nav ?? '')"))
                print("arrow navigation visited classes:", sorted(seen), flush=True)
            # empty: docs-portal; closed: mobile-app batch-01
            d.goto(page, url, "batch&t=timeline", "docs-portal"); d.settle(page)
            page.wait_for_timeout(500)
            print(size, "empty batch timeline:", page.evaluate("() => ({slotlines: document.querySelectorAll('.slotline').length, legend: document.querySelectorAll('.tl-legend').length, note: document.querySelector('.tl .note, .vframe.tl p.note')?.textContent ?? null, tl: !!document.querySelector('.tl')})"), flush=True)
            d.goto(page, url, "batch&b=batch-01&t=timeline", "mobile-app"); d.settle(page); page.wait_for_timeout(500)
            print(size, "closed batch:", page.evaluate("() => ({slotlines: document.querySelectorAll('.slotline').length, text: document.querySelector('.main')?.innerText.slice(0,0), note: [...document.querySelectorAll('.note')].map(n=>n.textContent)})"), flush=True)
            ctx.close()
        br.close()
finally:
    if proc is not None:
        d.stop(proc)
    shutil.rmtree(work, ignore_errors=True)
