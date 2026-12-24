"""C1: do `#limits` and `#timing` open the page at their section? Load by load."""

import re

from lib import ORIGIN, Board

MEASURE = """() => ({
  hash: location.hash,
  query: location.search.replace(/k=[^&]*/, 'k=<key>'),
  view: innerHeight,
  settingsTop: Math.round(document.getElementById('cfg-settings').getBoundingClientRect().top),
  waitingTop: Math.round(document.getElementById('cfg-waiting').getBoundingClientRect().top),
})"""


def show(label, page):
    page.wait_for_selector("#cfg-settings")
    page.wait_for_timeout(1500)
    print(label, page.evaluate(MEASURE))


for width, height, phone in ((1400, 900, False), (375, 800, True)):
    b = Board(width, height, phone)
    print(f"--- {width}x{height}")
    for h in ("#limits", "#timing"):
        b.open(hash_=h)
        show(f"first load, key in the address, {h}:", b.page)
        b.page.goto("about:blank")
        b.page.goto(f"{ORIGIN}/?p=shop-api&v=config{h}")
        show(f"later load, the page's own address, {h}:", b.page)
        b.page.reload()
        show("reload of that page:", b.page)
    b.page.evaluate("() => { location.hash = '#limits' }")
    show("hash typed on the open page, #limits:", b.page)
    print("page errors:", b.errors)
    b.close()
