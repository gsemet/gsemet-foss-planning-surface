ORACLE = """() => [...document.querySelectorAll('.bkanban .column-body')].map(b => {
  const ov = b.scrollHeight - b.clientHeight > 1;
  const wantTop = ov && b.scrollTop > 1, wantEnd = ov && b.scrollTop + b.clientHeight < b.scrollHeight - 1;
  const gotTop = getComputedStyle(b, '::before').opacity === '1', gotEnd = getComputedStyle(b, '::after').opacity === '1';
  return {ok: wantTop === gotTop && wantEnd === gotEnd, shade: b.dataset.shade, top: Math.round(b.scrollTop*100)/100, h: b.clientHeight, len: b.scrollHeight, gotTop, gotEnd}; })"""

def orc(label):
    r = page.evaluate(ORACLE)
    print(("OK  " if all(x["ok"] for x in r) else "FAIL"), label, json.dumps(r))

def idx_mid(i=1):
    return page.evaluate(f"() => {{ const b=document.querySelectorAll('.bkanban .column-body')[{i}]; return (b.scrollHeight-b.clientHeight)/2 }}")

print("== 1")
orc("initial top")
scroll(page, 1, idx_mid()); orc("col2 middle")
scroll(page, 1, "end"); orc("col2 end")
mx = page.evaluate("() => { const b=document.querySelectorAll('.bkanban .column-body')[1]; return b.scrollHeight-b.clientHeight }")
scroll(page, 1, mx - 1); orc("col2 1px from end (expect no end shadow)")
scroll(page, 1, mx - 2); orc("col2 2px from end (expect end shadow)")
scroll(page, 1, 1); orc("col2 1px from top (expect no top shadow)")
scroll(page, 1, 2); orc("col2 2px from top (expect top shadow)")
scroll(page, 1, 0); orc("col2 top")
print("== 2")
page.set_viewport_size({"width": 1400, "height": 3000}); page.wait_for_timeout(500); orc("taller 3000")
page.set_viewport_size({"width": 1400, "height": 860}); page.wait_for_timeout(500); orc("back 860, no scroll")
page.set_viewport_size({"width": 1400, "height": 500}); page.wait_for_timeout(500); orc("shorter 500")
page.set_viewport_size({"width": 1400, "height": 860}); page.wait_for_timeout(500)
print("== 3 narrow page + PR panel")
page.set_viewport_size({"width": 700, "height": 860}); page.wait_for_timeout(500); orc("700 wide closed")
print(page.evaluate("() => !!document.querySelector('.prpanel')"))
for n in range(2):
    page.click(".prtoggle"); page.wait_for_timeout(500); orc(f"700 wide panel toggled #{n+1}")
    print("   panel open:", page.evaluate("() => document.querySelector('.prpanel').classList.contains('open')"), json.dumps([ (x['h']) for x in page.evaluate(ORACLE)]))
page.set_viewport_size({"width": 1400, "height": 860}); page.wait_for_timeout(500)
print("== 4 zoom / compact")
def zoom(d, n):
    for _ in range(n):
        if page.locator(f'[data-zoom="{d}"]').is_enabled(): page.click(f'[data-zoom="{d}"]'); page.wait_for_timeout(250)
for _ in range(1):
    zoom("out", 6); print("zoom pref", page.evaluate("() => document.querySelector('.bkanban .board').style.getPropertyValue('--kz')")); orc("zoom 50% top")
    scroll(page, 1, "end"); orc("zoom 50% end"); scroll(page, 1, 0)
    zoom("in", 12); print("zoom pref", page.evaluate("() => document.querySelector('.bkanban .board').style.getPropertyValue('--kz')")); orc("zoom 150% top")
    scroll(page, 1, idx_mid()); orc("zoom 150% mid")
    scroll(page, 1, "end"); orc("zoom 150% end (fractional?)")
    print("   end scrollTop frac:", page.evaluate("() => { const b=document.querySelectorAll('.bkanban .column-body')[1]; return [b.scrollTop, b.scrollHeight-b.clientHeight] }"))
    scroll(page, 1, 0)
    page.click("[data-compact]"); page.wait_for_timeout(400); orc("compact on @150")
    scroll(page, 1, "end"); orc("compact on end"); scroll(page, 1, 0)
    page.click("[data-compact]"); page.wait_for_timeout(400); orc("compact off @150")
    zoom("out", 12); orc("zoom 50% again"); 
    page.click("[data-compact]"); page.wait_for_timeout(400); orc("compact on @50"); page.click("[data-compact]"); page.wait_for_timeout(400); orc("compact off @50")
    zoom("in", 6); orc("zoom ~100%")
