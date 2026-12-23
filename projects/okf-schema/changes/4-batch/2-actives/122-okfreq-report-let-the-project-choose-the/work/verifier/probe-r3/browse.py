"""Matrix 'host x colours' in headless Chromium, on pages made by okfreq and sphinx-build."""

import re
import shutil
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parents[2] / "scratch" / "v3"
EVIDENCE = Path(__file__).resolve().parents[1] / "evidence"
EVIDENCE.mkdir(parents=True, exist_ok=True)
SITE = HERE / "c" / "site" / "index.html"
CHUNKS = HERE / "c" / "chunks"
HOST = HERE / "c" / "host"
DOCS = HERE / "docs" / "requirements-report" / "index.html"
SETTINGS = ["comment", "keyword", "string", "number", "name", "line", "mark"]
SPEC = {"comment": "#57606a", "keyword": "#a0245a", "string": "#14661f", "number": "#000000",
        "name": "#1a4fa0", "line": "#595959", "mark": "#ececec"}
OWN = {"comment": "#6b3f00", "keyword": "#00566b", "string": "#7a1f66", "number": "#9b1c1c",
       "name": "#1e5a2e", "line": "#4a3a7a", "mark": "#fff1c2"}
# A host with its own look and bare-element rules, which must not reach the report.
HOST_CSS = """body{margin:0;font-family:Georgia,serif;background:#ffffff;color:#203040}
header,footer{background:#203040;color:#fff;padding:14px}
main{max-width:860px;margin:0 auto;padding:16px}
pre{background:#202020;color:#00ff00;border:2px dashed #ff0000}
code{background:#ffff00;color:#800080}
span{letter-spacing:normal}
"""
fails = []


def page_of(name, own, own_first):
    HOST.mkdir(exist_ok=True)
    for asset in ("viewer.css", "viewer.js", "search-index.js"):
        shutil.copy(CHUNKS / asset, HOST / asset)
    values = ".okfreq-report{%s}\n" % "".join(f"--okfreq-code-{k}:{v};" for k, v in OWN.items())
    style = "<style>" + HOST_CSS + (values if own else "") + "</style>"
    link = '<link rel="stylesheet" href="viewer.css">'
    head = style + link if own_first else link + style
    body = (CHUNKS / "index.html").read_text(encoding="utf-8")
    path = HOST / name
    path.write_text(
        f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Host</title>{head}'
        f"</head><body><header>A host site</header><main>\n{body}\n</main><footer>footer</footer>"
        '<script src="search-index.js"></script><script src="viewer.js"></script></body></html>',
        encoding="utf-8")
    return path


def rgb(text):
    numbers = [float(n) for n in re.findall(r"[\d.]+", text)]
    return numbers[:3], (numbers[3] if len(numbers) > 3 else 1.0)


def hexa(text):
    return "#" + "".join(f"{int(round(c)):02x}" for c in rgb(text)[0])


def ratio(one, other):
    def lum(colour):
        parts = []
        for channel in rgb(colour)[0]:
            c = channel / 255
            parts.append(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4)
        return 0.2126 * parts[0] + 0.7152 * parts[1] + 0.0722 * parts[2]

    a, b = sorted([lum(one), lum(other)], reverse=True)
    return (a + 0.05) / (b + 0.05)


MEASURE = """() => {
  const back = (e) => { while (e) { const c = getComputedStyle(e).backgroundColor;
      if (c !== 'rgba(0, 0, 0, 0)' && c !== 'transparent') return c; e = e.parentElement; }
    return 'rgb(255, 255, 255)'; };
  const card = document.querySelector('.req-example');
  return [...card.querySelectorAll('pre.req-code')].map((pre) => {
    const mark = pre.querySelector('.req-mark');
    const plain = pre.querySelector('.req-line:not(.req-mark)');
    const tokens = [...pre.querySelectorAll('.req-line span')].map((s) => ({
      cls: s.className, color: getComputedStyle(s).color, italic: getComputedStyle(s).fontStyle,
      marked: !!s.closest('.req-mark') }));
    // one probe per setting, so that a token group absent from this excerpt is measured too
    const settings = {};
    for (const k of ['comment', 'keyword', 'string', 'number', 'name']) {
      const s = document.createElement('span'); s.className = 'req-' + k; s.textContent = 'x';
      plain.appendChild(s); settings[k] = getComputedStyle(s).color; s.remove(); }
    settings.line = getComputedStyle(plain, '::before').color;
    settings.mark = getComputedStyle(mark).backgroundColor;
    const m = getComputedStyle(mark);
    return { settings, tokens, plainText: getComputedStyle(plain).color,
      plainBack: back(plain), markBack: back(mark), preBack: back(pre),
      border: [m.borderLeftWidth, m.borderLeftStyle, m.borderLeftColor],
      plainBorder: getComputedStyle(plain).borderLeftWidth,
      adjust: m.printColorAdjust, marks: pre.querySelectorAll('.req-mark').length,
      numbers: [...pre.querySelectorAll('.req-line')].map((l) =>
        [l.dataset.line, getComputedStyle(l, '::before').content]),
      family: getComputedStyle(pre.querySelector('code')).fontFamily,
      codeBack: getComputedStyle(pre.querySelector('code')).backgroundColor,
      preBorder: getComputedStyle(pre).borderTopStyle,
      hostStyle: pre.querySelectorAll('[style]').length };
  });
}"""


