"""Drives the preview pages of the head and of the base build in Chromium (CR-588 verification).

Usage: python probe.py <head-worktree> <base-worktree>
A real mouse selection, the real Comment button and box, the posted message handed to the real
CommentsController (host.js), the written file rendered again and shown with the posted threads.
"""

from __future__ import annotations

import json
import pathlib
import subprocess
import sys

from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent
EVIDENCE = HERE / "evidence"
RUN = HERE / "probe"
HEAD, BASE = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
FAILS: list[str] = []


def check(name: str, ok: bool, detail: object = "") -> None:
  if not ok:
    FAILS.append(name)
  print(f"{'PASS' if ok else 'FAIL'} {name}" + (f" :: {detail}" if detail != "" else ""))


def node(wt: pathlib.Path, script: str, *args: object) -> str:
  command = ["node", "--import", "./scripts/register-myst-patches.mjs", str(HERE / script), str(wt), *map(str, args)]
  done = subprocess.run(command, cwd=wt, capture_output=True, text=True, encoding="utf-8")
  if done.returncode:
    raise RuntimeError(done.stdout[-2000:] + done.stderr[-3000:])
  return done.stdout


def render(wt: pathlib.Path, folder: pathlib.Path, names: list[str]) -> dict:
  """Renders folder/<name>.md and returns {(name, theme): page URL}; each call replaces the pages."""
  node(wt, "render.js", folder, *names)
  pages = wt / "out" / "reports" / "visual" / "pages"
  found = {}
  for name in names:
    for theme in ("light", "dark"):
      matches = list(pages.glob(f"zz-verify-{name}--{theme}--*.html"))
      assert len(matches) == 1, (name, theme, matches)
      found[name, theme] = matches[0].as_uri()
  return found


def write(name: str, text: str, folder: pathlib.Path = RUN) -> pathlib.Path:
  folder.mkdir(parents=True, exist_ok=True)
  path = folder / f"{name}.md"
  path.write_text(text, encoding="utf-8", newline="\n")
  return path


def open_page(browser, url: str):
  page = browser.new_page(viewport={"width": 900, "height": 640})
  errors: list[str] = []
  page.on("pageerror", lambda error: errors.append(str(error)))
  page.goto(url)
  page.wait_for_timeout(500)
  page.errors = errors
  return page


# The client rectangles of the first and last character of a passage of a code block.
RECTS = """([needle, passage, nth]) => {
  const codes = [...document.querySelectorAll('#sphinx-myst-preview-content code')].filter(c => c.textContent.includes(needle));
  const code = codes[nth];
  if (!code) return null;
  const text = code.textContent;
  const from = text.indexOf(passage);
  if (from < 0) return null;
  const point = (offset) => {
    const walker = document.createTreeWalker(code, NodeFilter.SHOW_TEXT);
    let at = 0, node;
    while ((node = walker.nextNode())) {
      if (offset < at + node.length) return [node, offset - at];
      at += node.length;
    }
    return null;
  };
  const rect = (offset) => {
    const [node, index] = point(offset);
    const range = document.createRange();
    const width = text.codePointAt(offset) > 0xffff ? 2 : 1;
    range.setStart(node, index);
    range.setEnd(node, index + width);
    return range.getBoundingClientRect();
  };
  code.scrollIntoView({ block: 'center' });
  const first = rect(from);
  let last = from + passage.length - 1;
  const unit = text.charCodeAt(last);
  if (unit >= 0xdc00 && unit <= 0xdfff) last -= 1;
  const end = rect(last);
  return { x1: first.left + 0.7, y1: first.top + first.height / 2, x2: end.right - 0.7, y2: end.top + end.height / 2 };
}"""

BUTTON = "button[data-okf-comment-create]"
BOX = "textarea"