print("== 5 live update")
scroll(page, 1, idx_mid()); before = st(page)[1]; orc("before update")
page.evaluate("() => { document.querySelectorAll('.bkanban .column-body')[1].__mark = 1; }")
bj = surface / "projects/shop-api/changes/4-batch/batch.json"
orig = bj.read_text(encoding="utf-8")
data = json.loads(orig)
for c in data["crs"]:
    if c["id"] == "CR-149":
        c["round"] = 2
        c["title"] = "Change Specification: Fix: stock goes negative after a cancelled order " + "and a very long added tail to make this card taller than before " * 3
extra = dict(next(c for c in data["crs"] if c["id"] == "CR-149")); extra["id"] = "CR-150"; extra["order"] = 10
import shutil as sh
card = surface / "projects/shop-api/changes/4-batch/2-actives"
sh.copytree(card / "149-negative-stock-fix", card / "150-live-added-card"); extra["path"] = "4-batch/2-actives/150-live-added-card"
data["crs"].append(extra)
bj.write_text(json.dumps(data, indent=2), encoding="utf-8")
page.wait_for_timeout(8000)
after = st(page)
print("   body replaced (redraw):", page.evaluate("() => !document.querySelectorAll('.bkanban .column-body')[1].__mark"))
print("   cards before/after:", before["cards"], after[1]["cards"], "len", before["len"], after[1]["len"], "top before/after", before["top"], after[1]["top"])
orc("after live add+resize")
bj.write_text(orig, encoding="utf-8"); sh.rmtree(card / "150-live-added-card"); page.wait_for_timeout(8000)
print("   cards after revert:", st(page)[1]["cards"]); orc("after revert")
print("== 8 scroll length with/without shade")
scroll(page, 1, idx_mid())
r = page.evaluate("""() => { const b=document.querySelectorAll('.bkanban .column-body')[1];
 const a={len:b.scrollHeight,h:b.clientHeight,tops:[...b.children].map(c=>Math.round(c.getBoundingClientRect().top-b.getBoundingClientRect().top))};
 const s=b.dataset.shade; delete b.dataset.shade; b.removeAttribute('data-shade');
 const c={len:b.scrollHeight,h:b.clientHeight,tops:[...b.children].map(c=>Math.round(c.getBoundingClientRect().top-b.getBoundingClientRect().top))};
 b.dataset.shade=s; return {a,c, same: JSON.stringify(a)===JSON.stringify(c)}; }""")
print(json.dumps(r))
print("== 6 click/wheel/scrollbar under shadow, background drag")
scroll(page, 1, idx_mid())
pt = page.evaluate("""() => { const b=document.querySelectorAll('.bkanban .column-body')[1]; const r=b.getBoundingClientRect();
  return {x: r.left + b.clientWidth/2, yb: r.top + b.clientHeight - 6, yt: r.top + 6, right: r.left + b.clientWidth + 6, bottom: r.top+b.clientHeight}; }""")
