"""C14 and C17: the reports of one, no and five deviations, opened in headless Chromium."""

import functools
import http.server
import json
import os
import shutil
import sys
import threading
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from h import BASE, GFM, V, check, cli, make, new, say, scope_yaml, FAILS  # noqa: E402
from playwright.sync_api import sync_playwright  # noqa: E402

W = Path(os.environ["WORKTREE"])
S = V / "s"
E = V.parents[1] / "verifier" / "evidence"


def build(name, project, src="-"):
    out = S / name
    code, text = cli("generate-report", project, "--output-json", out / "r.json",
                     "--output-summary-md", out / "r.md", "--html-single", out / "one.html",
                     "--html-site", out / "site", src=src)
    check(f"generate-report {name}", code == 0, text)
    say(text.strip()[-300:])


shutil.rmtree(S, ignore_errors=True)
for name in ("one", "none", "five", "before"):
    (S / name).mkdir(parents=True)

quiet = make("n", scope_yaml("markdown", "MD", GFM, "Markdown"))
strs = new(quiet, "strs", "Markdown rendering", "markdown")
new(quiet, "swrs", "Nested lists", "markdown", strs)
build("one", W / "examples" / "okfreq-examples")
build("none", quiet)
build("five", W / "requirements")
build("before", V / "b" / "examples" / "okfreq-examples", src=BASE)

code, out = cli("validate", W / "requirements")
say("C17 okfreq validate requirements ->", code, out.strip())
check("C17 validate: no error, no warning", code == 0 and "0 errors, 0 warnings" in out, out)
data = json.loads((S / "five" / "r.json").read_text(encoding="utf-8"))
say("C17 conformance:", json.dumps(data["conformance"], ensure_ascii=False, indent=1))
md = (S / "five" / "r.md").read_text(encoding="utf-8")
section = md.split("## Standards followed", 1)[1].split("## By stakeholder", 1)[0]
say("C17 markdown section:", section.strip())
check("C17 one scope, core, five", [(x["scope"], len(x["known_deviations"])) for x in data["conformance"]] == [("core", 5)]
      and section.count("### ") == 1 and "0.3: 5 known deviations" in section)

handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(S))
handler.log_message = lambda *a: None
http.server.SimpleHTTPRequestHandler.log_message = lambda *a: None
server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
threading.Thread(target=server.serve_forever, daemon=True).start()
root = f"http://127.0.0.1:{server.server_address[1]}"

# Text boxes of a section's elements that intersect one another.
OVERLAP = """() => {
  const boxes = [];
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  let node;
  while ((node = walker.nextNode())) {
    if (!node.textContent.trim() || node.parentElement.closest('svg,script,style,details:not([open]) > :not(summary)')) continue;
    const range = document.createRange(); range.selectNodeContents(node);
    for (const r of range.getClientRects()) if (r.width > 1 && r.height > 1) boxes.push({r, t: node.textContent.trim().slice(0, 30), n: node});
  }
  const hit = [];
  for (let i = 0; i < boxes.length; i++) for (let j = i + 1; j < boxes.length; j++) {
    const a = boxes[i].r, b = boxes[j].r;
    if (boxes[i].n === boxes[j].n) continue;
    const x = Math.min(a.right, b.right) - Math.max(a.left, b.left);
    const y = Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top);
    if (x > 2 && y > 4) hit.push(boxes[i].t + ' / ' + boxes[j].t);
  }
  return hit.slice(0, 8);
}"""


def rel(path, base):
    return path.relative_to(base).as_posix()


def find(folder, name):
    found = sorted(p for p in (folder / "site").rglob("index.html") if p.parent.name == name)
    return rel(found[0], S)


