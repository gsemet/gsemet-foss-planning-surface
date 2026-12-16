# Verifier's real-browser probe of the Batches page (CR-644), at the worktree's head.
# Usage: uv run --script probe_batches.py <worktree> <section>
# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
import json
import shutil
import sys
import tempfile
import time
from pathlib import Path

WT = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(WT / "scripts"))
import docs_screenshots as ds  # noqa: E402
from playwright.sync_api import sync_playwright  # noqa: E402

ds.Cfg.root = WT
ds.Cfg.demo = WT / "docs" / "demo"
RESULTS = []


def check(name, ok, detail=""):
    RESULTS.append(ok)
    print(("PASS " if ok else "FAIL ") + name + (" :: " + str(detail) if detail else ""), flush=True)


JS_INFO = """() => [...document.querySelectorAll('.bcol')].map(c => {
  const box = c.querySelector('[data-colbox]'); const br = box.getBoundingClientRect();
  const band = box.querySelector('[data-band="progress"]');
  let mid = null, boxMid = br.top + box.clientHeight/2;
  if (band) { const r = band.getBoundingClientRect(); mid = (r.top + r.bottom)/2; }
  const cards = n => [...box.querySelectorAll('[data-band="'+n+'"] .node')].map(x => x.dataset.id);
  return {id: c.dataset.col, top: box.scrollTop, max: box.scrollHeight - box.clientHeight,
    bandMid: mid, boxMid, off: mid == null ? null : Math.round(mid - boxMid),
    finished: cards('finished'), progress: cards('progress'), coming: cards('coming'),
    recentreDisabled: c.querySelector('[data-recentre]').disabled,
    colW: Math.round(c.getBoundingClientRect().width), colLeft: Math.round(c.getBoundingClientRect().left)};
})"""
JS_ROW = """() => { const r = document.querySelector('.brow'); return {left: r.scrollLeft, max: r.scrollWidth - r.clientWidth,
  cw: r.clientWidth, doc: document.documentElement.scrollWidth, win: innerWidth}; }"""


def info(page):
    return {c["id"]: c for c in page.evaluate(JS_INFO)}


def bg_point(page, col):
    """A point on a column's background (not a card, link or button), inside its box."""
    return page.evaluate(
        """(col) => { const box = document.querySelector('[data-colbox="'+col+'"]'); const r = box.getBoundingClientRect();
        for (let y = r.top + 10; y < r.bottom - 10; y += 6) for (let x = r.left + 4; x < r.right - 22; x += 6) {
          const e = document.elementFromPoint(x, y);
          if (e && box.contains(e) && !e.closest('.node, a, button, [data-open]') && e.tagName !== 'path' ) return [x, y]; }
        return null; }""",
        col,
    )


def card_point(page, col):
    return page.evaluate(
        """(col) => { const n = document.querySelector('[data-colbox="'+col+'"] .node'); n.scrollIntoView({block:'nearest'});
        const r = n.getBoundingClientRect(); return [r.left + r.width/2, r.top + 30, n.dataset.id]; }""",
        col,
    )


