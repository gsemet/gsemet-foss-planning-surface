# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49", "pillow"]
# ///
"""CR-695 Verifier probe. Usage: probe.py <head checkout> <base checkout> <scratch folder> <out folder>

One board per checkout, each on its own copy of docs/demo/ in <scratch folder>, clock fixed,
loopback. Each board is stopped by its own process id before the script ends."""

import base64
import io
import os
import shutil
import stat
import sys
from getpass import getuser
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

HEAD, BASE, SCRATCH, OUT = (Path(a).resolve() for a in sys.argv[1:5])
SECTION = sys.argv[5]  # images | behaviour | widths
sys.path.insert(0, str(HEAD / "scripts"))
import docs_screenshots as ds  # noqa: E402

PRIVATE = [s.lower() for s in (getuser(), str(Path.home()), str(Path.home()).replace("\\", "/"), Path.home().name)]
BTN = "[data-copy-receipt]"
READ = """async () => { const [i] = await navigator.clipboard.read();
  const b = await i.getType('image/png'); const u = new Uint8Array(await b.arrayBuffer());
  let s = ''; for (const c of u) s += String.fromCharCode(c); return btoa(s); }"""
RESULTS = []


def check(claim, name, ok, detail=""):
    RESULTS.append((claim, ok))
    print(f"{'PASS' if ok else 'FAIL'} {claim} {name} {detail}", flush=True)


def remove(path):
    """rmtree that also takes git's read-only objects (Windows)."""
    def writable(func, name, _):
        os.chmod(name, stat.S_IWRITE)
        func(name)
    if path.exists():
        shutil.rmtree(path, onexc=writable)


def board(root, work):
    ds.Cfg.root, ds.Cfg.demo = root, root / "docs" / "demo"
    remove(work)
    work.mkdir(parents=True)
    surface = ds.make_surface(work)
    (work / "home").mkdir()
    proc, url = ds.start_board(surface, work / "home")
    return proc, url


def context(browser, work, width=1400, height=860, dpr=1, phone=False, lang="en", init=None):
    ds.set_scrub(work)
    ctx = browser.new_context(
        viewport={"width": width, "height": height},
        locale="fr-FR" if lang == "fr" else "en-US",
        timezone_id="UTC",
        color_scheme="light",
        reduced_motion="reduce",
        device_scale_factor=dpr,
        is_mobile=phone,
        has_touch=phone,
        permissions=["clipboard-read", "clipboard-write"],
    )
    ctx.clock.set_fixed_time(ds.CLOCK)
    ctx.route_web_socket("**/api/v1/ws", ds.fix_board_socket)
    ctx.route("**/api/v1/call/board.get", ds.fix_board_call)
    if init:
        ctx.add_init_script(init)
    return ctx


def open_page(ctx, url, project, lang="en"):
    ds.Cfg.lang = lang
    page = ctx.new_page()
    page.errors = []
    page.on("pageerror", lambda e: page.errors.append(str(e)))
    page.on("console", lambda m: m.type == "error" and page.errors.append(m.text))
    ds.goto(page, url, "costs", project)
    page.wait_for_selector(".ticket")
    page.wait_for_function("() => !/recomputing|recalcul…/.test(document.querySelector('.main').innerText)", timeout=30000)
    page.wait_for_timeout(1500)
    return page


def private(page):
    text = (page.inner_text("body")).lower()
    return [p for p in PRIVATE if p and p in text]


def sentinel(page):
    page.evaluate("navigator.clipboard.writeText('untouched')")


def clip(page):
    return page.evaluate("navigator.clipboard.readText().then(t => t, () => 'unreadable')")


def clear_toasts(page):
    page.evaluate("document.querySelectorAll('.toast').forEach(e => e.remove())")


def copied(page):
    page.wait_for_selector(".toast:has-text('copied'), .toast:has-text('copié')", timeout=30000)
    image = Image.open(io.BytesIO(base64.b64decode(page.evaluate(READ)))).convert("RGBA")
    page.wait_for_selector(f"{BTN}:not([disabled])")
    clear_toasts(page)
    return image


def copy(page, version=None):
    sentinel(page)
    page.click(BTN)
    if version:
        page.click(f"[data-copy='{version}']")
    return copied(page)


STATE = """() => ({menus: document.querySelectorAll('.copy-menu').length,
  items: [...document.querySelectorAll('.copy-menu [role=menuitem]')].map(e => e.textContent),
  expanded: document.querySelector('[data-copy-receipt]')?.getAttribute('aria-expanded'),
  haspopup: document.querySelector('[data-copy-receipt]')?.getAttribute('aria-haspopup'),
  focus: document.activeElement?.dataset?.key ?? document.activeElement?.tagName,
  panel: !!document.querySelector('#panel.open'),
  label: document.querySelector('[data-copy-receipt]')?.textContent})"""


