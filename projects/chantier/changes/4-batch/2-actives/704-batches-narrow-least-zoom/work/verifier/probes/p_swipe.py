"""CR-704 C4: does a real touch swipe move the box, and does it rest on whole columns."""

import json

S = """() => { const b = document.querySelector('.batches .gbox'), R = (e) => e.getBoundingClientRect(), r = R(b);
 const inV = [...b.querySelectorAll('.bcol')].filter((c) => R(c).right > r.left + 1 && R(c).left < r.right - 1);
 return { left: Math.round(b.scrollLeft), top: Math.round(b.scrollTop), first: inV[0]?.dataset.col.slice(0, 9), inView: inV.length,
  cut: inV.filter((c) => R(c).left < r.left - 1 || R(c).right > r.right + 1).length,
  dots: [...document.querySelectorAll('.gdots i')].map((d) => d.classList.contains('on') ? 1 : 0).join(''),
  box: [Math.round(r.left), Math.round(r.top), Math.round(r.width), Math.round(r.height)], follow: document.querySelector('[data-recentre]')?.dataset.on,
  recentre: [...document.querySelectorAll('[data-recentre]')].map((e) => e.className + ':' + (e.offsetParent !== null) + ':' + e.disabled) }; }"""


def drag(page, cdp, x, y, dx, dy, steps=12):
    cdp.send("Input.dispatchTouchEvent", {"type": "touchStart", "touchPoints": [{"x": x, "y": y}]})
    for i in range(1, steps + 1):
        cdp.send("Input.dispatchTouchEvent", {"type": "touchMove", "touchPoints": [{"x": x + dx * i / steps, "y": y + dy * i / steps}]})
        page.wait_for_timeout(16)
    cdp.send("Input.dispatchTouchEvent", {"type": "touchEnd", "touchPoints": []})
    page.wait_for_timeout(1400)


def probe(r):
    ctx = r.context(375, 812)
    page = ctx.new_page()
    r.open(page)
    cdp = ctx.new_cdp_session(page)
    print(json.dumps({"open": page.evaluate(S)}))
    for dx, dy, y in ((-170, 0, 480), (-60, 0, 480), (-300, 0, 560), (250, 0, 400), (80, 0, 600), (0, 250, 480), (-200, 0, 480), (-340, 0, 650), (340, 0, 650)):
        x = 300 if dx < 0 else 60 if dx > 0 else 190
        drag(page, cdp, x, y, dx, dy)
        print(json.dumps({f"drag dx={dx} dy={dy} y={y}": {k: v for k, v in page.evaluate(S).items() if k not in ("box", "recentre")}}))
    page.screenshot(path=str(r.out / "after-swipes.png"), animations="disabled", caret="hide")
    cdp.send("Input.synthesizeScrollGesture", {"x": 250, "y": 500, "xDistance": -200, "yDistance": 0, "gestureSourceType": "touch"})
    page.wait_for_timeout(1500)
    print(json.dumps({"gesture left": page.evaluate(S)}))
