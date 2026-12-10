import sys, pathlib, json
sys.argv = ["x", sys.argv[1], sys.argv[2]]
V = pathlib.Path(__file__).resolve().parent
src = (V / "probe.py").read_text(encoding="utf-8").replace("\nmain()\n", "\n")
exec(compile(src.replace("__file__", repr(str(V / "probe.py"))), "probe", "exec"))
STATE = "({button: document.querySelectorAll('button[data-okf-comment-create]').length, popover: document.querySelectorAll('[data-okf-comment-popover]').length, selected: getSelection().toString()})"
with sync_playwright() as p:
  b = p.chromium.launch()
  # selecting text that an existing comment already highlights: code, then a paragraph on the base build
  first = json.loads(node(HEAD, "host.js", "post", RUN / "written.md"))["threads"]
  pages = render(HEAD, RUN, ["written"])
  for passage in ("width * height", "height", "depth"):
    page = open_page(b, pages["written", "light"]); show(page, first)
    drag(page, "def area", passage); print("code", passage, page.evaluate(STATE))
    page.keyboard.press("Control+Alt+m"); page.wait_for_timeout(200); print("   shortcut box", page.locator(BOX).count())
    page.close()
  # wider selection that starts before the highlight
  page = open_page(b, pages["written", "light"]); show(page, first)
  drag(page, "def area", "return width * height"); print("code wider", page.evaluate(STATE)); page.close()
  write("para", "# T\n\n<!-- COMMENT:t_abc12345:start -->\nThe quick brown fox jumps over the lazy dog.\n<!-- COMMENT:t_abc12345:end -->\n\n<!-- COMMENT:t_abc12345:thread\n<comment id=\"c_abc12345\" name=\"Ada\" date=\"2026-12-10T15:54:29.710Z\">\nHello\n</comment>\n-->\n")
  RECT = """(t) => { const w = document.createTreeWalker(document.getElementById('sphinx-myst-preview-content'), NodeFilter.SHOW_TEXT); let n;
    while ((n = w.nextNode())) if (n.data.includes(t)) { const r = document.createRange(); r.setStart(n, n.data.indexOf(t)); r.setEnd(n, n.data.indexOf(t) + t.length);
      const b = r.getBoundingClientRect(); return {x1: b.left + 0.7, x2: b.right - 0.7, y: b.top + b.height / 2}; } return null; }"""
  for label, wt in (("base", BASE), ("head", HEAD)):
    pages = render(wt, RUN, ["para"])
    page = open_page(b, pages["para", "light"]); show(page, json.loads(node(wt, "host.js", "post", RUN / "para.md"))["threads"])
    box = page.evaluate(RECT, "brown fox")
    page.mouse.move(box["x1"], box["y"]); page.mouse.down(); page.mouse.move(box["x2"], box["y"], steps=8); page.mouse.up(); page.wait_for_timeout(300)
    print(label, "paragraph highlighted text:", page.evaluate(STATE)); page.close()
  # raw HTML pre
  pages = render(HEAD, RUN, ["none"])
  page = open_page(b, pages["none", "light"])
  drag(page, "raw html", "html code")
  print("raw html element:", page.evaluate("[...document.querySelectorAll('#sphinx-myst-preview-content code')].find(c => c.textContent.includes('raw html')).parentElement.outerHTML.slice(0, 600)"))
  print(page.evaluate(STATE))
  if page.locator(BUTTON).count():
    print("posted", json.dumps({k: v for k, v in comment(page, "x").items() if k in ("selection", "target")}))
  page.close()
  pages = render(BASE, RUN, ["none"])
  page = open_page(b, pages["none", "light"])
  drag(page, "raw html", "html code"); print("base raw html", page.evaluate(STATE))
  if page.locator(BUTTON).count():
    print("base posted", json.dumps({k: v for k, v in comment(page, "x").items() if k in ("selection", "target")}))
  b.close()