def state(page):
    return page.evaluate(STATE)


# ---- images

def opaque(image):
    """The image without the clear rows under the box."""
    a = image.getchannel("A")
    y = image.height
    while a.getpixel((0, y - 1)) < 255:
        y -= 1
    return image.crop((0, 0, image.width, y))


def rows(image):
    data, stride = image.tobytes(), image.width * 4
    return [data[i * stride : (i + 1) * stride] for i in range(image.height)]


def common(a, b):
    n = 0
    for x, y in zip(a, b):
        if x != y:
            break
        n += 1
    return n


GEOM = """() => { const t = document.querySelector('.ticket'), r = t.getBoundingClientRect();
  const y = e => e.getBoundingClientRect();
  const foot = t.querySelector('.tfoot'), code = t.querySelector('.code');
  const rule = foot.nextElementSibling;
  return {height: r.height, footBottom: y(foot).bottom - r.top, codeTop: y(code).top - r.top,
    codeMargin: parseFloat(getComputedStyle(code).marginTop),
    between: (() => { const out = []; let e = foot.nextElementSibling; while (e !== code) { out.push(e.className || e.tagName); e = e.nextElementSibling; } return out; })(),
    crs: t.querySelectorAll('.r-cr').length, stamp: t.querySelector('.stamp')?.textContent ?? null,
    dpr: devicePixelRatio}; }"""


def compare_short(label, short, long, geom):
    s, l = rows(short), rows(opaque(long))
    pre = common(s, l)
    suf = common(s[::-1], l[::-1])
    removed = len(l) - len(s)
    scale = max(2, geom["dpr"])
    foot = (24 + geom["footBottom"]) * scale
    expected = (geom["codeTop"] - geom["footBottom"] - geom["codeMargin"]) * scale
    ok = pre + suf >= len(s) and pre >= foot - 2 and removed > 0
    check("C2", f"{label} short is the long minus one band after the budget block", ok,
          f"short {short.size} long {long.size} long-opaque {len(l)} prefix {pre} suffix {suf} tfoot-bottom {foot:.0f} removed {removed} page-detail~{expected:.0f} clear-rows-short {short.height - opaque(short).height} clear-rows-long {long.height - len(l)} between-on-page {geom['between']} crs {geom['crs']} stamp {geom['stamp']!r}")
    top = common(s, [s[0]] * len(s))
    bottom = common(s[::-1], [s[-1]] * len(s))
    check("C2", f"{label} bottom margin equals top margin", abs(top - bottom) <= 3, f"top {top} bottom {bottom} rows of one colour")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    hw, bw = SCRATCH / "v", SCRATCH / "w"
    hp = bp = None
    try:
        hp, hurl = board(HEAD, hw)
        bp, burl = board(BASE, bw) if SECTION == "images" else (None, None)
        with sync_playwright() as p:
            browser = p.chromium.launch()
            run(browser, hurl, hw, burl, bw)
            browser.close()
    finally:
        for proc in (hp, bp):
            if proc is not None:
                ds.stop(proc)
                print("board stopped, pid", proc.pid, "exit", proc.poll())
        for w in (hw, bw):
            remove(w)
            print("removed", w.name, not w.exists())
    failed = [c for c, ok in RESULTS if not ok]
    print("TOTAL", len(RESULTS), "FAILED", len(failed), sorted(set(failed)))