def measure(page, label, expected=None, shot=None):
    data = page.evaluate(MEASURE)
    bad = []
    lowest = 99.0
    seen = set()
    card = re.sub(r"\s+", " ", page.locator(".req-example p.req-kind").first.inner_text())
    print(f"== {label} | example: {card}")
    for number, pre in enumerate(data):
        colours = {k: hexa(v) for k, v in pre["settings"].items()}
        print(f"  excerpt {number + 1}: paper {hexa(pre['plainBack'])}, marker line "
              f"{hexa(pre['markBack'])}, text {hexa(pre['plainText'])}, bar {pre['border'][0]} "
              f"{pre['border'][1]} {hexa(pre['border'][2])}; settings {colours}")
        if expected and colours != expected:
            bad.append(f"settings differ from expected: {colours}")
        texts = dict(pre["settings"], text=pre["plainText"])
        del texts["mark"]
        for name, colour in texts.items():
            for background in (pre["plainBack"], pre["markBack"]):
                value = ratio(colour, background)
                lowest = min(lowest, value)
                if value < 4.5:
                    bad.append(f"{name} {hexa(colour)} on {hexa(background)} is {value:.2f}")
        for token in pre["tokens"]:
            kind = token["cls"].removeprefix("req-")
            seen.add(kind)
            if token["color"] != pre["settings"][kind]:
                bad.append(f"token {kind} has {token['color']}")
            if (token["italic"] == "italic") != (kind == "comment"):
                bad.append(f"italic wrong on {kind}")
        bar = min(ratio(pre["border"][2], pre["markBack"]), ratio(pre["border"][2], pre["plainBack"]))
        step = ratio(pre["markBack"], pre["plainBack"])
        print(f"    bar contrast {bar:.2f}; marker background against paper {step:.3f}; "
              f"print-color-adjust {pre['adjust']}; numbers {[n for n, _ in pre['numbers']]}")
        if pre["marks"] != 1 or pre["border"][:2] != ["3px", "solid"] or bar < 3:
            bad.append("marker bar missing or weak")
        if pre["markBack"] == pre["plainBack"] or pre["plainBorder"] != "0px":
            bad.append("marker line not distinct")
        if any(content != f'"{n}"' for n, content in pre["numbers"]):
            bad.append("line numbers not shown")
        if pre["adjust"] != "exact":
            bad.append("background not kept in print")
    print(f"  token groups in the excerpts: {sorted(seen)}; lowest text contrast {lowest:.2f}")
    if shot:
        page.locator(".req-example").screenshot(path=str(EVIDENCE / shot))
        print("  image", shot)
    if len(data) != 2:
        bad.append(f"{len(data)} excerpts")
    if bad:
        fails.append(label)
    print(f"  RESULT {'PASS' if not bad else 'FAIL ' + str(sorted(set(bad)))}")
    return data