print(pt, "element at bottom band:", page.evaluate("([x,y]) => { const e=document.elementFromPoint(x,y); return e.className + ' / ' + (e.closest('.card')?.dataset.open) }", [pt['x'], pt['yb']]))
page.mouse.move(pt['x'], pt['yb']); t0 = st(page)[1]['top']; page.mouse.wheel(0, 120); page.wait_for_timeout(500)
print("wheel over bottom shadow: top", t0, "->", st(page)[1]['top']); orc("after wheel")
page.mouse.move(pt['x'], pt['yt']); t0 = st(page)[1]['top']; page.mouse.wheel(0, -120); page.wait_for_timeout(500)
print("wheel over top shadow: top", t0, "->", st(page)[1]['top']); orc("after wheel up")
# scroll bar: click the track near the bottom (below the thumb)
bar = page.evaluate("() => { const b=document.querySelectorAll('.bkanban .column-body')[1]; return b.offsetWidth - b.clientWidth }")
print("scrollbar width", bar)
if bar:
    t0 = st(page)[1]['top']; page.mouse.click(pt['right'], pt['bottom'] - 20); page.wait_for_timeout(500)
    print("scroll bar track click near bottom: top", t0, "->", st(page)[1]['top']); orc("after bar click")
page.keyboard.press("Escape")
# click on a card lying under the bottom band
scroll(page, 1, idx_mid())
card_y = page.evaluate("""() => { const b=document.querySelectorAll('.bkanban .column-body')[1]; const br=b.getBoundingClientRect();
  const cs=[...b.querySelectorAll('.card')].map(c=>({o:c.dataset.open, r:c.getBoundingClientRect()}));
  const band = br.top + b.clientHeight - 16; const c = cs.find(c => c.r.top < band + 4 && c.r.bottom > band + 8) ; return c ? {o:c.o, x:c.r.left + c.r.width/2, y: br.top + b.clientHeight - 8} : null }""")
print("card under band:", card_y)
if card_y:
    page.mouse.click(card_y['x'], card_y['y']); page.wait_for_timeout(800)
    print("panel after click:", page.evaluate("() => [document.querySelector('.panel, [data-key=panel], aside.panel')?.className, document.body.innerText.includes('03-change-spec') ]"))
    page.screenshot(path=str(Path(__file__).parent / "evidence" / "click-panel-after.png")) if False else None
    page.keyboard.press("Escape"); page.wait_for_timeout(300)
print("== bg drag at 150%")
zoom("in", 8); page.wait_for_timeout(400)
bx = page.evaluate("() => { const b=document.querySelector('.bkanban .board'); const r=b.getBoundingClientRect(); const cols=[...b.querySelectorAll('.column')]; const last=cols[cols.length-1].getBoundingClientRect(); const gap=cols[0].getBoundingClientRect(); return {sl:b.scrollLeft, max:b.scrollWidth-b.clientWidth, y:r.top+4, x: r.left+ (cols[0].getBoundingClientRect().right + cols[1].getBoundingClientRect().left)/2 - r.left, el: document.elementFromPoint((cols[0].getBoundingClientRect().right + cols[1].getBoundingClientRect().left)/2, r.top+4)?.className } }")
print(bx)
page.mouse.move(bx['x'], bx['y']); page.mouse.down(); page.mouse.move(bx['x']-150, bx['y'], steps=10); page.mouse.up(); page.wait_for_timeout(400)
print("scrollLeft", bx['sl'], "->", page.evaluate("() => document.querySelector('.bkanban .board').scrollLeft")); orc("after bg drag")
print("== 10 tab switch")
tabs = page.evaluate("() => [...document.querySelectorAll('[data-tab], [role=tab], .tabs button, .tab')].map(e=>e.outerHTML.slice(0,100))")
print(tabs[:8])
print("== 4b every zoom step, end position")
zoom("out", 12)
for k in range(12):
    scroll(page, 1, "end")
    kz = page.evaluate("() => document.querySelector('.bkanban .board').style.getPropertyValue('--kz')")
    r = page.evaluate("() => { const b=document.querySelectorAll('.bkanban .column-body')[1]; return [b.scrollTop, b.scrollHeight-b.clientHeight, b.dataset.shade] }")
    orc(f"zoom {kz} at end {r}")
    zoom("in", 1)