def run(browser, hurl, hw, burl, bw):
    if SECTION == "behaviour":
        return behaviour(browser, hurl, hw)
    if SECTION == "widths":
        return widths(browser, hurl, hw)
    images = {}
    # ---- C2, C3, C4 and the screenshots
    for size, width, height, phone, dpr in (("pc", 1400, 860, False, 1), ("phone", 375, 812, True, 1),
                                            ("dpr3", 1100, 800, False, 3), ("dpr125", 1280, 800, False, 1.25)):
        for project in ("mobile-app", "shop-api"):
            tag = f"{size} {project}"
            hctx = context(browser, hw, width, height, dpr, phone)
            page = open_page(hctx, hurl, project)
            check("privacy", f"{tag} page text", not private(page), "")
            geom = page.evaluate(GEOM)
            before_html = page.inner_html(".ticket")
            page.locator(".ticket").screenshot(path=str(SCRATCH / "t0.png"), animations="disabled")
            page.evaluate("""() => { window.seen = new Set(); window.labels = new Set(); window.muts = 0;
              const t = document.querySelector('.ticket'); window.orig = t;
              new MutationObserver(m => { window.muts += m.length; }).observe(t, {subtree: true, childList: true, attributes: true, characterData: true});
              new MutationObserver(() => { const n = document.querySelector('.ticket'); if (n) window.seen.add(n.innerHTML);
                const b = document.querySelector('[data-copy-receipt]'); if (b) window.labels.add(b.textContent + (b.disabled ? ' [disabled]' : '')); })
               .observe(document.querySelector('#view'), {subtree: true, childList: true, attributes: true, characterData: true}); }""")
            short = copy(page, "short")
            seen = page.evaluate("[...window.seen]")
            muts = page.evaluate("window.muts")
            same_node = page.evaluate("window.orig === document.querySelector('.ticket')")
            labels = page.evaluate("[...window.labels]")
            page.locator(".ticket").screenshot(path=str(SCRATCH / "t1.png"), animations="disabled")
            px_same = Image.open(SCRATCH / "t0.png").tobytes() == Image.open(SCRATCH / "t1.png").tobytes()
            after_html = page.inner_html(".ticket")
            check("C4", f"{tag} receipt on the page unchanged by a short copy",
                  after_html == before_html and all(s == before_html for s in seen) and px_same,
                  f"distinct-during {len(seen)} ticket-mutations {muts} same-node {same_node} pixels-same {px_same}")
            check("C5", f"{tag} button disabled reading copying while the copy runs", "copying… [disabled]" in labels, str(sorted(labels)))
            long = copy(page, "long")
            check("errors", f"{tag} head console", not page.errors, str(page.errors))
            hctx.close()

            bctx = context(browser, bw, width, height, dpr, phone)
            page = open_page(bctx, burl, project)
            base = copy(page)
            check("C3", f"{tag} long PNG equals the base's PNG",
                  base.size == long.size and base.tobytes() == long.tobytes(), f"base {base.size} head {long.size}")
            check("errors", f"{tag} base console", not page.errors, str(page.errors))
            bctx.close()

            compare_short(tag, short, long, geom)
            images[(size, project)] = (short, long)
            short.save(OUT / f"short-{size}-{project}.png")
            long.save(OUT / f"long-{size}-{project}.png")

    for project in ("mobile-app", "shop-api"):
        short, long = images[("pc", project)]
        gap = 48
        canvas = Image.new("RGB", (short.width + long.width + 3 * gap, long.height + 2 * gap), (130, 130, 130))
        canvas.paste(short, (gap, gap), short)
        canvas.paste(long, (short.width + 2 * gap, gap), long)
        canvas.save(OUT / f"side-by-side-{project}.png")

    # ---- the button's area, before (base) and after (head, menu open)
    for size, width, height, phone in (("pc", 1400, 860, False), ("phone", 375, 812, True)):
        for project in ("mobile-app", "shop-api"):
            box = None
            for side, ctx_work, url in (("before", bw, burl), ("after", hw, hurl)):
                ctx = context(browser, ctx_work, width, height, 1, phone)
                page = open_page(ctx, url, project)
                page.locator(".age").evaluate("e => e.scrollIntoView({block: 'center'})")
                page.wait_for_timeout(300)
                if box is None:
                    a = page.locator(".age").bounding_box()
                    x = 0 if phone else max(0, a["x"] - 24)
                    w = width - x if phone else min(width - x, 720)
                    box = {"x": x, "y": max(0, a["y"] - 40), "width": w, "height": min(a["height"] + 170, height - max(0, a["y"] - 40))}
                if side == "after":
                    page.click(BTN)
                    page.mouse.move(1, 1)
                    page.wait_for_timeout(300)
                check("privacy", f"{side} {size} {project}", not private(page))
                page.screenshot(path=str(OUT / f"{side}-{size}-{project}.png"), clip=box, animations="disabled", caret="hide")
                ctx.close()


