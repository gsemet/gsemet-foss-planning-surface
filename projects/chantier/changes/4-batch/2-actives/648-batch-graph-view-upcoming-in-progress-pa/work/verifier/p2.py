# /// script
# dependencies = ["playwright>=1.49"]
# ///
from vlib import *
def show(tag, me):
    print(tag, "delta=%.1f" % me["delta"], "scrollTop", me["scrollTop"], "/", me["max"], "following", me["following"], "recentre", me["recentreVisible"]["vis"], "shade", me["shade"], "spread", tops(me))
with sync_playwright() as pw:
    b = pw.chromium.launch()
    c = ctx(b); p = c.new_page()
    goto(p, "batches", "*"); p.wait_for_timeout(3000)
    show("load", m(p)); print(states(p))
    # B: state change while following (CR-147 queued -> working : coming -> progress)
    mutate("shop-api", "CR-147", status="working", path="4-batch/2-actives/147-admin-csv-export")
    p.wait_for_timeout(4000)
    print(states(p)); show("after change", m(p))
    # C: vertical wheel
    p.mouse.move(700, 500); p.mouse.wheel(0, 120); p.wait_for_timeout(600)
    me = m(p); show("after wheel", me); top1 = me["mid"]
    mutate("shop-api", "CR-148", status="working", path="4-batch/2-actives/148-localised-receipts")
    p.wait_for_timeout(4000)
    print(states(p)); me = m(p); show("after change while stopped", me); print("anchor screen mid before/after:", top1, me["mid"])
    p.click("[data-recentre]"); p.wait_for_timeout(500); show("after Recentre", m(p))
    # D: vertical drag from the background (right of the columns)
    p.mouse.move(1250, 500); p.mouse.down(); p.mouse.move(1250, 420, steps=8); p.mouse.up(); p.wait_for_timeout(500)
    show("after vdrag", m(p))
    p.click("[data-recentre]"); p.wait_for_timeout(500); show("after Recentre", m(p))
    p.screenshot(path=str(HERE/"p2.png"))
    b.close()
