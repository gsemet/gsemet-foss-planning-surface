"""CR-704: rest point (C8), kept widths and z= (C2), swipes and arrows (C4), legend (C9), live update and Recentre (C8)."""

import json

STATE = r"""() => {
  const box = document.querySelector('.batches .gbox');
  const R = (e) => e.getBoundingClientRect();
  const b = R(box), left = b.left + box.clientLeft, right = left + box.clientWidth;
  const cols = [...box.querySelectorAll('.bcol')];
  const inView = cols.filter((c) => R(c).right > left + 1 && R(c).left < right - 1);
  const head = box.querySelector('.bhd').offsetHeight;
  const top = b.top + box.clientTop + head, bottom = b.top + box.clientTop + box.clientHeight;
  const p = R(box.querySelector('.band[data-band="progress"]'));
  const l = document.querySelector('.glegend'), btn = document.querySelector('[data-legend]'), more = document.querySelector('.gmore');
  const q = (s) => document.querySelector(s);
  return {
    w: Math.round(R(cols[0]).width * 10) / 10, inView: inView.length, first: inView[0]?.dataset.col.slice(0, 9),
    cut: inView.filter((c) => R(c).left < left - 1 || R(c).right > right + 1).map((c) => c.dataset.col),
    left: Math.round(box.scrollLeft), top: Math.round(box.scrollTop),
    off: Math.round((p.top + p.bottom) / 2 - (top + bottom) / 2),
    under: [...box.querySelectorAll('.node')].filter((x) => R(x).top < top - 0.5 && R(x).bottom > top + 0.5).map((x) => x.closest('.bcol').dataset.col.slice(0, 6) + ':' + x.dataset.id),
    stored: localStorage.getItem('chantier.batchGraphWidthMany'),
    z: new URLSearchParams(location.search).get('z'),
    zoom: [...document.querySelectorAll('[data-zoom]')].map((z) => z.dataset.zoom + ':' + (z.disabled ? 'off' : 'on')).join(' '),
    dots: [...document.querySelectorAll('.gdots i')].map((d) => d.classList.contains('on') ? '1' : '0').join(''),
    more: !!more && more.offsetParent !== null,
    legend: !!l && l.offsetParent !== null, expanded: btn?.getAttribute('aria-expanded'),
    follow: q('[data-recentre]')?.dataset.on ?? null,
    nodes: box.querySelectorAll('.node').length,
  };
}"""

SHIFT = r"""() => {
  const box = document.querySelector('.batches .gbox');
  const R = (e) => e.getBoundingClientRect();
  const b = R(box), left = b.left + box.clientLeft, right = left + box.clientWidth;
  const head = box.querySelector('.bhd').offsetHeight;
  const top = b.top + box.clientTop + head, bottom = b.top + box.clientTop + box.clientHeight;
  const p = R(box.querySelector('.band[data-band="progress"]'));
  const pure = box.scrollTop + (p.top + p.bottom) / 2 - (top + bottom) / 2;
  const crossing = [...box.querySelectorAll('.node')].filter((x) => {
    const from = R(x).top - top + box.scrollTop, to = R(x).bottom - top + box.scrollTop;
    return pure > from - 1 && pure < to + 1;
  }).map((x) => {
    const c = x.closest('.bcol');
    return c.dataset.col.slice(0, 9) + ':' + x.dataset.id + (R(c).right > left + 1 && R(c).left < right - 1 ? ' (in view)' : ' (out of view)');
  });
  return { rest: Math.round(box.scrollTop), centred: Math.round(pure), crossingAtCentred: crossing };
}"""


def say(tag, value):
    print(json.dumps({tag: value}, ensure_ascii=False), flush=True)


def swipe(page, cdp, dx=0, dy=0, x=190, y=480):
    cdp.send("Input.synthesizeScrollGesture", {"x": x, "y": y, "xDistance": dx, "yDistance": dy,
                                              "gestureSourceType": "touch", "speed": 700})
    page.wait_for_timeout(1300)


