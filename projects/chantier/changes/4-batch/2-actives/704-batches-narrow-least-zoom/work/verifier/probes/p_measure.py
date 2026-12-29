"""C1, C3, C5-C8: what the page draws on opening and at each step, at several windows."""

import json

SIZES = [(320, 700), (344, 800), (360, 800), (375, 812), (500, 800), (700, 900), (760, 500),
         (780, 900), (800, 900), (1024, 800)]


def short(m, full=False):
    heads = m.pop("heads")
    m["headLines"] = sorted({tuple(h["lines"]) for h in heads})
    m["mark"] = sorted({(h["markSize"], h["markBeforeName"], h["nameOneLine"], h["ellipsis"], h["factsH"]) for h in heads})
    m["figs"] = [(h.get("fig"), h.get("figWhole"), h.get("word")) for h in heads]
    m["namesCut"] = [h["project"] for h in heads if h["nameCut"]]
    m["titleHolds"] = all(h["project"] in (h["title"] or "") for h in heads)
    m["headOtherCut"] = [(h["project"], h["otherCut"]) for h in heads if h["otherCut"]]
    m["bad"] = {k: (v[:6] + ([f"+{len(v) - 6}"] if len(v) > 6 else [])) for k, v in m["bad"].items() if v}
    return m


def probe(r):
    for lang in ("en", "fr"):
        for w, h in SIZES if lang == "en" else [(320, 700), (375, 812), (700, 900)]:
            ctx = r.context(w, h, lang=lang)
            page = ctx.new_page()
            r.open(page, lang=lang)
            step = 0
            while True:
                print(json.dumps({"lang": lang, "win": f"{w}x{h}", "step": step, **short(r.m(page))}))
                plus = page.locator('[data-zoom="in"]')
                if not plus.count() or plus.first.is_disabled() or step > 5:
                    break
                plus.first.click()
                page.wait_for_timeout(600)
                step += 1
            # and back down: each press changes the number of columns
            seen = [r.m(page)["inView"]]
            minus = page.locator('[data-zoom="out"]')
            while minus.count() and not minus.first.is_disabled() and len(seen) < 8:
                minus.first.click()
                page.wait_for_timeout(600)
                seen.append(r.m(page)["inView"])
            m = r.m(page)
            print(json.dumps({"lang": lang, "win": f"{w}x{h}", "down": seen, "z": m["z"], "stored": m["stored"]}))
            ctx.close()
