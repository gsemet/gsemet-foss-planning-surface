"""CR-704 C8: Recentre after the user's own vertical scroll, and following through a live update, at every step."""

import importlib.util
import json
from pathlib import Path


def load(name):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


sw, beh = load("p_swipe"), load("p_behaviour")


def probe(r):
    say = lambda k, v: print(json.dumps({k: v}), flush=True)
    keys = ("inView", "w", "follow", "off", "under", "cut", "top")
    wave = 0
    for size in ((375, 812), (700, 900)):
        ctx = r.context(*size)
        page = ctx.new_page()
        r.open(page)
        cdp = ctx.new_cdp_session(page)
        for step in range(5):
            for dy in (230, -520, 60):
                sw.drag(page, cdp, 190, 480, 0, dy)
                moved = page.evaluate(beh.STATE)
                button = page.locator("[data-recentre]").first
                shown = button.is_visible()
                if shown:
                    button.click()
                    page.wait_for_timeout(800)
                s = page.evaluate(beh.STATE)
                say(f"{size[0]} step{step} dy={dy} recentre", {"movedFollow": moved["follow"], "movedUnder": len(moved["under"]), "button": shown, **{k: s[k] for k in keys}})
            before = page.evaluate(beh.STATE)
            wave += 1
            beh.mutate(r, "shop-api", beh.grow("shop-api", 500 + 10 * wave, 2, "An item added while the page follows, with a long enough title"))
            page.wait_for_function("n => document.querySelectorAll('.batches .gbox .node').length > n", arg=before["nodes"], timeout=30000)
            page.wait_for_timeout(1500)
            s = page.evaluate(beh.STATE)
            say(f"{size[0]} step{step} live update", {k: s[k] for k in keys})
            plus = page.locator('[data-zoom="in"]')
            if plus.is_disabled():
                break
            plus.click()
            page.wait_for_timeout(800)
            s = page.evaluate(beh.STATE)
            say(f"{size[0]} after plus", {k: s[k] for k in keys})
        ctx.close()
