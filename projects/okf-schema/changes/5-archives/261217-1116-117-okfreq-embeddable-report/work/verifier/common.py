from playwright.sync_api import sync_playwright
EXE = r"C:\Users\gaeta\AppData\Local\ms-playwright\chromium-1259\chrome-win64\chrome.exe"
BASE = "http://127.0.0.1:18652/hosts/"
PAGES = ["", "Core/", "Core/StRS-CORE-001/", "Core/SwRS-CORE-001/"]
JS_SNAP = """(sel) => {
  const out = [];
  for (const el of document.querySelectorAll(sel)) {
    const cs = getComputedStyle(el); const o = {};
    for (const p of cs) o[p] = cs.getPropertyValue(p);
    out.push([el.tagName + '.' + (el.getAttribute('class')||''), o]);
  }
  return out;
}"""
def url(variant, page): return f"{BASE}{variant}/deep/dir/{page}index.html"
def browser(p): return p.chromium.launch(executable_path=EXE)
def snap(pg, sel):
    return pg.evaluate(JS_SNAP, sel)
def diff(a, b, skip=()):
    d = []
    if len(a) != len(b): return [("count", len(a), len(b))]
    for (ta, oa), (tb, ob) in zip(a, b):
        for k in set(oa) | set(ob):
            if k in skip: continue
            if oa.get(k) != ob.get(k): d.append((ta, k, oa.get(k), ob.get(k)))
    return d
