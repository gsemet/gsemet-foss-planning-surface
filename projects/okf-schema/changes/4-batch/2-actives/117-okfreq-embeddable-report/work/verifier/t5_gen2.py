from common import *
from collections import Counter
REP = ".okfreq-report, .okfreq-report *"
GEOM = {"height","width","block-size","inline-size","perspective-origin","transform-origin","grid-template-rows","grid-template-columns","min-height","min-width"}
with sync_playwright() as p:
    b = browser(p)
    for vw in (1200, 500):
        pg = b.new_context(viewport={"width": vw, "height": 900}).new_page()
        def get(v, page): pg.goto(url(v, page)); return snap(pg, REP)
        for page in PAGES:
            for order in ("after","before"):
                base = get(f"base_{order}", page)
                d = diff(base, get(f"gen_{order}", page))
                nong = [x for x in d if x[1] not in GEOM]
                print(vw, page, order, "total", len(d), "non-geometry", len(nong), Counter(x[1] for x in nong).most_common(8), nong[:3])
    b.close()
