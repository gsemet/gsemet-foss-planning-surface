ORACLE = """() => [...document.querySelectorAll('.bkanban .column-body')].map(b => {
  const ov = b.scrollHeight - b.clientHeight > 1;
  const wantTop = ov && b.scrollTop > 1, wantEnd = ov && b.scrollTop + b.clientHeight < b.scrollHeight - 1;
  const gotTop = getComputedStyle(b, '::before').opacity === '1', gotEnd = getComputedStyle(b, '::after').opacity === '1';
  return {ok: wantTop === gotTop && wantEnd === gotEnd, shade: b.dataset.shade, top: Math.round(b.scrollTop*100)/100, h: b.clientHeight, len: b.scrollHeight, gotTop, gotEnd}; })"""
def orc(label, pg):
    r = pg.evaluate(ORACLE)
    print(("OK  " if all(x["ok"] for x in r) else "FAIL"), label, json.dumps(r))
print("== 10 tab switch")
errors.clear()
scroll(page, 1, 200); orc("kanban scrolled 200", page)
for t in ("graph", "timeline", "gantt", "cards", "kanban"):
    page.click(f"#tab-{t}"); page.wait_for_timeout(700)
print("back on kanban: panel selected", page.evaluate("() => document.querySelector('#tab-kanban').getAttribute('aria-selected')"))
orc("kanban after tabs (top)", page)
scroll(page, 1, 300); orc("scrolled 300 after return", page)
scroll(page, 1, "end"); orc("end after return", page)
page.set_viewport_size({"width": 1400, "height": 3000}); page.wait_for_timeout(500); orc("tall after return", page)
page.set_viewport_size({"width": 1400, "height": 860}); page.wait_for_timeout(500)
print("errors after tab switches:", errors)
print("== 9 Triage")
ds.goto(page, url, "triage", "shop-api"); page.wait_for_timeout(800)
for h in (860, 450):
    page.set_viewport_size({"width": 1400, "height": h}); page.wait_for_timeout(500)
    print(h, json.dumps(page.evaluate("""() => [...document.querySelectorAll('.column-body')].map(b => ({shade: b.dataset.shade ?? null, ov: b.scrollHeight>b.clientHeight, len:b.scrollHeight, h:b.clientHeight, before: getComputedStyle(b,'::before').content, after: getComputedStyle(b,'::after').content}))""")))
print("== 7 phone 375x812 touch")
ctx2, p2 = new_page(pw, browser, url, size="phone", errors=errors, touch=True)
kanban(p2, url)
p2.locator(".vframe").evaluate("el => el.scrollIntoView({block: 'start'})"); p2.wait_for_timeout(400)
orc("phone initial", p2)
p2.evaluate("() => { const b=document.querySelectorAll('.bkanban .column-body')[1]; const bd=document.querySelector('.bkanban .board'); const c=b.closest('.column'); bd.scrollLeft = c.offsetLeft - 10; }"); p2.wait_for_timeout(400)
box = p2.evaluate("() => { const b=document.querySelectorAll('.bkanban .column-body')[1]; const r=b.getBoundingClientRect(); return {x:r.left+Math.min(b.clientWidth/2, 150), y:r.top, h:b.clientHeight, len:b.scrollHeight, w: innerWidth, hh: innerHeight, bottom: r.bottom} }")
print(box)
cdp = ctx2.new_cdp_session(p2)
def swipe(dy):
    x = box["x"]; y0 = min(box["y"] + box["h"]/2, box["hh"]-120)
    cdp.send("Input.dispatchTouchEvent", {"type": "touchStart", "touchPoints": [{"x": x, "y": y0}]})
    n = 12
    for k in range(1, n+1):
        cdp.send("Input.dispatchTouchEvent", {"type": "touchMove", "touchPoints": [{"x": x, "y": y0 + dy*k/n}]})
        p2.wait_for_timeout(16)
    cdp.send("Input.dispatchTouchEvent", {"type": "touchEnd", "touchPoints": []})
    p2.wait_for_timeout(900)
for i in range(1, 6):
    swipe(-120)
    r = p2.evaluate("() => { const b=document.querySelectorAll('.bkanban .column-body')[1]; return [b.scrollTop, b.scrollHeight-b.clientHeight] }")
    print("   winY", p2.evaluate("() => scrollY")); orc(f"phone swipe up #{i} top/max={r}", p2)
for i in range(1, 3):
    swipe(250)
    r = p2.evaluate("() => { const b=document.querySelectorAll('.bkanban .column-body')[1]; return [b.scrollTop, b.scrollHeight-b.clientHeight] }")
    orc(f"phone swipe down big #{i} top/max={r}", p2)
print("errors:", errors)
