import sys
from common import *
HOSTSEL = ".site-header, .site-header a, .hostbox h2, .hostbox table, .hostbox td, .hostbox ul, .hostbox li a, #hostp, #hostp a, .site-footer, body"
REP = ".okfreq-report, .okfreq-report *"
SKIP = ("width","height","inline-size","block-size","perspective-origin","transform-origin")  # layout sizes can differ with content flow? reported separately
def run():
    with sync_playwright() as p:
        b = browser(p)
        for vw, label in ((1200, "wide"), (500, "narrow")):
            ctx = b.new_context(viewport={"width": vw, "height": 900}); pg = ctx.new_page()
            errs = []; pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None); pg.on("pageerror", lambda e: errs.append(str(e)))
            def get(variant, page, sel):
                pg.goto(url(variant, page)); pg.wait_for_load_state("load"); return snap(pg, sel)
            for page in PAGES:
                for order in ("after", "before"):
                    # 1 host elements same with and without viewer.css
                    d = diff(get(f"base_{order}", page, HOSTSEL), get(f"noview_{order}", page, HOSTSEL))
                    print(f"[{label}] host-elems viewer.css vs none, order={order}, page='{page}': diffs={len(d)}", d[:5])
                    # 2 general host rules do not change report
                    base = get(f"base_{order}", page, REP)
                    d = diff(base, get(f"gen_{order}", page, REP))
                    print(f"[{label}] report gen vs base, order={order}, page='{page}': diffs={len(d)}", d[:8])
            print("console errors", label, errs)
            ctx.close()
        b.close()
run()