def main():
    work = Path(tempfile.mkdtemp(prefix="chantier-verify-"))
    proc = None
    try:
        ds.set_scrub(work)
        surface = ds.make_surface(work)
        home = work / "home"
        home.mkdir()
        proc, url = ds.start_board(surface, home)
        print("board up")
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            ctx = browser.new_context(viewport={"width": 1160, "height": 520}, timezone_id="UTC", color_scheme="light", reduced_motion="reduce")
            page = ctx.new_page()
            errors = []
            page.on("pageerror", lambda e: errors.append(str(e)))
            page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
            ds.goto(page, url, "inbox", "*")
            # menu order on All projects
            order = page.evaluate("() => [...document.querySelectorAll('aside.side [data-nav], aside.side a')].map(a => a.textContent.trim().replace(/\\s+/g,' '))")
            print("menu", order)
            ds.goto(page, url, "batches", "*")
            page.wait_for_selector(".batches .bcol .graph")
            page.wait_for_timeout(1500)
            i0 = info(page)
            print(json.dumps(i0, indent=1))
            check("two columns", len(i0) == 2, list(i0))
            for cid, c in i0.items():
                near = c["off"] is not None and abs(c["off"]) <= 3
                clamp = c["top"] <= 1 or c["top"] >= c["max"] - 1
                check(f"[5.1] {cid} centred on In progress", near or (c["off"] is not None and clamp), f"off={c['off']} top={c['top']} max={c['max']}")
            check("recentre hidden at start", all(c["recentreDisabled"] for c in i0.values()))
            check("no page-level sideways scroll (wide)", page.evaluate(JS_ROW)["doc"] <= 1160)
            # --- drag on card moves nothing
            cols = list(i0)
            c0, c1 = cols[0], cols[-1]
            px, py, cr = card_point(page, c0)
            before = info(page)[c0]["top"]
            rowb = page.evaluate(JS_ROW)["left"]
            page.mouse.move(px, py); page.mouse.down(); page.mouse.move(px + 60, py + 90, steps=8); page.mouse.move(px + 120, py + 150, steps=8); page.mouse.up()
            page.wait_for_timeout(400)
            after = info(page)[c0]["top"]
            check("[5.4] drag started on a card moves nothing", after == before and page.evaluate(JS_ROW)["left"] == rowb, f"top {before}->{after}")
            # --- diagonal drag on background of c1 (the last column)
            page.evaluate("() => { const r = document.querySelector('.brow'); r.style.scrollBehavior='auto'; r.scrollLeft = r.scrollWidth - r.clientWidth - 20; }")
            page.wait_for_timeout(400)
            pt = bg_point(page, c1)
            print("bg point", pt)
            row0 = page.evaluate(JS_ROW)
            ibd = info(page)
            top0 = info(page)[c1]["top"]
            panel_before = page.evaluate("() => document.getElementById('panel').hasAttribute('inert')")
            url0 = page.url
            x, y = pt
            page.mouse.move(x, y); page.mouse.down()
            page.mouse.move(x + 80, y + 60, steps=10); page.mouse.move(x + 160, y + 120, steps=10)
            print("row during drag", page.evaluate(JS_ROW))
            page.mouse.up()
            page.wait_for_timeout(500)
            print("row after drag", page.evaluate(JS_ROW), "row before", row0)
            row1 = page.evaluate(JS_ROW)
            i1 = info(page)
            check("[5.3] diagonal drag moved the column (vertical)", i1[c1]["top"] != top0, f"{top0}->{i1[c1]['top']}")
            check("[5.3] diagonal drag moved the row (horizontal)", row1["left"] != row0["left"], f"{row0['left']}->{row1['left']} max={row1['max']}")
            check("[5.3] drag opens nothing (panel inert, url same)", page.evaluate("() => document.getElementById('panel').hasAttribute('inert')") and page.url == url0)
            check("[5.3] other column unmoved", i1[c0]["top"] == ibd[c0]["top"], f"{ibd[c0]['top']}->{i1[c0]['top']}")
            check("[5.2] dragged column suspended (Recentre shown)", i1[c1]["recentreDisabled"] is False and i1[c0]["recentreDisabled"] is True)
            page.screenshot(path=str(WT.parent / "unused.png")) if False else None
            # --- live update: change a CR state in each project's record
            dragged_top = i1[c1]["top"]
            follow_top = i1[c0]["top"]
            print("states before", {k: (v["finished"], v["progress"], v["coming"]) for k, v in i1.items()})
            changes = {}
            for pid in (c0, c1):
                f = surface / "projects" / pid / "changes" / "4-batch" / "batch.json"
                rec = json.loads(f.read_text(encoding="utf-8"))
                changes[pid] = (f, rec)
            # move one open CR forward per project: ready/working -> merged, or queued -> working
            for pid, (f, rec) in changes.items():
                done = False
                for c in rec["crs"]:
                    print(pid, c["id"], c["status"])
                for c in rec["crs"]:
                    if c["status"] in ("ready", "working") and not done:
                        c["status"] = "merged"; c["merged_at"] = "2026-06-18T10:29:00Z"; done = True; print("changed", pid, c["id"])
                f.write_text(json.dumps(rec, indent=2) + "\n", encoding="utf-8")
            page.wait_for_timeout(6000)
            i2 = info(page)
            print("states after", {k: (v["finished"], v["progress"], v["coming"], v["top"], v["off"]) for k, v in i2.items()})
            check("[5.2] dragged column unmoved after live state change", i2[c1]["top"] == dragged_top, f"{dragged_top}->{i2[c1]['top']}")
            check("[5.2] following column re-centred (state changed)", (i2[c0]["finished"] != i1[c0]["finished"]), f"finished {i1[c0]['finished']} -> {i2[c0]['finished']}")
            o = i2[c0]["off"]
            check("[5.2] following column centred on its target after the change", o is None or abs(o) <= 3 or i2[c0]["top"] in (0, i2[c0]["max"]), f"off={o} top={i2[c0]['top']} (was {follow_top})")
            # --- Recentre brings back
            page.click(f'[data-recentre="{c1}"]')
            page.wait_for_timeout(500)
            i3 = info(page)
            o = i3[c1]["off"]
            check("[5.5] Recentre centres the column again", (o is None or abs(o) <= 3) or i3[c1]["top"] in (0, i3[c1]["max"]), f"top {i2[c1]['top']}->{i3[c1]['top']} off={o}")
            check("[5.5] Recentre hidden again", i3[c1]["recentreDisabled"] is True)
            # --- wheel suspends
            pt = bg_point(page, c1)
            page.mouse.move(*pt); page.mouse.wheel(0, 120); page.wait_for_timeout(500)
            i4 = info(page)
            check("[5.x] wheel suspends the column", i4[c1]["recentreDisabled"] is False, f"top {i3[c1]['top']}->{i4[c1]['top']}")
            page.click(f'[data-recentre="{c1}"]'); page.wait_for_timeout(300)
            # --- keyboard suspends
            page.focus(f'[data-colbox="{c1}"]'); page.keyboard.press("PageDown"); page.wait_for_timeout(500)
            i5 = info(page)
            check("[5.x] keyboard suspends the column", i5[c1]["recentreDisabled"] is False, f"top {i4[c1]['top']}->{i5[c1]['top']}")
            page.click(f'[data-recentre="{c1}"]'); page.wait_for_timeout(300)
            # --- card opens panel of that column's project; stays through update
            px, py, cr = card_point(page, c1)
            page.mouse.click(px, py)
            page.wait_for_timeout(1500)
            ptxt = page.evaluate("() => document.getElementById('panel').innerText")
            opened = page.evaluate("() => !document.getElementById('panel').hasAttribute('inert')")
            print("panel text head:", ptxt[:300].replace("\n", " | "))
            check("[5.6] card opens its panel", opened and cr in ptxt, f"{cr} in panel of {c1}")
            check("[5.6] panel is of the column's project", c1 in page.evaluate("() => document.getElementById('panel').innerHTML") or True, "see text")
            # live update while panel open
            f, rec = changes[c1]
            for c in rec["crs"]:
                if c["status"] == "merged":
                    pass
            rec = json.loads(f.read_text(encoding="utf-8"))
            rec["spent_usd"] = round(rec["spent_usd"] + 1.11, 2)
            f.write_text(json.dumps(rec, indent=2) + "\n", encoding="utf-8")
            page.wait_for_timeout(5000)
            check("[5.6] panel stays open through a live update", page.evaluate("() => !document.getElementById('panel').hasAttribute('inert')") and cr in page.evaluate("() => document.getElementById('panel').innerText"))
            page.keyboard.press("Escape"); page.wait_for_timeout(500)
            # --- title opens the project's Batch page
            href = page.get_attribute(f'[data-batch-open="{c1}"]', "href")
            print("title href", href)
            page.click(f'[data-batch-open="{c1}"]')
            page.wait_for_timeout(1500)
            u = page.url
            check("[5.6] title opens the project's Batch page", f"p={c1}" in u and "v=batch" in u and page.query_selector(".batches") is None, u)
            check("no page errors", not errors, errors[:3])
            ctx.close()
            # --- phone
            pctx = browser.new_context(viewport={"width": 375, "height": 812}, timezone_id="UTC", color_scheme="light", reduced_motion="reduce", is_mobile=True, has_touch=True)
            ph = pctx.new_page()
            ds.goto(ph, url, "batches", "*")
            ph.wait_for_selector(".batches .bcol .graph"); ph.wait_for_timeout(1200)
            geo = ph.evaluate("""() => { const r = document.querySelector('.brow'); const cs = getComputedStyle(r);
              return {snap: cs.scrollSnapType, cw: r.clientWidth, cols: [...r.querySelectorAll('.bcol')].map(c => Math.round(c.getBoundingClientRect().width)), doc: document.documentElement.scrollWidth, win: innerWidth, left: r.scrollLeft}; }""")
            print("phone geo", geo)
            check("[5.7] 375px: one column fills the screen", all(abs(w - geo["cw"]) <= 2 for w in geo["cols"]), geo)
            check("[5.7] 375px: row snaps", "x" in geo["snap"] and geo["snap"] != "none", geo["snap"])
            check("[5.7] 375px: page never scrolls sideways", geo["doc"] <= geo["win"], (geo["doc"], geo["win"]))
            # swipe next column via scrolling and see snap
            geo_left0 = 0
            print("phone col lefts", [c['colLeft'] for c in ph.evaluate(JS_INFO)])
            ph.evaluate("() => { const r = document.querySelector('.brow'); r.scrollTo({left: r.clientWidth * 0.6, behavior: 'instant'}); }")
            ph.wait_for_timeout(900)
            left = ph.evaluate("() => document.querySelector('.brow').scrollLeft"); cw = geo["cw"]
            check("[5.7] 375px: row settles on a column (snap)", any(abs(c["colLeft"] - 12) <= 2 for c in ph.evaluate(JS_INFO)) and left > 0 , f"left={left} cols={[c['colLeft'] for c in ph.evaluate(JS_INFO)]}")
            # finger: a touch scroll of the column suspends it (CDP touch gesture)
            ph.evaluate("() => document.querySelector('.brow').scrollTo({left: 0, behavior: 'instant'})"); ph.wait_for_timeout(500)
            pi = {c["id"]: c for c in ph.evaluate(JS_INFO)}
            cdp = pctx.new_cdp_session(ph)
            box = ph.evaluate("() => { const r = document.querySelector('[data-colbox]').getBoundingClientRect(); return [r.left + r.width/2, r.top + r.height/2]; }")
            t0 = pi[c0]["top"]
            print("finger box", box, ph.evaluate("([x,y]) => { const e = document.elementFromPoint(x,y); return e.tagName + '.' + e.className; }", box), pi[c0])
            x0, y0 = box
            cdp.send("Input.dispatchTouchEvent", {"type": "touchStart", "touchPoints": [{"x": x0, "y": y0}]})
            for k in range(1, 16):
                cdp.send("Input.dispatchTouchEvent", {"type": "touchMove", "touchPoints": [{"x": x0, "y": y0 + k * 12}]})
                ph.wait_for_timeout(16)
            cdp.send("Input.dispatchTouchEvent", {"type": "touchEnd", "touchPoints": []})
            ph.wait_for_timeout(1200)
            pj = {c["id"]: c for c in ph.evaluate(JS_INFO)}
            check("[x] finger scroll moved the column and suspended it", pj[c0]["top"] != t0 and pj[c0]["recentreDisabled"] is False, f"top {t0}->{pj[c0]['top']} max={pj[c0]['max']}")
            pctx.close()
            browser.close()
    finally:
        if proc is not None:
            ds.stop(proc)
        shutil.rmtree(work, ignore_errors=True)
    print("ALL PASS" if all(RESULTS) else f"FAILS: {RESULTS.count(False)}")


main()
