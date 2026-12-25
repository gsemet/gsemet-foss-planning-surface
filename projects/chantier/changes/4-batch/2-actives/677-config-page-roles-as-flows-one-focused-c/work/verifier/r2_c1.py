"""Second pass, C1: is `#timing` at the page's end when "Waiting" is not at the top; does it go up on
a low window; do the jump links, a move away and the zoom of another view keep working."""

from lib import ORIGIN, Board

MEASURE = """() => ({
  hash: location.hash,
  query: location.search.replace(/k=[^&]*/, 'k=<key>'),
  view: innerHeight,
  scroller: (() => { let e = document.getElementById('cfg-waiting'); while (e && !(/(auto|scroll)/.test(getComputedStyle(e).overflowY) && e.scrollHeight > e.clientHeight)) e = e.parentElement; return e ? [Math.round(e.scrollTop), e.scrollHeight - e.clientHeight] : null; })(),

  settingsTop: Math.round(document.getElementById('cfg-settings')?.getBoundingClientRect().top ?? -1),
  waitingTop: Math.round(document.getElementById('cfg-waiting')?.getBoundingClientRect().top ?? -1),
})"""


def load(b, hash_):
    b.open(hash_="&transport=http")
    b.page.goto("about:blank")
    b.page.goto(f"{ORIGIN}/?p=shop-api&v=config{hash_}")
    b.page.wait_for_selector("#cfg-settings")
    b.page.wait_for_timeout(1500)


for width, height, phone in ((1400, 900, False), (1400, 500, False), (375, 800, True), (375, 500, True)):
    b = Board(width, height, phone)
    print(f"--- {width}x{height}")
    for h in ("", "#limits", "#timing"):
        load(b, h)
        print(repr(h), b.page.evaluate(MEASURE))
    print("page errors:", b.errors)
    b.close()

b = Board()
print("--- jump links, a move away and back")
load(b, "#timing")
for word in ("team", "settings"):
    b.page.click(f'[data-jump="{word}"]')
    b.page.wait_for_timeout(600)
    print(word, b.page.evaluate(MEASURE))
b.page.goto(f"{ORIGIN}/?p=shop-api&v=batch&t=gantt#limits")
b.page.wait_for_timeout(2000)
print("another view with a fragment:", b.page.evaluate("() => location.search + location.hash"))
b.page.get_by_role("link", name="Home").or_(b.page.get_by_role("button", name="Home")).first.click()
b.page.wait_for_timeout(800)
print("after a move (push):", b.page.evaluate("() => location.search + location.hash"))
print("page errors:", b.errors)
b.close()