def drag(page, needle: str, passage: str, nth: int = 0, reverse: bool = False) -> str:
  page.mouse.click(5, 5)
  page.evaluate("window.getSelection().removeAllRanges()")
  box = page.evaluate(RECTS, [needle, passage, nth])
  assert box, f"no code with {needle!r} / {passage!r}"
  page.wait_for_timeout(150)
  box = page.evaluate(RECTS, [needle, passage, nth])
  ends = [(box["x1"], box["y1"]), (box["x2"], box["y2"])]
  if reverse:
    ends.reverse()
  page.mouse.move(*ends[0])
  page.mouse.down()
  page.mouse.move(*ends[1], steps=8)
  page.mouse.up()
  page.wait_for_timeout(250)
  return page.evaluate("window.getSelection().toString()")


def comment(page, body: str) -> dict:
  # A drag that ends on a highlight opens its popover over the button (base too): close it first.
  if page.locator("[data-okf-comment-popover]").count():
    page.keyboard.press("Escape")
    page.wait_for_timeout(150)
  page.click(BUTTON)
  page.wait_for_timeout(150)
  page.fill(BOX, body)
  page.evaluate("window.visualMessages.length = 0")
  page.click("button:has-text('Save')")
  page.wait_for_timeout(150)
  sent = page.evaluate("window.visualMessages.filter(m => m.type === 'previewCommentCreate')")
  assert len(sent) == 1, sent
  return sent[0]


def show(page, threads: list[dict]) -> None:
  page.evaluate(
    """(threads) => {
      const root = document.documentElement;
      window.dispatchEvent(new MessageEvent('message', { data: { type: 'previewComments', threads,
        documentId: root.getAttribute('data-sphinx-preview-document-id'),
        revision: Number(root.getAttribute('data-sphinx-preview-document-version')),
        requestId: Number(root.getAttribute('data-sphinx-preview-request-id')) } }));
    }""",
    threads,
  )
  page.wait_for_timeout(500)


def codes_text(page) -> list[str]:
  return page.evaluate("[...document.querySelectorAll('#sphinx-myst-preview-content pre')].map(p => p.textContent)")


def marked(page, thread_id: str) -> str:
  return page.evaluate(
    "(id) => [...document.querySelectorAll(`mark[data-okf-comment-thread=\"${id}\"]`)].map(m => m.textContent).join('')", thread_id)


def shot(page, name: str, selector: str = "#sphinx-myst-preview-content pre", extra: tuple = ()) -> None:
  """A crop of the shown content around the first match of selector and every extra element."""
  page.evaluate("(s) => document.querySelector(s).scrollIntoView({ block: 'center' })", selector)
  page.wait_for_timeout(300)
  boxes = [page.locator(s).first.bounding_box() for s in (selector, *extra) if page.locator(s).count()]
  top = max(0, min(b["y"] for b in boxes) - 50)
  bottom = min(640, max(b["y"] + b["height"] for b in boxes) + 24)
  page.screenshot(path=str(EVIDENCE / f"{name}.png"), clip={"x": 0, "y": top, "width": 900, "height": bottom - top})


CONTRAST = """(id) => {
  const parse = (c) => { const m = c.match(/[\\d.]+/g).map(Number); return { rgb: m.slice(0, 3), a: m[3] === undefined ? 1 : m[3] }; };
  const lum = (rgb) => { const [r, g, b] = rgb.map(v => { v /= 255; return v <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; });
    return 0.2126 * r + 0.7152 * g + 0.0722 * b; };
  const ratio = (a, b) => { const [x, y] = [lum(a), lum(b)].sort((p, q) => q - p); return (x + 0.05) / (y + 0.05); };
  const backgroundOf = (node) => { for (; node; node = node.parentElement) { const c = parse(getComputedStyle(node).backgroundColor);
    if (c.a > 0.5) return c.rgb; } return [255, 255, 255]; };
  return [...document.querySelectorAll(`mark[data-okf-comment-thread="${id}"]`)].filter(m => m.textContent.trim()).map(m => {
    const color = parse(getComputedStyle(m).color).rgb;
    return { text: m.textContent, marked: +ratio(color, backgroundOf(m)).toFixed(2), plain: +ratio(color, backgroundOf(m.closest('pre'))).toFixed(2),
      decoration: getComputedStyle(m).textDecorationLine, tint: getComputedStyle(m).backgroundColor };
  });
}"""

