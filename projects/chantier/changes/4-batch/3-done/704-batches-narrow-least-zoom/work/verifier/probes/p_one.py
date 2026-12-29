"""CR-704: what the Batches address draws on a surface with one project."""


def probe(r):
    ctx = r.context(375, 812)
    page = ctx.new_page()
    r.ds.Cfg.lang = "en"
    r.ds.goto(page, r.url, "batches", "*")
    page.wait_for_timeout(2500)
    print("ONE", page.evaluate("() => [location.search, document.querySelectorAll('.batches .bcol').length, document.querySelector('.main')?.innerText.slice(0, 200).replace(/\\n/g, ' | ')]"), flush=True)
    ctx.close()
