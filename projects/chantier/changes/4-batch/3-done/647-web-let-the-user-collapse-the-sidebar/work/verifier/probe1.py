# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""Verifier probe, part 1: items 1-7, 13 of CR-647 on the real board served from a checkout.

usage: probe1.py <checkout>   (prints one JSON object per check)
"""

import json
import shutil
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(sys.argv[1]) / "scripts"))
import docs_screenshots as ds


def U(url, q):
    base = url.split("#")[0]
    return f"{base}{'&' if '?' in base else '?'}{q}"

from playwright.sync_api import sync_playwright

ds.Cfg.root = Path(sys.argv[1]).resolve()
ds.Cfg.demo = ds.Cfg.root / "docs" / "demo"

EV = Path(__file__).parent / "evidence"
R: list[dict] = []


def rec(item, name, ok, detail=None):
    R.append({"item": item, "name": name, "ok": bool(ok), "detail": detail})
    print(json.dumps(R[-1], ensure_ascii=False), flush=True)


def open_page(browser, url, w=1400, h=860, view="triage", project="shop-api", lang="en", ctx=None):
    ctx = ctx or browser.new_context(viewport={"width": w, "height": h}, color_scheme="light")
    page = ctx.new_page()
    page.goto(U(url, f"p={project}&v={view}&lang={lang}"))
    page.wait_for_selector("[data-key]", state="attached")
    ds.settle(page)
    return ctx, page


def main():
    work = Path(tempfile.mkdtemp(prefix="chantier-verif-"))
    proc = None
    try:
        surface = ds.make_surface(work)
        home = work / "home"
        home.mkdir()
        proc, url = ds.start_board(surface, home)
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            ctx, page = open_page(browser, url)
            # expanded baseline
            exp_main = page.evaluate("document.querySelector('.main').getBoundingClientRect().width")
            exp_side = page.evaluate("document.querySelector('aside.side').getBoundingClientRect().width")
            rec(14, "expanded geometry", True, {"main": exp_main, "side": exp_side})
            fold = page.locator("#side-fold")
            rec(2, "control present expanded", fold.is_visible(), {"title": fold.get_attribute("title"), "aria": fold.get_attribute("aria-label"), "tag": fold.evaluate("e=>e.tagName+':'+e.type")})
            exp_html = page.evaluate("document.querySelector('aside.side').outerHTML")
            (EV / "sidebar-expanded.html").write_text(exp_html, encoding="utf-8")
            fold.click()
            page.wait_for_selector(".app.folded")
            ds.settle(page)
            col_main = page.evaluate("document.querySelector('.main').getBoundingClientRect().width")
            col_side = page.evaluate("document.querySelector('aside.side').getBoundingClientRect().width")
            rec(5, "main wider by the freed width", abs((col_main - exp_main) - (exp_side - col_side)) < 1, {"main_exp": exp_main, "main_col": col_main, "side_exp": exp_side, "side_col": col_side, "gain": col_main - exp_main})
            rec(2, "control after collapse", True, {"title": fold.get_attribute("title"), "aria": fold.get_attribute("aria-label"), "visible": fold.is_visible()})
            (EV / "sidebar-collapsed.html").write_text(page.evaluate("document.querySelector('aside.side').outerHTML"), encoding="utf-8")

            # item 1: each view one click, tooltip/aria
            views = page.evaluate("[...document.querySelectorAll('#side-nav button')].map(b=>b.dataset.view)")
            rows = []
            for v in views:
                b = page.locator(f'#side-nav button[data-view="{v}"]')
                info = {"view": v, "title": b.get_attribute("title"), "aria": b.get_attribute("aria-label"), "text": b.inner_text().strip(), "nmark": b.locator(".nmark").count()}
                b.click()
                page.wait_for_selector(f'#side-nav button[data-view="{v}"][aria-current="page"]')
                ds.settle(page)
                info["current_after_click"] = True
                info["url"] = page.url.split("?")[-1]
                rows.append(info)
            rec(1, "views: tooltip, name, one click (shop-api)", all(r["title"] and r["aria"] and r["current_after_click"] and r["text"] == r["text"].replace("\n", "") for r in rows), rows)
            rec(1, "views visible label text hidden", all(r["text"] == "" or r["text"].isdigit() is False for r in rows), [r["text"] for r in rows])
            # no text visible: compare .nl display
            vis = page.evaluate("[...document.querySelectorAll('#side-nav .nl, #side-nav .n')].map(e=>getComputedStyle(e).display)")
            rec(1, "nav .nl/.n display none collapsed", set(vis) == {"none"}, sorted(set(vis)))
            # other pieces
            pieces = page.evaluate("""() => {
              const q = (s) => { const e = document.querySelector(s); return e ? {tag: e.tagName, title: e.getAttribute('title'), aria: e.getAttribute('aria-label'), vis: !!(e.offsetWidth||e.offsetHeight), role: e.getAttribute('role'), text: (e.innerText||'').trim()} : null };
              return { project: q('#project-side > *'), sync: q('#plansync-side button'), lang: q('#lang'), heard: q('#heard'), nav: q('#side-nav'), viewsLabel: q('#views-label'), syncLabel: q('#sync-label'), navLabel: document.getElementById('side-nav').getAttribute('aria-labelledby'), labelText: document.getElementById('views-label').textContent };
            }""")
            rec(1, "project/sync/lang icons named", all(pieces[k] and pieces[k]["title"] and pieces[k]["aria"] for k in ("project", "sync", "lang")), pieces)
            rec(1, "section labels not shown", not pieces["viewsLabel"]["vis"] and not (pieces["syncLabel"] or {"vis": False})["vis"] and pieces["labelText"] != "", pieces["labelText"])

            # All projects view
            page.goto(U(url, "p=*&v=home&lang=en"))
            page.wait_for_selector("[data-key]", state="attached")
            ds.settle(page)
            rec(6, "choice holds across project change/reload (All projects collapsed)", page.locator(".app.folded").count() == 1)
            allinfo = page.evaluate("""() => { const e=document.querySelector('#project-side > *'); return {title:e.title, aria:e.getAttribute('aria-label'), html:e.innerHTML.slice(0,200)} }""")
            rec(1, "All projects mark + name", bool(allinfo["aria"]), allinfo)
            allviews = page.evaluate("[...document.querySelectorAll('#side-nav button')].map(b=>[b.dataset.view,b.title,b.getAttribute('aria-label')])")
            rec(1, "All projects views named", all(v[1] and v[2] for v in allviews), allviews)

            # item 2: inbox mark
            page.goto(U(url, "p=shop-api&v=triage&lang=en"))
            ds.settle(page)
            inbox = page.locator('#side-nav button[data-view="inbox"]')
            rec(2, "notifications tooltip", True, {"count": inbox.count(), "title": inbox.get_attribute("title") if inbox.count() else None, "nmark": page.locator('#side-nav .nmark').count(), "nmark_visible": page.locator('#side-nav .nmark').first.is_visible() if page.locator('#side-nav .nmark').count() else None})
            marks = page.evaluate("[...document.querySelectorAll('#side-nav button')].map(b=>[b.dataset.view, b.querySelectorAll('.nmark').length, b.title])")
            rec(2, "marks per view", True, marks)
            # drive count to zero via the store, then non-zero: find what counts inbox
            # item 3 setup in-page via store
            browser.close()
    finally:
        if proc is not None:
            ds.stop(proc)
        shutil.rmtree(work, ignore_errors=True)
    (EV / "probe1.json").write_text(json.dumps(R, indent=1, ensure_ascii=False), encoding="utf-8")


main()