DEMO = """# Rectangle helpers

Two helpers compute the size of a room.

```python
def area(width, height):
    return width * height


def volume(width, height, depth):
    return area(width, height) * depth
```

The result is in square metres.
"""

NOT_FOUND = "Target not found: the commented passage is no longer in this code block."


def demo_flow(browser) -> None:
  print("== demo flow: button, create, highlight, popover, moved, not found (head and base)")
  write("demo", DEMO)
  # before: the base build
  base = render(BASE, RUN, ["demo"])
  for theme in ("light", "dark"):
    page = open_page(browser, base["demo", theme])
    selected = drag(page, "def area", "width * height")
    check(f"base {theme}: no Comment button over code", selected == "width * height" and page.locator(BUTTON).count() == 0, selected)
    shot(page, f"before-comment-button-{theme}")
    page.close()
  # after
  head = render(HEAD, RUN, ["demo"])
  message = None
  for theme in ("light", "dark"):
    page = open_page(browser, head["demo", theme])
    selected = drag(page, "def area", "width * height")
    check(f"head {theme}: Comment button over a passage of code", selected == "width * height" and page.locator(BUTTON).count() == 1, selected)
    shot(page, f"after-comment-button-{theme}", extra=(BUTTON,))
    if theme == "light":
      message = comment(page, "Should this round the result?")
      check("posted target", message["target"] == {"kind": "code", "block": 1, "start": {"line": 2, "column": 12},
            "end": {"line": 2, "column": 25}, "text": "width * height"}, message["target"])
    else:
      page.keyboard.press("Control+Alt+m")
      page.wait_for_timeout(200)
      check("head dark: Ctrl+Alt+M opens the comment box", page.locator(BOX).count() == 1)
    check(f"head {theme}: no page error", not page.errors, page.errors)
    page.close()
  (RUN / "message.json").write_text(json.dumps(message), encoding="utf-8")
  created = json.loads(node(HEAD, "host.js", "create", RUN / "demo.md", RUN / "message.json", RUN / "written.md"))
  check("host accepts and creates in one undo step", created["validMessage"] and created["results"] == [[True, None]] and created["undoSteps"] == 1,
        {k: created[k] for k in ("validMessage", "results", "undoSteps")})
  written = (RUN / "written.md").read_text(encoding="utf-8")
  print("--- written file ---")
  print(written)
  print("--- end ---")
  check("code block bytes unchanged, markers around it", DEMO.split("```python")[1].split("```")[0] in written
        and ":start -->\n```python\n" in written and "\n```\n<!-- COMMENT:" in written)
  moved = written.replace("```python\ndef area", "```python\n# size of a room\nimport math\n\ndef area")
  gone = written.replace("    return width * height\n\n\n", "    return width * depth\n\n\n", 1)
  write("written", written)
  write("moved", moved)
  write("gone", gone)
  # The base build cannot make a passage thread: "before" is the same file opened by the base build.
  base = render(BASE, RUN, ["written", "gone"])
  orphan = "[data-okf-comment-orphan]"
  for name, shown in (("written", "highlight"), ("gone", "target-not-found")):
    threads = json.loads(node(BASE, "host.js", "post", RUN / f"{name}.md"))["threads"]
    check(f"base build lists the {name} thread as orphaned", threads[0]["orphaned"] and threads[0]["reason"] == "the thread block is not valid",
          threads[0].get("reason"))
    for theme in ("light", "dark"):
      page = open_page(browser, base[name, theme])
      show(page, threads)
      check(f"base {theme} {name}: no highlight, no badge, entry under Orphaned comments", page.locator(orphan).count() == 1
            and page.locator("pre mark").count() == 0 and page.locator("[data-okf-comment-badge]").count() == 0)
      shot(page, f"before-{shown}-{theme}", extra=("[data-okf-orphans]",))
      page.click(orphan)
      page.wait_for_timeout(300)
      popover = page.locator("[data-okf-comment-popover]").inner_text()
      check(f"base {theme} {name}: popover has no Target not found line", NOT_FOUND not in popover, popover.replace("\n", " | "))
      if name == "written":
        shot(page, f"before-popover-{theme}", extra=("[data-okf-orphans]", "[data-okf-comment-popover]"))
      page.close()
  # A thread of the whole block (no target element), on both builds.
  write("whole", written[:written.index("<target ")] + written[written.index("</target>\n") + len("</target>\n"):])
  for label, wt in (("base", BASE), ("head", HEAD)):
    pages = render(wt, RUN, ["whole"])
    page = open_page(browser, pages["whole", "light"])
    show(page, json.loads(node(wt, "host.js", "post", RUN / "whole.md"))["threads"])
    print(f"INFO {label}: thread without a target around a fenced block: badges={page.locator('[data-okf-comment-badge]').count()} "
          f"orphan entries={page.locator(orphan).count()}")
    page.close()
  head = render(HEAD, RUN, ["written", "moved", "gone"])
  posted = {n: json.loads(node(HEAD, "host.js", "post", RUN / f"{n}.md"))["threads"] for n in ("written", "moved", "gone")}
  tid = posted["written"][0]["id"]
  for theme in ("light", "dark"):
    page = open_page(browser, head["written", theme])
    before = codes_text(page)
    show(page, posted["written"])
    check(f"head {theme}: exactly the passage highlighted inside pre", marked(page, tid) == "width * height"
          and page.locator("pre mark").count() >= 1, marked(page, tid))
    check(f"head {theme}: code text unchanged by the highlight", codes_text(page) == before)
    colours = page.evaluate(CONTRAST, tid)
    check(f"head {theme}: underline on the highlight, tint keeps contrast", all("underline" in c["decoration"] and c["marked"] >= min(4.5, c["plain"]) for c in colours), colours)
    shot(page, f"after-highlight-{theme}")
    page.click("pre mark")
    page.wait_for_timeout(300)
    popover = page.locator("[data-okf-comment-popover]")
    check(f"head {theme}: click on the highlight opens the popover", popover.count() == 1 and "Should this round the result?" in popover.inner_text()
          and NOT_FOUND not in popover.inner_text())
    shot(page, f"after-popover-{theme}", extra=("[data-okf-comment-popover]",))
    page.close()
    page = open_page(browser, head["moved", theme])
    show(page, posted["moved"])
    check(f"head {theme}: highlight follows the moved passage", marked(page, tid) == "width * height"
          and not posted["moved"][0].get("targetNotFound"), (marked(page, tid), posted["moved"][0]["target"]))
    page.close()
    page = open_page(browser, head["gone", theme])
    show(page, posted["gone"])
    badge = "[data-okf-comment-badge]"
    check(f"head {theme}: deleted passage: badge, no highlight, no orphan box", page.locator(badge).count() == 1 and marked(page, tid) == ""
          and page.locator("[data-okf-orphans]").count() == 0, posted["gone"][0].get("targetNotFound"))
    page.click(badge)
    page.wait_for_timeout(300)
    check(f"head {theme}: popover says Target not found above the messages", page.evaluate(
      "(t) => { const p = document.querySelector('[data-okf-comment-popover]'); return p.innerText.includes(t) && p.innerText.indexOf(t) < p.innerText.indexOf('Should this round'); }", NOT_FOUND))
    shot(page, f"after-target-not-found-{theme}", extra=(badge, "[data-okf-comment-popover]"))
    check(f"head {theme}: no page error", not page.errors, page.errors)
    page.close()


