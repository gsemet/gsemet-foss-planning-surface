"""CR-704 C3: two projects (and one) on a narrow page, every step."""


def probe(r):
    for w, h in ((375, 812), (700, 900)):
        ctx = r.context(w, h)
        page = ctx.new_page()
        r.open(page)
        for i in range(6):
            m = r.m(page)
            print(f"{r.surface.name} N {w} press{i}: box={m['box']} widths={m['widths']} inView={m['inView']} sum={m['sumInView']} cut={m['cut']} zoom={m['zoom']} stored={m['stored']} moreShown={m['legend']['moreShown']} legendShown={m['legend']['shown']} under={len(m['bad']['under'])}", flush=True)
            plus = page.locator('[data-zoom="in"]')
            if plus.is_disabled():
                break
            plus.click()
            page.wait_for_timeout(600)
        ctx.close()
