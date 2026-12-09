# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""Verifier probe for CR-593: the Timeline tab in a real Chromium, on a scratch copy of the demo.

Run with `uv run --script probe.py <worktree> <work folder>`. Reuses the worktree's
scripts/docs_screenshots.py helpers (server start/stop, the fixed board path). The demo copy gets a
pause over 30 minutes, a pause of 20 minutes, very short steps, a QA run; the clock is 12:30Z.
"""

from __future__ import annotations

import json
import os
import re
import shutil
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

WORKTREE = Path(sys.argv[1])
WORK = Path(sys.argv[2])
sys.path.insert(0, str(WORKTREE / "scripts"))
import docs_screenshots as ds  # noqa: E402
from playwright.sync_api import sync_playwright  # noqa: E402

EVID = WORK / "verifier" / "evidence"
EVID.mkdir(parents=True, exist_ok=True)
SCR = WORK / "scratch" / "probe"
CLOCK = "2026-06-18T12:30:00Z"
RESULTS: list[str] = []


def say(ok: bool | None, text: str) -> None:
    tag = "INFO" if ok is None else ("PASS" if ok else "FAIL")
    line = f"{tag}: {text}"
    RESULTS.append(line)
    print(line, flush=True)


def parse(t: str) -> datetime:
    return datetime.fromisoformat(t.replace("Z", "+00:00"))


def fmt(d: datetime) -> str:
    return d.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def prepare() -> Path:
    """The demo copy: events shifted by two hours after 09:12:40, a pause and short steps added."""
    if SCR.exists():
        shutil.rmtree(SCR, onexc=lambda f, p, e: (os.chmod(p, 0o700), f(p)))
    SCR.mkdir(parents=True)
    demo = SCR / "demo"
    shutil.copytree(ds.DEMO, demo)
    path = demo / "projects" / "shop-api" / "changes" / "4-batch" / "events.jsonl"
    cut = parse("2026-06-18T09:12:40Z")
    events = []
    for line in path.read_text(encoding="utf-8").splitlines():
        e = json.loads(line)
        if parse(e["t"]) >= cut:
            e["t"] = fmt(parse(e["t"]) + timedelta(hours=2))
        events.append(e)

    def add(t: str, kind: str, cr: str | None = None, **more) -> None:
        events.append({"t": t, "actor": "foreman", "kind": kind, "cr": cr, **more})

    add("2026-06-18T09:15:00Z", "pause")
    add("2026-06-18T11:15:00Z", "reopen")
    add("2026-06-18T11:50:00Z", "pause")
    add("2026-06-18T12:10:00Z", "reopen")
    add("2026-06-18T12:00:00Z", "agent", "O-1", agent="q1")
    add("2026-06-18T12:07:00Z", "agent", "O-1", agent=None)
    add("2026-06-18T12:20:00Z", "take", "CR-147")
    for t, p in [("12:20:08", "inspector"), ("12:20:12", "debugger"), ("12:20:16", "inspector")]:
        add(f"2026-06-18T{t}Z", "phase", "CR-147", phase=p)
    add("2026-06-18T12:20:04Z", "round", "CR-147", round=1, note="r1")
    add("2026-06-18T12:22:00Z", "phase", "CR-147", phase="coder")
    add("2026-06-18T12:25:00Z", "phase", "CR-147", phase="rebase")
    add("2026-06-18T12:25:30Z", "phase", "CR-147", phase="ci")
    events.sort(key=lambda e: e["t"])
    path.write_text("\n".join(json.dumps(e) for e in events) + "\n", encoding="utf-8")
    return demo


def open_tab(page, url: str, tab: str | None, project="shop-api", extra="") -> None:
    base = url.split("#", 1)[0]
    sep = "&" if "?" in base else "?"
    t = f"&t={tab}" if tab else ""
    page.goto(f"{base}{sep}p={project}&v=batch{t}{extra}&lang=en")
    page.wait_for_selector('[role="tab"]', state="attached")
    page.wait_for_load_state("networkidle")
    page.wait_for_timeout(900)


NAMES = re.compile(
    r"^(Driver|Drv|Investigator|Inv|Coder r\d+|r\d+|Coder|Cdr|Inspector|Insp|Review|Rev|Debugger|Dbg|"
    r"Conflict resolver|Confl|Rebase|Reb|Gate|PR|CI|Verifier|Verif|Release|Rel|\d+|"
    r"\d+ min|under 1 min|\d+ h \d+)( · \d+ min| · under 1 min| · \d+ h \d+)?$"
)


def block_checks(page, label: str) -> None:
    info = page.evaluate(
        """() => [...document.querySelectorAll('.tl .blk')].map(b => {
            const s = b.querySelector('span'); const r = b.getBoundingClientRect();
            return {text: s.textContent, w: r.width, over: s.scrollWidth > b.clientWidth + 0.5,
                    cls: b.className, title: b.getAttribute('title')};})"""
    )
    bad = [b for b in info if b["text"] and (b["over"] or not NAMES.match(b["text"]))]
    texts = sorted({b["text"] for b in info if b["text"]})
    say(not bad, f"{label}: {len(info)} blocks; every shown text is a whole form that fits (bad: {bad[:3]}); forms seen: {texts}")
    pips = [b for b in info if not b["text"]]
    say(None, f"{label}: {len(pips)} blocks show no text, widths {sorted(round(b['w']) for b in pips)}")
    say(all(b["title"] for b in info), f"{label}: every block has a title (read-out text); sample: {info[0]['title']}")


def probe(page, url: str, size: str) -> None:
    lbl = f"[{size}]"
    open_tab(page, url, "timeline")
    page.screenshot(path=str(EVID / f"timeline-{size}.png"))
    # the tab list
    tabs = page.locator('[role="tab"]').all_inner_texts()
    say(None, f"{lbl} tabs: {tabs}")
    say(tabs.index("Timeline") == tabs.index("Graph") + 1 and len(tabs) == 5, f"{lbl} five tabs, Timeline right after Graph")
    sw = page.evaluate("() => [document.documentElement.scrollWidth, window.innerWidth, document.body.scrollWidth]")
    say(sw[0] <= sw[1] and sw[2] <= sw[1], f"{lbl} page does not scroll sideways (scrollWidth, innerWidth, body): {sw}")
    # opens on now
    box = page.evaluate("() => { const b=document.querySelector('[data-scroll=timeline]'); return [b.scrollLeft, b.clientWidth, b.scrollWidth]; }")
    say(box[0] + box[1] >= box[2] - 2, f"{lbl} opens on the right end (scrollLeft, clientWidth, scrollWidth): {box}")
    say(page.locator(".tl-jump").is_hidden(), f"{lbl} now -> chip hidden at now")
    block_checks(page, lbl)
    # pause fold
    fold = page.evaluate("() => [...document.querySelectorAll('.tl .pause')].map(p => ({fold: p.classList.contains('fold'), w: Math.round(p.getBoundingClientRect().width), text: p.textContent, title: p.title}))")
    say(None, f"{lbl} pauses: {fold}")
    folded = [p for p in fold if p["fold"]]
    say(len(folded) == 1 and folded[0]["w"] == 150, f"{lbl} the 2 h pause is folded to a 150 px band; the 20 min one keeps its real width ({[p['w'] for p in fold if not p['fold']]} px, 20 min x 12 = 240)")
    # hatched
    bg = page.evaluate("() => getComputedStyle(document.querySelector('.tl .pause')).backgroundImage")
    say('gradient' in bg or 'url' in bg, f"{lbl} pause band is hatched: {bg[:80]}")
    # sticky heads: scroll to left of the box then step to the middle
    heads = page.evaluate(
        """() => { const b=document.querySelector('[data-scroll=timeline]'); const out=[];
          b.scrollLeft = 0; const r0 = b.getBoundingClientRect().left;
          const mid = Math.max(b.scrollWidth*0.55 - b.clientWidth/2, 0);
          b.scrollLeft = mid;
          for (const h of document.querySelectorAll('.tl .lhead')) {
            const hr = h.getBoundingClientRect(); const lane = h.closest('.lane');
            out.push({name: h.textContent.trim().slice(0,30), left: Math.round(hr.left - r0), inView: hr.right > r0});
          } return {mid, out}; }"""
    )
    say(None, f"{lbl} head offsets from the box's left edge at scrollLeft={round(heads['mid'])}: {heads['out']}")
    held = [h for h in heads["out"] if 0 <= h["left"] <= 12]
    say(len(held) >= 3, f"{lbl} lane heads hold at the left edge when scrolled ({len(held)} of {len(heads['out'])} within 12 px of the edge)")
    page.wait_for_timeout(200)
    page.screenshot(path=str(EVID / f"timeline-{size}-scrolled-mid.png"))
    # now -> chip
    page.evaluate("() => { document.querySelector('[data-scroll=timeline]').scrollLeft = 0; }")
    page.wait_for_timeout(300)
    say(page.locator(".tl-jump").is_visible(), f"{lbl} now -> chip appears once scrolled back")
    page.screenshot(path=str(EVID / f"timeline-{size}-scrolled-start.png"))
    page.locator(".tl-jump").click()
    page.wait_for_timeout(300)
    box = page.evaluate("() => { const b=document.querySelector('[data-scroll=timeline]'); return [b.scrollLeft, b.clientWidth, b.scrollWidth]; }")
    say(box[0] + box[1] >= box[2] - 2 and page.locator(".tl-jump").is_hidden(), f"{lbl} the chip returns to now and hides: {box}")
    # read-out by click
    blk = page.locator(".tl .blk").first
    blk.scroll_into_view_if_needed()
    page.locator(".tl .blk.run").first.click()
    ro = page.locator(".readout").inner_text()
    say(bool(ro.strip()), f"{lbl} click on the running block fills the read-out: {ro!r}")
    say(page.locator(".readout").get_attribute("aria-live") == "polite", f"{lbl} read-out is aria-live polite")
    multi = page.locator('.tl .blk[aria-label*=","]').first
    if multi.count():
        multi.scroll_into_view_if_needed()
        multi.click()
        say(True, f"{lbl} multi-step block read-out: {page.locator('.readout').inner_text()!r}")
    # keyboard
    stops = page.evaluate("() => [...document.querySelectorAll('.tl [data-nav]')].filter(e => e.tabIndex === 0).length")
    say(stops == 1, f"{lbl} one tab stop among {page.locator('.tl [data-nav]').count()} blocks and heads: {stops}")
    page.evaluate("() => document.activeElement && document.activeElement.blur()")
    # focus start: click on empty body then Tab until inside the view
    page.locator(".tabs [role=tab][aria-selected=true]").focus()
    seen = []
    for _ in range(4):
        page.keyboard.press("Tab")
        el = page.evaluate("() => { const a=document.activeElement; return [a.className, a.closest('.tl')?1:0, a.dataset.key||'']; }")
        seen.append(el)
        if el[1]:
            break
    say(seen[-1][1] == 1, f"{lbl} Tab from the tab bar reaches the view (focus trail: {seen})")
    page.keyboard.press("ArrowRight")
    k1 = page.evaluate("() => document.activeElement.dataset.key")
    page.keyboard.press("ArrowDown")
    k2 = page.evaluate("() => document.activeElement.dataset.key")
    page.keyboard.press("ArrowLeft")
    k3 = page.evaluate("() => document.activeElement.dataset.key")
    say(len({seen[-1][2], k1, k2}) >= 2, f"{lbl} arrow keys move between blocks and heads: {seen[-1][2]} -> {k1} -> {k2} -> {k3}")
    ro = page.locator(".readout").inner_text()
    say(None, f"{lbl} read-out after focus moves: {ro!r}")
    ring = page.evaluate("() => { const a=document.activeElement; const s=getComputedStyle(a); return [s.outlineStyle, s.outlineWidth, s.outlineColor, s.boxShadow]; }")
    say(None, f"{lbl} focus ring style of the focused item ({page.evaluate('() => document.activeElement.className')}): {ring}")
    # Tab out: next Tab leaves the view
    page.keyboard.press("Tab")
    inside = page.evaluate("() => document.activeElement.closest('.tl') ? 1 : 0")
    say(None, f"{lbl} after one more Tab, focus is on: " + page.evaluate("() => document.activeElement.outerHTML.slice(0, 220)"))
    say(inside == 0, f"{lbl} one more Tab leaves the view (one tab stop)")
    # head open
    head = page.locator(".tl .lhead[data-open]").first
    say(head.count() > 0 and head.get_attribute("role") == "link", f"{lbl} CR heads are links (data-open={head.get_attribute('data-open')})")
    # pulsing point
    anim = page.evaluate("() => { const d=document.querySelector('.tl .nowdot'); const s=getComputedStyle(d); return [s.animationName, s.animationDuration]; }")
    say(anim[0] != "none", f"{lbl} the running block's point pulses (motion allowed): {anim}")
    run_corner = page.evaluate("() => { const s=getComputedStyle(document.querySelector('.tl .blk.run')); return [s.borderTopRightRadius, s.borderBottomRightRadius]; }")
    left_corner = page.evaluate("() => { const s=getComputedStyle(document.querySelector('.tl .blk.run')); return [s.borderTopLeftRadius, s.borderBottomLeftRadius]; }")
    say(left_corner[0] not in ("0px","0%") and left_corner[1] not in ("0px","0%"), f"{lbl} running block keeps left radius: {left_corner}")
    say(run_corner[0] in ("0px", "0%"), f"{lbl} running block has square right corners: {run_corner}")
    # curves + count chips
    say(None, f"{lbl} count chips: {page.locator('.tl .tlc').all_inner_texts()}; tooltips {[e.get_attribute('title') for e in page.locator('.tl .tlc').all()][:2]}")
    say(None, f"{lbl} wait words: {page.locator('.tl .wlabel').all_inner_texts()}; badges {page.locator('.tl .tlm').all_inner_texts()}")
    say(None, f"{lbl} curves: {page.locator('.tl .curve').count()}, return points {page.locator('.tl .join').count()}")
    # lane colours: never a state class
    cls = page.evaluate("() => [...document.querySelectorAll('.tl .lane')].map(l => l.className)")
    say(None, f"{lbl} lane classes: {cls}")
    # style attribute in the view
    styled = page.evaluate("() => document.querySelectorAll('.tl [style], .tl-canvas[style]').length")
    say(None, f"{lbl} rendered DOM carries {styled} style attributes (data-vars are set through the CSSOM, which reflects there); the source check is in verify.md")
    # hover a lane lights curves
    page.locator(".tl .lane.l1 .blk").first.hover()
    lit = page.evaluate("() => [document.querySelectorAll('.curve.lit').length, document.querySelector('.tl-svg').classList.contains('lighting')]")
    say(lit[0] > 0 and lit[1], f"{lbl} hover on a lane lights its curves, others dimmed: {lit}")
    page.screenshot(path=str(EVID / f"timeline-{size}-final.png"))


def main() -> None:
    demo = prepare()
    ds.DEMO = demo
    ds.CLOCK = CLOCK
    work = SCR / "run"
    work.mkdir()
    proc, url = ds.start_board(ds.make_surface(work), (work / "home"))
    say(None, f"board started on {url.split('?')[0].rsplit(':', 1)[0]}:<port>, clock {CLOCK}")
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            for size, vp, mobile in (("desktop", {"width": 1400, "height": 860}, False), ("phone", {"width": 390, "height": 844}, True)):
                ctx = browser.new_context(viewport=vp, locale="en-US", timezone_id="UTC", color_scheme="light", device_scale_factor=1, is_mobile=mobile, has_touch=mobile)
                ctx.clock.set_fixed_time(CLOCK)
                ctx.route_web_socket("**/api/v1/ws", ds.fix_board_socket)
                ctx.route("**/api/v1/call/board.get", ds.fix_board_call)
                page = ctx.new_page()
                errors: list[str] = []
                page.on("pageerror", lambda e: errors.append(str(e)))
                page.on("console", lambda m: m.type == "error" and errors.append(m.text))
                probe(page, url, size)
                # graph still there, default tab
                open_tab(page, url, None)
                sel = page.locator('[role="tab"][aria-selected="true"]').inner_text()
                say(None, f"[{size}] default tab with no t= (fresh context storage as it is): {sel}")
                open_tab(page, url, "graph")
                say(page.locator(".graph svg.edges, .graph").count() > 0, f"[{size}] Graph tab still renders")
                page.screenshot(path=str(EVID / f"graph-{size}.png"))
                say(not errors, f"[{size}] no page or console errors: {errors[:3]}")
                # reduced motion
                rctx = browser.new_context(viewport=vp, locale="en-US", timezone_id="UTC", reduced_motion="reduce", is_mobile=mobile, has_touch=mobile)
                rctx.clock.set_fixed_time(CLOCK)
                rctx.route_web_socket("**/api/v1/ws", ds.fix_board_socket)
                rp = rctx.new_page()
                open_tab(rp, url, "timeline")
                anim = rp.evaluate("() => { const s=getComputedStyle(document.querySelector('.tl .nowdot')); return [s.animationName, s.animationDuration]; }")
                say(anim[0] == "none" or anim[1] in ("0s",), f"[{size}] prefers-reduced-motion: no pulse: {anim}")
                rctx.close()
                # fresh context: phone default
                fctx = browser.new_context(viewport=vp, locale="en-US", timezone_id="UTC", is_mobile=mobile, has_touch=mobile)
                fctx.route_web_socket("**/api/v1/ws", ds.fix_board_socket)
                fp = fctx.new_page()
                open_tab(fp, url, None)
                say(None, f"[{size}] fresh device, no t=: open tab is {fp.locator('[role=tab][aria-selected=true]').inner_text()!r}")
                if mobile:
                    bar = fp.evaluate("() => { const b=document.querySelector('.batch .tabs'); return [b.scrollWidth, b.clientWidth, getComputedStyle(b).overflowX, document.documentElement.scrollWidth, innerWidth]; }")
                    say(bar[2] == 'auto' and bar[3] <= bar[4], f"[phone 390px] tab bar overflow-x auto, five tabs fit, page does not scroll (scrollW, clientW, overflow-x, docW, innerW): {bar}")
                    fp.set_viewport_size({"width": 320, "height": 640})
                    fp.wait_for_timeout(500)
                    bar = fp.evaluate("() => { const b=document.querySelector('.batch .tabs'); return [b.scrollWidth, b.clientWidth, document.documentElement.scrollWidth, innerWidth]; }")
                    say(bar[0] > bar[1] and bar[2] <= bar[3], f"[phone 320px] tab bar scrolls sideways, page does not (scrollW, clientW, docW, innerW): {bar}")
                    open_tab(fp, url, "timeline")
                    vis = fp.evaluate("() => { const t=document.querySelector('[role=tab][aria-selected=true]').getBoundingClientRect(); const b=document.querySelector('.batch .tabs').getBoundingClientRect(); return [t.left>=b.left-1, t.right<=b.right+1]; }")
                    say(all(vis), f"[phone] the open Timeline tab is brought into view in the bar: {vis}")
                fctx.close()
                # closed batch
                open_tab(page, url, "timeline", project="mobile-app", extra="&b=batch-02")
                note = page.locator(".batch").inner_text()
                has = page.locator(".tl").count()
                say(has == 0, f"[{size}] closed batch (mobile-app batch-02): no timeline drawn, .tl count {has}")
                say(None, f"[{size}] closed batch text around the tab: {re.sub(chr(10)+'+', ' | ', note)[-300:]!r}")
                ctx.close()
            browser.close()
    finally:
        ds.stop(proc)
    (WORK / "verifier" / "probe-output.txt").write_text("\n".join(RESULTS) + "\n", encoding="utf-8")
    print("DONE")


if __name__ == "__main__":
    main()