F = "```"
CASES: dict[str, tuple[str, str, str, int]] = {
  # name: (source, text naming the code element, passage, nth code element holding that text)
  "lines": (f"One.\n\nTwo.\n\nThree.\n\nFour.\n\n{F}python\nalpha = 1\nbeta = alpha + 2\n\ngamma = beta\n{F}\n", "alpha = 1", "alpha + 2\n\ngamma", 0),
  "char": (f"{F}python\nalpha = 1 * 2\n{F}\n", "alpha = 1", "*", 0),
  "oneline": (f"{F}zzz\nrun beta gamma now\n{F}\n", "run beta", "beta gamma", 0),
  "nolang": (f"{F}\nrun beta gamma now\n{F}\n", "run beta", "beta gamma", 0),
  "codeblock": (f"{F}{{code-block}} python\n:caption: sample.py\n:linenos:\n\nfirst = 1\nsecond = 2\n{F}\n", "second = 2", "second = 2", 0),
  "code": (f"{F}{{code}} python\nthird = 3\n{F}\n", "third = 3", "third", 0),
  "sourcecode": (f"{F}{{sourcecode}} python\nfourth = 4\n{F}\n", "fourth = 4", "fourth = 4", 0),
  "codecell": (f"{F}{{code-cell}} python\nfifth = 5\n{F}\n", "fifth = 5", "fifth", 0),
  "tilde": ("~~~python\nsixth = 6\n~~~\n", "sixth = 6", "sixth", 0),
  "indented": ("Text.\n\n    seventh = 7\n    eighth = 8\n", "seventh", "7\neighth", 0),
  "listitem": (f"- item\n\n  {F}python\n  ninth = 9\n  tenth = 10\n  {F}\n\n- other\n", "ninth", "9\ntenth", 0),
  "admonition": (f":::{{note}}\n{F}python\nsame = 1\n{F}\n\n{F}python\nsame = 2\n{F}\n:::\n", "same = 2", "same = 2", 0),
  "quote": (f"> {F}python\n> quoted = 1\n> {F}\n", "quoted", "quoted", 0),
  "chars": (f"{F}python\nx = '\U0001F600' < b & c  # &amp; --> </target>\n{F}\n", "x = ", "'\U0001F600' < b & c  # &amp; --> </target>", 0),
  "tabbed": (f"{F}make\nall:\n\techo done\n{F}\n", "echo", "echo done", 0),
  "details": (f"<details open>\n<summary>More</summary>\n\n{F}python\nother = 0\n{F}\n\n{F}python\ninside = 1\n{F}\n\n</details>\n", "inside = 1", "inside", 0),
  "rawdiv": (f"<div>\n\n{F}python\nother = 0\n{F}\n\n{F}python\nwithin = 1\n{F}\n\n</div>\n", "within = 1", "within", 0),
  "plus": (f"Text.\n\n+++\n\n{F}python\nother = 0\n{F}\n\n{F}python\nplussed = 1\n{F}\n", "plussed", "plussed", 0),
  "htmlcomment": (f"{F}html\n<!-- hello --> <b>world</b>\n{F}\n", "hello", "<!-- hello -->", 0),
  "dropdown": (f"::::{{dropdown}} More\n:open:\n\n{F}python\ndropped = 1\n{F}\n::::\n", "dropped", "dropped", 0),
  "version": (f"::::{{versionadded}} 1.2\n{F}python\nversioned = 1\n{F}\n::::\n", "versioned", "versioned", 0),
  "tabset": (f"::::{{tab-set}}\n:::{{tab-item}} One\n{F}python\ntabone = 1\n{F}\n:::\n:::{{tab-item}} Two\n{F}python\ntabtwo = 2\n{F}\n:::\n::::\n", "tabone", "tabone", 0),
  "grid": (f"::::{{grid}} 1\n:::{{grid-item-card}} Card\n{F}python\ncarded = 1\n{F}\n:::\n::::\n", "carded", "carded", 0),
  "broken": (f"::::{{note}}\n{F}{{figure}}\n{F}\n\n{F}python\nafterbroken = 1\n{F}\n::::\n", "afterbroken", "afterbroken", 0),
  "mathfence": (f"::::{{note}}\n{F}math\nx=1\n{F}\n\n{F}python\nafterfence = 1\n{F}\n::::\n", "afterfence", "afterfence", 0),
  "mermaidfirst": (f"::::{{note}}\n{F}mermaid\ngraph TD; A-->B\n{F}\n\n{F}python\naftermermaid = 1\n{F}\n::::\n", "aftermermaid", "aftermermaid", 0),
  "includefirst": (f"::::{{note}}\n{F}{{literalinclude}} demo.md\n{F}\n\n{F}python\nafterinclude = 1\n{F}\n::::\n", "afterinclude", "afterinclude", 0),
}


