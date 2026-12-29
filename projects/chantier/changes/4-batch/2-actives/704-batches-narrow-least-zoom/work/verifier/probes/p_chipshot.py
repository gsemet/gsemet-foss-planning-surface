"""CR-704: the card's chip after the state icon at a 780px window, step 260."""


def probe(r):
    ctx = r.context(780, 800)
    page = ctx.new_page()
    r.open(page)
    page.evaluate("() => localStorage.setItem('chantier.batchGraphWidthMany', '260')")
    r.open(page)
    page.wait_for_timeout(2000)
    page.screenshot(path=str(r.out / "after-w780x800-step260.png"), animations="disabled", caret="hide")
    ctx.close()
