from common import *
with sync_playwright() as p:
    b=browser(p)
    for order in ("before","after"):
      for page in ("","Core/StRS-CORE-001/"):
        pg=b.new_context(viewport={"width":1200,"height":900}).new_page(); pg.goto(url(f"gen_{order}",page)); pg.wait_for_load_state("load")
        # non-font-family report diffs vs base
        base=snap(pg,".okfreq-report, .okfreq-report *")
        pg.goto(url(f"base_{order}",page)); pg.wait_for_load_state("load"); b0=snap(pg,".okfreq-report, .okfreq-report *")
        print(order,page,"gen vs base diffs not font-family:",[d for d in diff(b0,base) if d[1]!="font-family"][:3])
        pg.goto(url(f"tok_{order}",page)); pg.wait_for_load_state("load")
        print(order,page,"tok pre bg:",pg.evaluate("[...document.querySelectorAll('.okfreq-report pre')].map(e=>getComputedStyle(e).backgroundColor)"),"inline code bg:",pg.evaluate("[...document.querySelectorAll('.okfreq-report :not(pre)>code')].slice(0,2).map(e=>getComputedStyle(e).backgroundColor)"))
    b.close()
