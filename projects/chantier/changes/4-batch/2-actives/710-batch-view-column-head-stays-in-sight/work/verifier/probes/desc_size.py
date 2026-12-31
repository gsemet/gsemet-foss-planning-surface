# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright>=1.49"]
# ///
"""The legend tip's height against the window's, at 900x400."""
import sys
from playwright.sync_api import sync_playwright
sys.path.insert(0, __file__.rsplit("\\", 1)[0])
from lib import *  # noqa

with sync_playwright() as pw:
    br = pw.chromium.launch()
    with page_of(br, "900low", "a") as page:
        open_tab(page, "graph", "a")
        page.evaluate("document.querySelector('.main').scrollTop = 0; document.querySelector('[aria-describedby=lgtip]').focus()")
        page.wait_for_timeout(700)
        print(page.evaluate("(() => { const t = document.getElementById('lgtip'); return { window: innerHeight, tip: Math.round(t.getBoundingClientRect().height), content: t.scrollHeight, client: t.clientHeight, top: Math.round(t.getBoundingClientRect().top), barTop: Math.round(document.querySelector('.bnav').getBoundingClientRect().top) }; })()"))
    br.close()