ONLY = [a[5:] for a in sys.argv if a.startswith("case:")]


def constructs(browser) -> None:
  print("== every kind of code block: select, comment, host create, shown again")
  cases = {n: c for n, c in CASES.items() if not ONLY or n in ONLY}
  for name, (source, *_rest) in cases.items():
    write(name, source)
  pages = render(HEAD, RUN, list(cases))
  sent: dict[str, tuple[str, str]] = {}
  for name, (source, needle, passage, nth) in cases.items():
    page = open_page(browser, pages[name, "light"])
    try:
      selected = drag(page, needle, passage, nth)
      if page.locator(BUTTON).count() != 1:
        check(f"{name}: Comment button", False, repr(selected))
        continue
      message = comment(page, "why?")
      (RUN / f"{name}.json").write_text(json.dumps(message), encoding="utf-8")
      sent[name] = (selected, passage)
    except Exception as error:  # noqa: BLE001
      check(f"{name}: select and comment", False, str(error)[:300])
    finally:
      page.close()
  written: dict[str, list] = {}
  for name in sent:
    source = CASES[name][0]
    done = json.loads(node(HEAD, "host.js", "create", RUN / f"{name}.md", RUN / f"{name}.json", RUN / f"{name}-w.md"))
    text = (RUN / f"{name}-w.md").read_text(encoding="utf-8")
    ok = done["results"] == [[True, None]]
    check(f"{name}: host creates", ok, done["results"])
    if not ok:
      continue
    # The source is intact: removing what the comment added gives it back.
    kept = [line for line in source.split("\n") if line.strip()]
    now = [line for line in text.split("\n") if line.strip()]
    block_at = next(i for i, line in enumerate(now) if line.startswith("<!-- COMMENT:") and ":thread" in line)
    block_end = next(i for i in range(block_at, len(now)) if now[i] == "-->")
    rest = [line for line in now[:block_at] + now[block_end + 1:] if not line.startswith("<!-- COMMENT:")]
    check(f"{name}: document otherwise unchanged", rest == kept)
    written[name] = done["threads"]
  pages = render(HEAD, RUN, [f"{n}-w" for n in written])
  for name, threads in written.items():
    selected, passage = sent[name]
    page = open_page(browser, pages[f"{name}-w", "light"])
    before = codes_text(page)
    show(page, threads)
    tid = threads[0]["id"]
    got = marked(page, tid)
    check(f"{name}: highlight is exactly the passage", got == passage and not threads[0].get("targetNotFound") and codes_text(page) == before,
          (got, threads[0].get("target"), threads[0].get("targetNotFound")))
    page.close()


