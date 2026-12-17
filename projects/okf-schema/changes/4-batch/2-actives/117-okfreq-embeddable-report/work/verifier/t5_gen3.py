from common import *
import sys
GEOM = {"height","width","block-size","inline-size","perspective-origin","transform-origin","grid-template-rows","grid-template-columns","min-height","min-width"}
with sync_playwright() as p:
    b = browser(p)
    pg = b.new_context(viewport={"width": 1200, "height": 900}).new_page()
    def get(v, page): pg.goto(url(v, page)); return snap(pg, ".okfreq-report, .okfreq-report *")
    for page in ("", "Core/StRS-CORE-001/"):
        d = diff(get("base_after", page), get("gen_after", page))
        seen=set()
        for t,k,a,bb in d:
            if k in GEOM or (t,k) in seen: continue
            if k.startswith("padding-") and k not in ("padding-top",): continue
            seen.add((t,k)); print(page, t, k, "|", a[:70], "|", bb[:70])
    b.close()