with sync_playwright() as playwright:
    browser = playwright.chromium.launch()

    def visit(path, scheme="light", theme=None):
        context = browser.new_context(color_scheme=scheme, viewport={"width": 1000, "height": 900})
        if theme:
            context.add_init_script(f"localStorage.setItem('theme', '{theme}')")
        page = context.new_page()
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.goto(path.as_uri())
        page.wait_for_load_state("load")
        return context, page, errors

    for scheme in ("light", "dark"):
        context, page, errors = visit(SITE, scheme)
        measure(page, f"own site, shipped defaults, system {scheme}", SPEC,
                "colours-site-defaults.png" if scheme == "light" else None)
        print("  script errors:", errors)
        context.close()

    for own_first in (False, True):
        order = "host style first" if own_first else "viewer.css first"
        context, page, errors = visit(page_of("defaults.html", False, own_first))
        data = measure(page, f"embedding page, shipped defaults, {order}", SPEC,
                       "colours-embed-defaults.png" if not own_first else None)
        print(f"  host bare-element rules on the excerpt: code background {data[0]['codeBack']}, "
              f"pre border {data[0]['preBorder']}; script errors: {errors}")
        context.close()
        context, page, errors = visit(page_of("own.html", True, own_first))
        measure(page, f"embedding page, own --okfreq-code-* values, {order}", OWN,
                "colours-embed-own.png" if not own_first else None)
        print("  script errors:", errors)
        context.close()
    own_html = (HOST / "own.html").read_text(encoding="utf-8")
    own_style = own_html[own_html.index("<style>"):own_html.index("</style>")]
    print("own-values host style names a req- class:", ".req-" in own_style)

    for scheme, theme, label in (("light", None, "light (auto, light system)"),
                                 ("light", "light", "light (button on light)"),
                                 ("dark", "light", "light (button on light, dark system)"),
                                 ("dark", None, "dark (auto, dark system)"),
                                 ("light", "dark", "dark (button on dark, light system)"),
                                 ("dark", "dark", "dark (button on dark, dark system)")):
        context, page, errors = visit(DOCS, scheme, theme)
        shot = {"light (auto, light system)": "colours-docs-light.png",
                "dark (auto, dark system)": "colours-docs-dark.png",
                "dark (button on dark, light system)": "colours-docs-dark-button.png"}.get(label)
        data = measure(page, f"Read the Docs {label}", None, shot)
        wanted_dark = label.startswith("dark")
        paper = sum(rgb(data[0]["plainBack"])[0]) / 3
        print(f"  body data-theme {page.evaluate('document.body.dataset.theme')}; "
              f"surface is {'dark' if paper < 128 else 'light'}; script errors: {errors}")
        if (paper < 128) != wanted_dark:
            fails.append(label + " wrong theme")
        context.close()

    # Print: what the print style keeps of the marker line.
    context, page, _ = visit(SITE)
    page.emulate_media(media="print")
    measure(page, "own site, print media", SPEC, "colours-site-print.png")
    context.close()

    # Copying the code with the keyboard leaves the line numbers out.
    for label, path in (("own site", SITE), ("embedding page", HOST / "defaults.html")):
        context, page, _ = visit(path)
        page.evaluate("""() => { const t = document.createElement('textarea'); t.id = 'paste';
            document.body.appendChild(t);
            const r = document.createRange();
            r.selectNodeContents(document.querySelector('pre.req-code code'));
            getSelection().removeAllRanges(); getSelection().addRange(r); }""")
        page.keyboard.press("Control+C")
        page.locator("#paste").focus()
        page.keyboard.press("Control+V")
        pasted = page.locator("#paste").input_value()
        lines = (HERE / "c" / "src" / "manifest.py").read_text(encoding="utf-8").split("\n")
        wanted = "\n".join(lines[1:9]) + "\n"
        good = pasted.rstrip("\n") == wanted.rstrip("\n")
        print(f"== copy, {label}: pasted text equals lines 2-9 of the file: {good}")
        print(repr(pasted))
        if not good:
            fails.append("copy " + label)
        # The region stays keyboard reachable and scrolls.
        page.set_viewport_size({"width": 360, "height": 700})
        state = page.evaluate("""() => { const p = document.querySelector('pre.req-code');
            p.focus(); return [document.activeElement === p, p.scrollWidth > p.clientWidth,
            p.getAttribute('aria-label')]; }""")
        page.keyboard.press("ArrowRight")
        page.keyboard.press("ArrowRight")
        page.wait_for_function("document.querySelector('pre.req-code').scrollLeft > 0", timeout=5000)
        print(f"  360px: focused {state[0]}, wider than box {state[1]}, label {state[2]!r}, "
              f"scrolled {page.evaluate('document.querySelector(\"pre.req-code\").scrollLeft')}")
        context.close()
    browser.close()

print("FAILS:", fails)
sys.exit(1 if fails else 0)
