"""CR-704: after a swipe out and back, does a vertical drag move the columns sideways (head and base)."""

import importlib.util
import json
from pathlib import Path

spec = importlib.util.spec_from_file_location("sw", Path(__file__).with_name("p_swipe.py"))
sw = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sw)
spec = importlib.util.spec_from_file_location("sw2", Path(__file__).with_name("p_swipe2.py"))
sw2 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sw2)


def probe(r):
    say = lambda k, v: print(json.dumps({k: v}), flush=True)
    for name, seq in (("out-back", (-340, 340)), ("right-only", (-170,)), ("twice", (-170, 80)),
                      ("out-back-small", (-170, 250)), ("out-back-recentre", (-340, 340))):
        ctx = r.context(375, 812)
        page = ctx.new_page()
        r.open(page)
        cdp = ctx.new_cdp_session(page)
        for dx in seq:
            sw.drag(page, cdp, 300 if dx < 0 else 60, 480, dx, 0)
        states = [page.evaluate(sw2.S)]
        for dy in (200, -200, 200):
            sw.drag(page, cdp, 190, 480, 0, dy)
            states.append(page.evaluate(sw2.S))
        if name == "out-back-recentre":
            page.locator("[data-recentre]").first.click()
            page.wait_for_timeout(1000)
            states.append(page.evaluate(sw2.S))
        say(name, [(s["left"], s["top"], s["dots"]) for s in states])
        ctx.close()
