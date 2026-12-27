"""C8: tables and internal links of the built page. argv: <html dir> <evidence dir>"""

import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

HTML, OUT = Path(sys.argv[1]), Path(sys.argv[2])
with sync_playwright() as p:
    try:
        browser = p.chromium.launch()
    except Exception as error:  # fall back to the installed Edge
        print("bundled chromium unavailable:", str(error).split("\n")[0][:120])
        browser = p.chromium.launch(channel="msedge")
    page = browser.new_page(viewport={"width": 1280, "height": 900})
    page.goto((HTML / "reference/okf-schema-vs-spec.html").as_uri())
    article = "[role=main]" if page.query_selector("[role=main]") else "article"
    print("tables:", page.eval_on_selector_all(
        f"{article} table", "ts => ts.map(t => [t.rows.length, t.rows[0].innerText.replace(/\\s+/g,' ')])"))
    print("blockquotes:", page.eval_on_selector_all(f"{article} blockquote", "q => q.length"))
    links = page.eval_on_selector_all(f"{article} a", "as => as.map(a => [a.innerText, a.href, a.getAttribute('href')])")
    here = page.url.split("#")[0]
    for text, href, raw in links:
        if raw.startswith("http"):
            print(f"  external {text!r} -> {raw}")
            continue
        target, _, anchor = href.partition("#")
        from urllib.parse import unquote, urlparse
        from urllib.request import url2pathname
        file = Path(url2pathname(urlparse(target).path))
        ok = file.is_file() and (not anchor or f'id="{unquote(anchor)}"' in file.read_text(encoding="utf-8"))
        if text.strip() and text != "¶" and text != "#":
            print(f"  internal {text!r} -> {raw} resolves: {ok}")
        elif not ok:
            print(f"  BROKEN {raw}")
    for label in ("Rules stricter than OKF 0.3", "Additional properties are schema-controlled"):
        link = page.locator(f"{article} a.reference.internal", has_text=label).first
        link.click()
        heading = page.evaluate(
            "() => { const e = document.getElementById(location.hash.slice(1));"
            " const h = e && (e.matches('section') ? e.querySelector('h1,h2,h3') : e.closest('section').querySelector('h1,h2,h3'));"
            " return [location.hash, h && h.innerText] }")
        print(f"click {label!r} -> {heading}")
    page.locator(f"{article} a.reference.internal", has_text="Rules stricter than OKF 0.3").first.click()
    page.screenshot(path=str(OUT / "c8-stricter-rules.png"))
    page.locator(f"{article} table").nth(2).screenshot(path=str(OUT / "c8-summary-table.png"))
    browser.close()
