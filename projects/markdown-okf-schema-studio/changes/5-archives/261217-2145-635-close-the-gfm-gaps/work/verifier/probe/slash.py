import json, sys, pathlib
from playwright.sync_api import sync_playwright
root = pathlib.Path(sys.argv[1]); here = pathlib.Path(sys.argv[2])
page_file = root / "out/reports/visual/pages/05-long-chapter--light--sticky-3--default.html"
with sync_playwright() as p:
    b = p.chromium.launch()
    ctx = b.new_context(viewport={"width": 900, "height": 1000}, device_scale_factor=1.5, reduced_motion="reduce")
    pg = ctx.new_page()
    pg.goto(page_file.as_uri())
    pg.locator("[data-sphinx-preview-edit-toggle]").click()
    pg.wait_for_timeout(300)
    pg.add_style_tag(content="[data-sphinx-preview-sticky-headings] { display: none !important; }")
    para = pg.locator("main > p[data-sphinx-source-line]").nth(1)
    para.evaluate("e => e.scrollIntoView({block:'start'})")
    pg.wait_for_timeout(200)
    para.click()
    area = pg.locator(".sphinx-preview-block-editor textarea")
    area.wait_for(state="visible", timeout=3000)
    pg.locator(".sphinx-preview-block-editor-host").locator("select[data-edit-palette-mode-select]").select_option("gfm")
    pg.wait_for_timeout(200)
    buttons = pg.evaluate("""() => [...document.querySelectorAll('.sphinx-preview-edit-palette > button')].map(b => [b.dataset.editAction, b.getAttribute('aria-label'), b.title])""")
    print("PALETTE", json.dumps(buttons))
    area.focus(); area.press("End"); area.press("Enter")
    def ids():
        return pg.evaluate("""() => { const m = document.querySelector('[data-slash-menu]'); return m ? [...m.querySelectorAll('[data-slash-id]')].map(o => [o.dataset.slashId, o.textContent.trim().slice(0,40), !!o.querySelector('svg')]) : null }""")
    for q, name in (("h6", "slash-h6"), ("inline", "slash-inline-code"), ("code", None)):
        pg.keyboard.type("/" + q); pg.wait_for_timeout(250)
        print("QUERY", q, json.dumps(ids()))
        if name:
            pg.screenshot(path=str(here / f"{name}.png"))
        for _ in range(len(q) + 1): pg.keyboard.press("Backspace")
        pg.wait_for_timeout(150)
    # shortcut tooltip of inline code
    pg.locator(".sphinx-preview-edit-palette [data-edit-action='inlineCode']").hover()
    pg.wait_for_timeout(600)
    print("TITLE", pg.locator(".sphinx-preview-edit-palette [data-edit-action='inlineCode']").evaluate("e => [e.title, e.getAttribute('aria-keyshortcuts'), e.getAttribute('aria-label')]"))
    b.close()
