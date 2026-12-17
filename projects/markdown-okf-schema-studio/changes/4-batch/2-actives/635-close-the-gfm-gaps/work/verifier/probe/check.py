import json, sys, pathlib
from playwright.sync_api import sync_playwright
here = pathlib.Path(sys.argv[1])
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1100, "height": 700}, device_scale_factor=1.5)
    pg.goto((here / "out" / "final.html").as_uri())
    main = pg.locator("#sphinx-myst-preview-content")
    res = pg.evaluate("""() => {
      const m = document.querySelector('#sphinx-myst-preview-content');
      const nine = ['title','textarea','style','xmp','iframe','noembed','noframes','script','plaintext'];
      const created = nine.filter(n => m.querySelector(n));
      const banned = ['object','embed'].filter(n => m.querySelector(n));
      const onerr = [...m.querySelectorAll('*')].filter(e => [...e.attributes].some(a => a.name.startsWith('on'))).length;
      const links = [...m.querySelectorAll('a')].map(a => [a.textContent, a.dataset.sphinxPreviewNavigation || a.getAttribute('href')]);
      const dels = [...m.querySelectorAll('del')].map(d => d.textContent);
      const text = m.textContent;
      const shown = nine.filter(n => text.includes('<' + n));
      return {created, banned, onerr, links, dels, shown, mixed: text.includes('<ScRiPt>Z</ScRiPt>'), strayText: [...m.querySelectorAll('p')].map(p=>p.textContent).filter(t=>/Mismatch|Still removed/.test(t))};
    }""")
    print(json.dumps(res, indent=1))
    main.screenshot(path=str(here / "gfm-probe-rendering.png"))
    b.close()
