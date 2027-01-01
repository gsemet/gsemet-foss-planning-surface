"""CR-704 C8 under stress: many columns with many cards of different heights, every window and step."""


def probe(r):
    ctx = r.context(375, 812)
    page = ctx.new_page()
    r.open(page)
    ctx.close()
    for w, h in ((320, 568), (360, 640), (375, 667), (375, 812), (414, 896), (500, 800), (600, 960), (700, 900), (760, 500), (780, 800)):
        ctx = r.context(w, h)
        page = ctx.new_page()
        r.open(page)
        rows = []
        for step in ("124", "180", "260", "400", "540"):
            page.evaluate("v => localStorage.setItem('chantier.batchGraphWidthMany', v)", step)
            r.open(page)
            m = r.m(page)
            rows.append(f"{step}: n={m['inView']} under={len(m['bad']['under'])} off={m['progressMidOff']}/{m['view']} progressVisible={m['progressVisible']} cut={len(m['cut'])} other={ {k: len(v) for k, v in m['bad'].items() if v and k != 'under'} }")
        print(f"DENSE {w}x{h} (box {m['box']})", flush=True)
        for row in rows:
            print("  " + row, flush=True)
        ctx.close()
