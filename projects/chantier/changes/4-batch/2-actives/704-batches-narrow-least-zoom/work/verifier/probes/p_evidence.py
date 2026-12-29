"""CR-704: the kept captures, before (base) and after (head), fonts warm."""


def probe(r):
    side = "before" if r.ds.Cfg.root.name == "b" else "after"

    def shot(name, w, h, stored=None, legend=False):
        ctx = r.context(w, h, scale=2 if w < 480 else 1)
        page = ctx.new_page()
        r.open(page)
        if stored:
            page.evaluate("v => localStorage.setItem('chantier.batchGraphWidthMany', v)", stored)
        r.open(page)
        if legend:
            page.locator("[data-legend]").click()
        page.wait_for_timeout(2500)
        page.screenshot(path=str(r.out / f"{side}-{name}.png"), animations="disabled", caret="hide")
        print(side, name, page.evaluate("() => { const b = document.querySelector('.batches .gbox'); return [b.clientWidth, Math.round(b.scrollTop), Math.round(b.scrollLeft)]; }"))
        ctx.close()

    shot("phone-375x812", 375, 812)
    shot("w700x900", 700, 900)
    shot("phone-375x667", 375, 667)
    shot("w780x800-step180", 780, 800, "180")
    if side == "before":
        shot("phone-375x812-step124", 375, 812, "124")
    else:
        shot("phone-375x812-legend", 375, 812, legend=True)
