"""CR-704 C4: whole columns after swipes; does a vertical-only drag move the columns sideways."""

import importlib.util
import json
from pathlib import Path

spec = importlib.util.spec_from_file_location("sw", Path(__file__).with_name("p_swipe.py"))
sw = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sw)

S = """() => { const b = document.querySelector('.batches .gbox'), R = (e) => e.getBoundingClientRect(), r = R(b);
 const L = r.left + b.clientLeft, Rr = L + b.clientWidth;
 const inV = [...b.querySelectorAll('.bcol')].filter((c) => R(c).right > L + 1 && R(c).left < Rr - 1);
 return { left: Math.round(b.scrollLeft), top: Math.round(b.scrollTop), first: inV[0]?.dataset.col.slice(0, 9), inView: inV.length,
  cut: inV.filter((c) => R(c).left < L - 1 || R(c).right > Rr + 1).length,
  dots: [...document.querySelectorAll('.gdots i')].map((d) => d.classList.contains('on') ? 1 : 0).join('') }; }"""


def probe(r):
    def fresh():
        ctx = r.context(375, 812)
        page = ctx.new_page()
        r.open(page)
        return ctx, page, ctx.new_cdp_session(page)

    say = lambda k, v: print(json.dumps({k: v}), flush=True)
    for x in (60, 190, 310):
        for dy in (250, -250):
            ctx, page, cdp = fresh()
            a = page.evaluate(S)
            sw.drag(page, cdp, x, 480, 0, dy)
            say(f"fresh vertical x={x} dy={dy}", [a, page.evaluate(S)])
            ctx.close()
    ctx, page, cdp = fresh()
    for dx in (-170, -60, -300, 250, 80, -200, -340, 340):
        sw.drag(page, cdp, 300 if dx < 0 else 60, 480, dx, 0)
        say(f"swipe dx={dx}", page.evaluate(S))
    for x in (190, 60):
        sw.drag(page, cdp, x, 480, 0, 200)
        say(f"then vertical x={x}", page.evaluate(S))
        sw.drag(page, cdp, x, 480, 0, -200)
        say(f"then vertical back x={x}", page.evaluate(S))
    sw.drag(page, cdp, 300, 480, -150, -90)
    say("diagonal", page.evaluate(S))
    ctx.close()
