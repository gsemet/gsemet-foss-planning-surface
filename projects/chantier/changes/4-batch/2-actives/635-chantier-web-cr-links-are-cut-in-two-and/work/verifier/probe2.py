import sys, importlib.util, tempfile, shutil, json
from pathlib import Path
checkout = Path(sys.argv[1]).resolve()
spec = importlib.util.spec_from_file_location("ds", checkout / "scripts" / "docs_screenshots.py")
ds = importlib.util.module_from_spec(spec); spec.loader.exec_module(ds)
ds.Cfg.root = checkout; ds.Cfg.demo = checkout / "docs" / "demo"
from playwright.sync_api import sync_playwright
work = Path(tempfile.mkdtemp(prefix="v635b-")); proc=None
try:
    surface = ds.make_surface(work); home = work/"home"; home.mkdir()
    proc, url = ds.start_board(surface, home)
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        for size in ("pc","phone"):
            ctx = b.new_context(viewport=ds.SIZES[size], locale="en-US", timezone_id="UTC", color_scheme="light")
            ctx.clock.set_fixed_time("2026-06-18T10:30:00Z")
            page = ctx.new_page()
            ds.goto(page, url, "home", "shop-api")
            print(size, "HOME B CR-142 parents:", page.evaluate("""() => { const o=[]; for (const b of document.querySelectorAll('b')) if (/^CR-14[2349]$/.test(b.textContent)) o.push(b.parentElement.tagName+'.'+b.parentElement.className+' > '+b.parentElement.parentElement.className+' ws='+getComputedStyle(b).whiteSpace); return o; }"""))
            ds.goto(page, url, "batch&t=kanban", "shop-api")
            page.locator('[data-key="node-open-c:CR-145"], [data-key^="open-c:CR-145"]').first.click()
            page.wait_for_selector('[data-key^="file-"]'); ds.settle(page)
            print(size, "PANEL links:", page.evaluate("""() => [...document.querySelectorAll('a')].map(a=>[a.className,a.textContent.trim().slice(0,25),getComputedStyle(a).color,getComputedStyle(a).backgroundColor])"""))
            print(size, "PANEL numbers:", page.evaluate("""() => [...document.querySelectorAll('.nw')].map(a=>a.textContent)"""))
            ds.goto(page, url, "home", "*")
            print(size, "OVERVIEW prlink:", page.evaluate("""() => [...document.querySelectorAll('.prlink')].map(a=>[a.textContent.trim(),getComputedStyle(a).color])"""))
            # copy + search
            ds.goto(page, url, "inbox", "shop-api")
            print(size, "copy text of first .nw:", page.evaluate("""() => { const e=document.querySelector('.nw'); if(!e) return null; const r=document.createRange(); r.selectNodeContents(e.parentElement); return [e.textContent, e.parentElement.innerText.slice(0,60)]; }"""))
            ctx.close()
        b.close()
finally:
    if proc: ds.stop(proc)
    shutil.rmtree(work, ignore_errors=True)