def behaviour(browser, url, work):
    # ---- C1
    for lang, names in (("en", ["Short, without the detail", "Long, the whole receipt"]),
                        ("fr", ["Court, sans le détail", "Long, le ticket entier"])):
        ctx = context(browser, work, lang=lang)
        page = open_page(ctx, url, "mobile-app", lang)

        def opens(when):
            sentinel(page)
            href = page.evaluate("location.href")
            store = page.evaluate("JSON.stringify([Object.entries(localStorage), Object.entries(sessionStorage)])")
            page.click(BTN)
            page.wait_for_timeout(300)
            s = state(page)
            ok = (s["menus"] == 1 and s["items"] == names and s["expanded"] == "true" and s["haspopup"] == "menu"
                  and s["focus"] == "copy-short" and clip(page) == "untouched")
            kept = (page.evaluate("location.href") == href and
                    page.evaluate("JSON.stringify([Object.entries(localStorage), Object.entries(sessionStorage)])") == store)
            check("C1", f"{lang} {when}: opens short then long, clipboard untouched, address and storage unchanged",
                  ok and kept and page.locator(".toast").count() == 0, str(s))
            page.click(BTN)

        opens("first click")
        copy(page, "short")
        opens("after a short copy")
        copy(page, "long")
        opens("after a long copy")
        copy(page, "short")
        page.reload()
        ds.settle(page)
        page.wait_for_selector(".ticket")
        opens("after a reload")
        check("errors", f"C1 {lang} console", not page.errors, str(page.errors))
        ctx.close()

    # ---- C5
    for project in ("mobile-app", "shop-api"):
        ctx = context(browser, work)
        page = open_page(ctx, url, project)
        sentinel(page)

        def expect(name, menus, focus=None, panel=None, extra=True):
            page.wait_for_timeout(250)
            s = state(page)
            ok = (s["menus"] == menus and s["expanded"] == ("true" if menus else "false")
                  and (focus is None or s["focus"] == focus) and (panel is None or s["panel"] == panel)
                  and clip(page) == "untouched" and extra)
            check("C5", f"{project} {name}", ok, f"menus {s['menus']} focus {s['focus']} panel {s['panel']}")

        page.focus(BTN)
        page.keyboard.press("Enter")
        expect("Enter on the button opens, focus on the first entry", 1, "copy-short")
        for key, want in (("ArrowDown", "copy-long"), ("ArrowDown", "copy-short"), ("ArrowUp", "copy-long"), ("ArrowUp", "copy-short")):
            page.keyboard.press(key)
            expect(f"{key} moves to {want}", 1, want)
        page.keyboard.press("Escape")
        expect("Escape closes, focus back on the button", 0, "copy-receipt")
        page.keyboard.press("Space")
        expect("Space on the button opens", 1, "copy-short")
        page.click(BTN)
        expect("second click closes", 0, "copy-receipt")
        page.click(BTN)
        page.mouse.click(700, 15)
        expect("click on the bare page outside closes", 0)
        page.click(BTN)
        page.locator(".ticket .total").click()
        expect("click on the receipt closes", 0)
        page.click(BTN)
        box = page.locator(".copy-menu").bounding_box()
        page.mouse.click(box["x"] + 2, box["y"] + 2)
        expect("click on the menu's own padding keeps it, copies nothing", 1)
        page.focus("[data-copy='long']")
        page.evaluate("""async () => { const s = await import(new URL('js/core/store.js', document.baseURI));
            for (const now of ['2026-06-18T11:00:00Z', '2026-06-18T12:00:00Z']) s.update({now}); }""")
        expect("menu and focus stay through a redraw of the page", 1, "copy-long")
        if project == "shop-api":
            page.evaluate("""async () => { const s = await import(new URL('js/core/store.js', document.baseURI));
                const b = s.snapshot().data.batch; s.update({data: {...s.snapshot().data, batch: {...b, spent_usd: (b.spent_usd ?? 0) + 1}}}); }""")
            expect("menu stays open through a data redraw of a running batch", 1, None)
        # leaving the page: the router, not a click (a click would be an outside click)
        page.evaluate("""async () => { const r = await import(new URL('js/core/router.js', document.baseURI)); r.go({view: 'home'}); }""")
        page.wait_for_selector(".costs", state="detached")
        page.go_back()
        page.wait_for_selector(".ticket")
        expect("leaving the page closes: the menu is shut on return", 0)
        page.click(BTN)
        page.go_back()
        page.wait_for_selector(".costs", state="detached")
        page.go_forward()
        page.wait_for_selector(".ticket")
        expect("browser Back with the menu open, then return: shut", 0)
        # a panel open behind the menu
        rows_ = page.locator("#view [data-open]")
        opened = False
        for i in range(rows_.count()):
            if not rows_.nth(i).is_visible():
                continue
            rows_.nth(i).click()
            page.wait_for_timeout(1200)
            if page.locator("#panel.open").count():
                print("panel opened by row", i, rows_.nth(i).get_attribute("data-open"), "of", rows_.count())
                opened = True
                break
        print(project, "openable rows", rows_.count(), "panel opened", opened)
        if opened:
            page.wait_for_timeout(500)
            page.focus(BTN)
            page.keyboard.press("Enter")
            expect("menu over an open panel", 1, "copy-short", True)
            page.keyboard.press("ArrowDown")
            expect("arrows with a panel open", 1, "copy-long", True)
            page.keyboard.press("Escape")
            expect("Escape closes the menu only, the panel stays open", 0, "copy-receipt", True)
            page.keyboard.press("Escape")
            expect("a second Escape closes the panel", 0, None, False)
        elif project == "shop-api":
            check("C5", "a panel could be opened on shop-api", False)
        # Enter copies each entry
        for moves, name in (((), "short"), (("ArrowDown",), "long")):
            page.focus(BTN)
            page.keyboard.press("Enter")
            for key in moves:
                page.keyboard.press(key)
            page.keyboard.press("Enter")
            image = copied(page)
            page.wait_for_timeout(250)
            s = state(page)
            want = opaque(Image.open(OUT / f"{name}-pc-{project}.png").convert("RGBA")).height
            check("C5", f"{project} Enter on the {name} entry copies it, menu shut, focus back on the button",
                  s["menus"] == 0 and s["focus"] == "copy-receipt" and opaque(image).height == want,
                  f"{image.size} focus {s['focus']}")
        check("errors", f"C5 {project} console", not page.errors, str(page.errors))
        ctx.close()

    # ---- C6 in the browser: no clipboard support, then a page that is not a secure context
    for name, init in (("no ClipboardItem", "delete window.ClipboardItem; window.ClipboardItem = undefined;"),
                       ("no clipboard.write", "Object.defineProperty(Clipboard.prototype, 'write', {value: undefined});"),
                       ("not a secure context", "Object.defineProperty(window, 'isSecureContext', {get: () => false});")):
        for lang in ("en", "fr"):
            ctx = context(browser, work, lang=lang, init=init)
            page = open_page(ctx, url, "mobile-app", lang)
            btn = page.locator(BTN)
            disabled = btn.is_disabled()
            btn.click(force=True)
            page.wait_for_timeout(300)
            page.locator(".tipwrap").filter(has=btn).hover()
            tip = page.locator(".tipwrap").filter(has=btn).locator(".tip")
            page.wait_for_timeout(300)
            s = state(page)
            check("C6", f"{name} {lang}: greyed, tooltip, no menu", disabled and s["menus"] == 0 and s["haspopup"] is None and tip.is_visible(),
                  f"tip {tip.inner_text()[:90]!r}" .replace(chr(10), " "))
            ctx.close()