with sync_playwright() as play:
    browser = play.chromium.launch()
    for width, height in ((1280, 900), (390, 844)):
        page = browser.new_page(viewport={"width": width, "height": height})
        for case, scope, requirement in (
            ("one", "Core", "SwRS-CORE-001"),
            ("none", "markdown", "SwRS-MD-001"),
            ("five", "core", "SwRS-OKFSCHEMA-CORE-005"),
            ("before", "Core", "SwRS-CORE-001"),
        ):
            folder = S / case
            for kind, url, anchor in (
                ("area", find(folder, scope), "p.facts"),
                ("req", find(folder, requirement), "h1"),
                ("single", f"{case}/one.html", "text=Standards followed"),
            ):
                page.goto(f"{root}/{url}")
                page.wait_for_load_state("load")
                label = f"{case}-{kind}-{width}"
                body = page.inner_text("body")
                if case == "before":
                    check(f"{label}: no standard before", "Standards followed" not in body and "known deviation" not in body.lower())
                    if kind == "single":
                        anchor = "text=How to read this page"
                over = page.evaluate(OVERLAP)
                wide = page.evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth")
                check(f"{label}: no overlapping text, no horizontal scroll", not over and wide <= 0, f"{over} overflow={wide}")
                target = page.locator(anchor).first
                if kind == "req" and case in ("one", "five"):
                    target = page.locator("text=Known deviation from").first
                    say(label, "shows:", " | ".join(page.locator(".where", has_text="Known deviation from").first.inner_text().split("\n")))
                    target = page.locator("h1").first
                if kind == "req" and case == "none":
                    check(f"{label}: no deviation block", "Known deviation" not in body)
                if kind == "area" and case != "before":
                    start, end = body.find("Follows "), body.find("Use cases\n", body.find("Follows "))
                    say(label, "reads:", " | ".join(x for x in body[start:end].split("\n") if x.strip()))
                if kind == "single" and case != "before":
                    start = body.find("Standards followed")
                    end = body.find("Use case diagrams", start)
                    end = end if end > 0 else body.find("How to read", start)
                    say(label, "reads:", " | ".join(x for x in body[start:end].split("\n") if x.strip()))
                y = target.bounding_box()["y"] + page.evaluate("window.scrollY")
                page.evaluate(f"window.scrollTo(0, {max(0, y - (260 if kind == 'area' else 140))})")
                page.screenshot(path=str(S / f"{label}.png"))
                if case == "before":
                    continue
                # the links of the section
                if kind == "area":
                    ids = page.locator(".blist a.id").filter(has_text="SwRS-")
                    heading = page.locator("h2", has_text="Follows").first
                    links = heading.locator("a")
                    say(label, "standard link:", links.first.get_attribute("href"))
                    first = heading.evaluate("h => { let e = h.nextElementSibling.nextElementSibling; return e && e.classList.contains('blist') && h.nextElementSibling.tagName === 'P' ? [...e.querySelectorAll('a.id')].map(a => [a.textContent, a.href]) : [] }")
                    want = {"one": 1, "none": 0, "five": 5}[case]
                    good = len(first) == want
                    for text, href in first:
                        response = page.request.get(href)
                        good = good and response.status == 200 and f">{text}<" in response.text().replace(f"{text}</h1>", f">{text}<")
                    check(f"{label}: {want} requirement links open their page", good, first)
                    if first:
                        page.locator(f".blist a.id[href]", has_text=first[0][0]).first.click()
                        page.wait_for_load_state("load")
                        check(f"{label}: clicking {first[0][0]} shows the deviation", "Known deviation from" in page.inner_text("body"), page.url)
                if kind == "single":
                    hrefs = page.eval_on_selector_all("h2:has-text('Standards followed') ~ ul a[href^='#']", "a => a.map(x => x.getAttribute('href'))")
                    missing = [h for h in hrefs if not page.locator(f"[id='{h[1:]}']").count()]
                    check(f"{label}: in-page links have a target", not missing, f"missing {missing} of {hrefs}")
        page.close()
    browser.close()
server.shutdown()
say("FAILS:", len(FAILS), FAILS)
