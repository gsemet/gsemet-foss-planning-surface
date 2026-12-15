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
        ctx = b.new_context(viewport=ds.SIZES["pc"], locale="en-US", timezone_id="UTC", color_scheme="light")
        page = ctx.new_page()
        ds.goto(page, url, "home", "shop-api")
        print("SYNTH", page.evaluate("""() => {
          const mk=(tag,cls)=>{const e=document.createElement(tag); e.className=cls; if(tag==='a')e.href='#'; e.textContent='x'; document.body.appendChild(e); const s=getComputedStyle(e); return [tag+'.'+cls,s.color,s.backgroundColor];};
          const L=(c)=>{const v=c.match(/[\\d.]+/g).slice(0,3).map(Number).map(x=>{x/=255;return x<=.03928?x/12.92:((x+.055)/1.055)**2.4});return .2126*v[0]+.7152*v[1]+.0722*v[2]};
          const rows=[mk('a','lbl'),mk('span','lbl'),mk('a','btn'),mk('button','btn'),mk('a','btn primary'),mk('a','')];
          return rows.map(r=>{const bg=r[2]==='rgba(0, 0, 0, 0)'?'rgb(255, 255, 255)':r[2]; const l1=L(r[1]),l2=L(bg); return r.concat([((Math.max(l1,l2)+.05)/(Math.min(l1,l2)+.05)).toFixed(2)])});
        }"""))
        ctx.close()
        b.close()
finally:
    if proc: ds.stop(proc)
    shutil.rmtree(work, ignore_errors=True)