def not_offered(browser) -> None:
  print("== places that take no comment on a passage, limits, setting off, overlaps")
  long_line = "".join(f"line {i:04d} " + "x" * 40 + "\n" for i in range(220))
  write("part", "PARTIAL = 'included text'\n")
  write("none", f"""{F}{{literalinclude}} 45-review-threads.md
:lines: 1-4
{F}

{F}{{include}} 51-included-code.md
{F}

<pre><code>raw html code here</code></pre>

Para before.

{F}python
edge = 1
{F}

Para after.

Footnote use[^f].

[^f]: note

    {F}python
    footed = 1
    {F}
""")
  write("long", f"{F}text\n{long_line}{F}\n")
  pages = render(HEAD, RUN, ["none", "long", "written", "demo"])
  base = render(BASE, RUN, ["none"])
  head_none = render(HEAD, RUN, ["none"])
  # A raw HTML <pre> never reaches the page: its text takes the comment on text it takes on the base build, with no target.
  posted = []
  for wt in (BASE, HEAD):
    urls = render(wt, RUN, ["none"])
    page = open_page(browser, urls["none", "light"])
    drag(page, "raw html", "html code")
    posted.append({k: v for k, v in comment(page, "x").items() if k in ("selection", "target")})
    page.close()
  check("raw HTML <pre>: same message as the base build, no target", posted[0] == posted[1] and "target" not in posted[1], posted[1])
  page = open_page(browser, render(HEAD, RUN, ["none"])["none", "light"])
  drag(page, "footed", "footed")
  check("footnote code: no Comment button", page.locator(BUTTON).count() == 0)
  page.close()
  # The harness resolves no include: mark a rendered block as included content, as the product's render does.
  page = open_page(browser, render(HEAD, RUN, ["demo"])["demo", "light"])
  page.evaluate("document.querySelector('#sphinx-myst-preview-content pre').setAttribute('data-sphinx-preview-included', 'true')")
  drag(page, "def area", "width * height")
  check("code inside included content: no Comment button", page.locator(BUTTON).count() == 0)
  page.close()
  head_none = render(HEAD, RUN, ["none"])

  # A selection from a paragraph into code, and from code into a paragraph: same as the base build.
  cross = """([a, b]) => { const find = (t) => { const w = document.createTreeWalker(document.getElementById('sphinx-myst-preview-content'), NodeFilter.SHOW_TEXT);
      let n; while ((n = w.nextNode())) if (n.data.includes(t)) return [n, n.data.indexOf(t)]; return null; };
    const r = document.createRange(); r.setStart(...find(a)); const e = find(b); r.setEnd(e[0], e[1] + 3);
    const s = getSelection(); s.removeAllRanges(); s.addRange(r); document.dispatchEvent(new MouseEvent('mouseup')); }"""
  for label, ends in (("paragraph into code", ["before", "edge"]), ("code into paragraph", ["edge", "after"])):
    seen = []
    for urls in (base, head_none):
      if urls is head_none:
        head_none = render(HEAD, RUN, ["none"])
      page = open_page(browser, urls["none", "light"])
      page.evaluate(cross, ends)
      page.wait_for_timeout(300)
      seen.append(page.locator(BUTTON).count())
      page.close()
    check(f"{label}: Comment button as on the base build", seen[0] == seen[1], f"base={seen[0]} head={seen[1]}")

  pages = render(HEAD, RUN, ["long", "demo"])
  select = """(length) => { const code = document.querySelector('pre code');
    const w = document.createTreeWalker(code, NodeFilter.SHOW_TEXT); let n, at = 0; const r = document.createRange(); r.setStart(code, 0);
    while ((n = w.nextNode())) { if (at + n.length >= length) { r.setEnd(n, length - at); break; } at += n.length; }
    const s = getSelection(); s.removeAllRanges(); s.addRange(r); document.dispatchEvent(new MouseEvent('mouseup')); return s.toString().length; }"""
  for length, expected in ((10000, 1), (10001, 0)):
    page = open_page(browser, pages["long", "light"])
    got = page.evaluate(select, length)
    page.wait_for_timeout(300)
    buttons = page.locator(BUTTON).count()
    page.keyboard.press("Control+Alt+m")
    page.wait_for_timeout(300)
    boxes = page.locator(BOX).count()
    check(f"passage of {length} in a longer block: button and shortcut {'offered' if expected else 'not offered'}",
          got == length and boxes == expected and buttons == expected, f"selected={got} buttons={buttons} boxes={boxes}")
    page.close()

  page = open_page(browser, pages["demo", "light"])
  page.evaluate("document.documentElement.setAttribute('data-okf-show-comments', 'false')")
  drag(page, "def area", "width * height")
  buttons = page.locator(BUTTON).count()
  page.keyboard.press("Control+Alt+m")
  page.wait_for_timeout(200)
  check("showComments off: no button, no box", buttons == 0 and page.locator(BOX).count() == 0)
  page.close()

  page = open_page(browser, pages["demo", "light"])
  box = page.evaluate(RECTS, ["def area", "return area(width, height) * depth", 0])
  page.mouse.click(box["x1"] + 40, box["y1"], click_count=3)
  page.wait_for_timeout(300)
  selected = page.evaluate("getSelection().toString()")
  if page.locator(BUTTON).count():
    target = comment(page, "last line")["target"]
    check("triple click on the last line of a block: the line is the target, no line break", target["text"].strip() == "return area(width, height) * depth"
          and not target["text"].endswith("\n"), (repr(selected), target))
  else:
    check("triple click on the last line of a block offers the button", False, repr(selected))
  page.close()

  # A second thread on the same passage, and a second passage of the same block, made on the shown file.
  pages = render(HEAD, RUN, ["written"])
  first = json.loads(node(HEAD, "host.js", "post", RUN / "written.md"))["threads"]
  for name, passage in (("twosame", "width * height"), ("twoother", "depth")):
    pages = render(HEAD, RUN, ["written"])
    page = open_page(browser, pages["written", "light"])
    show(page, first)
    if passage == "width * height":
      # The passage is already highlighted: select it across the mark.
      pass
    drag(page, "def area", passage, reverse=True)
    ok = page.locator(BUTTON).count() == 1
    check(f"{name}: button on a block that already holds a thread", ok)
    message = comment(page, "second")
    page.close()
    (RUN / f"{name}.json").write_text(json.dumps(message), encoding="utf-8")
    done = json.loads(node(HEAD, "host.js", "create", RUN / "written.md", RUN / f"{name}.json", RUN / f"{name}.md"))
    check(f"{name}: host creates the second thread", done["results"] == [[True, None]] and len(done["threads"]) == 2, done["results"])
    pages = render(HEAD, RUN, [name])
    page = open_page(browser, pages[name, "light"])
    show(page, done["threads"])
    marks = [marked(page, t["id"]) for t in done["threads"]]
    badges = page.locator("[data-okf-comment-badge]").count()
    check(f"{name}: shown", (marks == ["width * height", "depth"]) if name == "twoother" else (sorted(marks) == ["", "width * height"] and badges == 1),
          f"marks={marks} badges={badges}")
    if name == "twosame":
      page.click("[data-okf-comment-badge]")
      page.wait_for_timeout(300)
      check("twosame: the badge popover does not say Target not found", NOT_FOUND not in page.locator("[data-okf-comment-popover]").inner_text())
    page.close()