def mutate(r, pid, change):
    path = r.surface / "projects" / pid / "changes" / "4-batch"
    record = json.loads((path / "batch.json").read_text(encoding="utf-8"))
    change(record["crs"])
    for row in record["crs"]:
        folder = r.surface / "projects" / pid / "changes" / row["path"]
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "03-change-spec.md").write_text(f"# {row['title']}\n", encoding="utf-8")
    (path / "batch.json").write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
    with (path / "events.jsonl").open("a", encoding="utf-8") as f:
        f.write(json.dumps({"t": "2026-06-18T10:29:00Z", "actor": "driver", "kind": "round",
                            "cr": record["crs"][-1]["id"], "round": 1, "note": "round 1"}) + "\n")


def grow(pid, start, count, title):
    def change(rows):
        base = rows[-1]
        for i in range(count):
            row = dict(base, id=f"CR-{start + i}", order=start + i, title=f"{title} {i}", status="working",
                       after=[], path=f"4-batch/2-actives/{start + i}-added", updated="2026-06-18T10:29:00Z",
                       branch=f"chantier/b/cr-{start + i}", worktree=f"/work/demo.worktrees/CR-{start + i}")
            rows.append(row)
    return change


def probe(r):
    st = lambda page: page.evaluate(STATE)
    ctx = r.context(375, 812)
    page = ctx.new_page()
    r.open(page)  # warm-up: fonts in the cache
    ctx.close()

    for w, h in ((375, 812), (700, 900), (320, 700)):
        ctx = r.context(w, h)
        page = ctx.new_page()
        r.open(page)
        say(f"shift-{w}", page.evaluate(SHIFT))
        ctx.close()

    # C2
    ctx = r.context(375, 812)
    page = ctx.new_page()
    r.open(page)
    for stored, extra in (("180", ""), ("260", ""), ("400", ""), ("540", ""), ("124", ""), ("", ""),
                          ("180", "&z=400"), ("540", "&z=124"), ("999", "")):
        page.evaluate("v => localStorage.setItem('chantier.batchGraphWidthMany', v)", stored)
        r.open(page, extra)
        s = st(page)
        say(f"C2 stored={stored!r} extra={extra!r}", {k: s[k] for k in ("w", "inView", "cut", "stored", "z", "zoom", "under", "off")})
    page.evaluate("() => localStorage.removeItem('chantier.batchGraphWidthMany')")
    r.open(page)
    for i in range(6):
        plus = page.locator('[data-zoom="in"]')
        if plus.is_disabled():
            break
        plus.click()
        page.wait_for_timeout(400)
        s = st(page)
        say(f"C2 press+{i + 1}", {k: s[k] for k in ("w", "inView", "cut", "stored", "z", "zoom")})
    page.reload()
    page.wait_for_selector(".batches .bcol .graph .node")
    r.ds.settle(page)
    page.wait_for_timeout(700)
    s = st(page)
    say("C2 reload after presses to the top", {k: s[k] for k in ("w", "inView", "cut", "stored", "z", "zoom", "under")})
    ctx.close()

    # C4 and dots
    ctx = r.context(375, 812)
    page = ctx.new_page()
    r.open(page)
    cdp = ctx.new_cdp_session(page)
    say("C4 arrows visible", {d: page.locator(f'[data-pan="{d}"]').first.is_visible() for d in ("left", "right")})
    say("C4 open", {k: st(page)[k] for k in ("inView", "first", "cut", "left", "dots")})
    for i, dx in enumerate((-160, -60, -330, -900, 200, 70, 900)):
        swipe(page, cdp, dx=dx)
        s = st(page)
        say(f"C4 swipe{i} dx={dx}", {k: s[k] for k in ("inView", "first", "cut", "left", "dots", "follow")})
    for way in ("right", "left"):
        for i in range(8):
            button = page.locator(f'[data-pan="{way}"]').first
            if not button.is_visible() or button.is_disabled():
                break
            button.click()
            page.wait_for_timeout(1100)
            s = st(page)
            say(f"C4 {way}{i}", {k: s[k] for k in ("inView", "first", "cut", "left", "dots")})
    swipe(page, cdp, dx=-260)
    for width in (500, 344, 375):
        page.set_viewport_size({"width": width, "height": 812})
        page.wait_for_timeout(1200)
        s = st(page)
        say(f"C4 resize to {width} after a swipe", {k: s[k] for k in ("w", "inView", "first", "cut", "left", "dots")})
    full = page.locator("[data-fullpage]").first
    if full.is_visible():
        full.click()
        page.wait_for_timeout(1200)
        s = st(page)
        say("C4 full page", {k: s[k] for k in ("w", "inView", "cut", "dots", "more")})
    ctx.close()

    # C9
    for lang in ("en", "fr"):
        ctx = r.context(375, 812, lang)
        page = ctx.new_page()
        r.open(page, "", lang)
        button = page.locator("[data-legend]")
        read = "() => [...document.querySelectorAll('.glegend .lgi')].map((e) => e.innerText.replace(/\\s+/g, ' ').trim())"
        say(f"C9 {lang} folded", {**{k: st(page)[k] for k in ("legend", "expanded")}, "button": button.inner_text(),
                                  "swipe": page.locator(".gswipe").inner_text()})
        button.click()
        page.wait_for_timeout(300)
        say(f"C9 {lang} click", {**{k: st(page)[k] for k in ("legend", "expanded")}, "entries": page.evaluate(read)})
        button.click()
        page.wait_for_timeout(300)
        say(f"C9 {lang} click again", {k: st(page)[k] for k in ("legend", "expanded")})
        if lang == "en":
            page.evaluate("() => document.activeElement?.blur()")
            presses = 0
            while presses < 400 and not page.evaluate("() => document.activeElement?.hasAttribute('data-legend')"):
                page.keyboard.press("Tab")
                presses += 1
            say("C9 tab presses to reach the button", presses)
            for key in ("Enter", "Space", "Enter"):
                page.keyboard.press(key)
                page.wait_for_timeout(300)
                say(f"C9 key {key}", {k: st(page)[k] for k in ("legend", "expanded")})
            before = st(page)
            mutate(r, "shop-api", grow("shop-api", 460, 2, "Added by a live update"))
            page.wait_for_function("n => document.querySelectorAll('.batches .gbox .node').length > n",
                                   arg=before["nodes"], timeout=30000)
            page.wait_for_timeout(1200)
            s = st(page)
            say("C9 legend after a live update", {k: s[k] for k in ("legend", "expanded", "nodes", "under", "follow", "off")})
        ctx.close()

    # C8: following through live updates, then Recentre after the user's own scroll, at every step
    ctx = r.context(375, 812)
    page = ctx.new_page()
    r.open(page)
    cdp = ctx.new_cdp_session(page)
    for n, (pid, start, count) in enumerate((("design-system-tokens", 400, 5), ("docs-portal", 120, 3),
                                             ("invoice-exporter-with-a-long-name", 30, 9))):
        before = st(page)
        mutate(r, pid, grow(pid, start, count, f"A further item added while the page is open, wave {n}"))
        page.wait_for_function("n => document.querySelectorAll('.batches .gbox .node').length > n",
                               arg=before["nodes"], timeout=30000)
        page.wait_for_timeout(1500)
        s = st(page)
        say(f"C8 live update {n}", {k: s[k] for k in ("nodes", "follow", "top", "off", "under", "cut")})
    for step in range(5):
        for dy in (240, -530):
            swipe(page, cdp, dy=dy)
            moved = st(page)
            page.locator("[data-recentre]").first.click()
            page.wait_for_timeout(700)
            s = st(page)
            say(f"C8 step{step} recentre after dy={dy}", {"inView": s["inView"], "movedFollow": moved["follow"], "movedUnder": len(moved["under"]),
                                                          "follow": s["follow"], "off": s["off"], "under": s["under"], "cut": s["cut"]})
        plus = page.locator('[data-zoom="in"]')
        if plus.is_disabled():
            break
        plus.click()
        page.wait_for_timeout(700)
    ctx.close()