def widths(browser, url, work):
    # ---- the menu inside the page at every width
    for lang in ("en", "fr"):
        for project in ("mobile-app", "shop-api"):
            for width in (320, 360, 375, 600, 760, 761, 900, 961, 1001, 1100, 1280, 1400, 1920):
                phone = width <= 600
                ctx = context(browser, work, width, 800, phone=phone, lang=lang)
                page = open_page(ctx, url, project, lang)
                over0 = page.evaluate("document.documentElement.scrollWidth")
                page.click(BTN)
                page.wait_for_timeout(200)
                g = page.evaluate("""() => { const m = document.querySelector('.copy-menu').getBoundingClientRect();
                    const v = document.querySelector('.costs').getBoundingClientRect();
                    const hit = [...document.querySelectorAll('.copy-menu button')].map(b => { const r = b.getBoundingClientRect();
                      return [r.left + 3, r.right - 3].every(x => document.elementFromPoint(x, r.top + r.height / 2) === b); });
                    return {l: m.left, r: m.right, vl: v.left, vr: v.right, hit, sw: document.documentElement.scrollWidth, iw: innerWidth}; }""")
                ok = g["l"] >= 0 and g["l"] >= g["vl"] - 0.5 and g["r"] <= min(g["vr"], g["iw"]) + 0.5 and all(g["hit"]) and g["sw"] <= over0
                check("C5-width", f"{lang} {project} {width}: menu inside the page, both entries reachable", ok,
                      f"menu {g['l']:.0f}..{g['r']:.0f} page {g['vl']:.0f}..{g['vr']:.0f} window {g['iw']} hit {g['hit']}")
                if (lang, project) == ("fr", "shop-api") and width in (320, 1001):
                    check("privacy", f"fr menu {width}", not private(page))
                    page.screenshot(path=str(OUT / f"menu-fr-{width}.png"), animations="disabled")
                ctx.close()


main()
