"""C10, C11: the same captures on a tree (base or head); r.out says which."""

import json

NARROW = {"phone": (375, 812, 2), "w700": (700, 900, 1), "sidebar": (500, 800, 2)}


def shot(page, path):
    page.screenshot(path=str(path), animations="disabled", caret="hide")


def graph_tab(r, name, w, h, scale):
    ctx = r.context(w, h, scale=scale)
    page = ctx.new_page()
    r.ds.Cfg.lang = "en"
    r.ds.goto(page, r.url, "batch&t=graph", "design-system-tokens")
    page.wait_for_selector(".graph svg.edges path.head", state="attached")
    r.ds.settle(page)
    page.wait_for_timeout(900)
    shot(page, r.out / f"batch-graph-{name}.png")
    ctx.close()


def probe(r):
    for name, (w, h, scale) in NARROW.items():
        ctx = r.context(w, h, scale=scale)
        page = ctx.new_page()
        r.open(page)
        shot(page, r.out / f"batches-{name}.png")
        ctx.close()
    # the wide Batches page: opening, every width, and Narrow columns
    for width, height in ((1400, 860), (1180, 800)):
        ctx = r.context(width, height, scale=1)
        page = ctx.new_page()
        r.open(page)
        tag = f"wide{width}"
        shot(page, r.out / f"batches-{tag}.png")
        for i in range(2):
            page.locator('[data-zoom="out"]').first.click()
            page.wait_for_timeout(700)
        k = 0
        while True:
            page.mouse.move(0, 0)
            shot(page, r.out / f"batches-{tag}-step{k}.png")
            plus = page.locator('[data-zoom="in"]').first
            if plus.is_disabled() or k > 5:
                break
            plus.click()
            page.wait_for_timeout(700)
            k += 1
        if page.locator("[data-narrow]").count():
            page.locator("[data-narrow]").first.click()
            page.wait_for_timeout(900)
            page.mouse.move(0, 0)
            shot(page, r.out / f"batches-{tag}-narrowcols.png")
        print(json.dumps({"wide": width, "steps": k + 1}))
        ctx.close()
    graph_tab(r, "wide", 1400, 860, 1)
    graph_tab(r, "phone", 375, 812, 2)
    graph_tab(r, "w700", 700, 900, 1)
    # the time cards: their rules moved to another sheet
    for name, w, h in (("wide", 1400, 860), ("phone", 375, 812)):
        ctx = r.context(w, h, scale=1)
        page = ctx.new_page()
        r.ds.goto(page, r.url, "batch&t=cards", "docs-portal")
        page.wait_for_selector(".card-paper")
        r.ds.settle(page)
        page.wait_for_timeout(600)
        shot(page, r.out / f"timecards-{name}.png")
        ctx.close()