def colours(browser) -> None:
  print("== highlight colours: dark and light code backgrounds, open and resolved")
  pages = render(HEAD, RUN, ["written"])
  threads = json.loads(node(HEAD, "host.js", "post", RUN / "written.md"))["threads"]
  tid = threads[0]["id"]
  for theme in ("light", "dark"):
    for dark_code in ("true", "false"):
      for resolved in (False, True):
        page = open_page(browser, pages["written", theme])
        print("INFO body class", page.evaluate("document.body.className"), page.evaluate("document.documentElement.getAttribute('data-sphinx-preview-theme-mode')"))
        page.evaluate("(v) => document.documentElement.setAttribute('data-okf-code-dark-background', v)", dark_code)
        if dark_code == "false":
          # A light code background: the white preview theme.
          page.evaluate("(t) => document.documentElement.setAttribute('data-sphinx-preview-theme-mode', t === 'light' ? 'white' : 'current')", theme)
        show(page, [{**threads[0], "resolved": resolved}])
        got = page.evaluate(CONTRAST, tid)
        print(f"INFO page={theme} darkCode={dark_code} resolved={resolved}: {got} marked={marked(page, tid)!r}")
        if not resolved:
          check(f"{theme} darkCode={dark_code}: passage underlined, readable", bool(got) and all(
            "underline" in c["decoration"] and c["marked"] >= min(4.5, c["plain"] * 0.85) for c in got), got)
        if theme == "light" and dark_code == "false":
          shot(page, f"after-light-code-{'resolved' if resolved else 'open'}")
        page.close()


def main() -> None:
  EVIDENCE.mkdir(exist_ok=True)
  with sync_playwright() as playwright:
    browser = playwright.chromium.launch()
    for step in (demo_flow, constructs, not_offered, colours):
      if len(sys.argv) > 3 and step.__name__ not in sys.argv[3:]:
        continue
      step(browser)
    browser.close()
  print(f"\n{len(FAILS)} failure(s): {FAILS}")


main()
