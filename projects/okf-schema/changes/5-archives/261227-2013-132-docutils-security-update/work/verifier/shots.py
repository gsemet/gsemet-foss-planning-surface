"""C5: serve both sites over http://localhost and compare what Chromium draws.

For each listed page: the full page is captured in memory and compared pixel by pixel, the
position of every element is compared, and the top of the page, base and head side by side,
is written to <work>/verifier/evidence/. Then each changed link is followed on both sites.
"""

from __future__ import annotations

import functools
import io
import sys
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw
from playwright.sync_api import sync_playwright

sys.path.insert(0, str(Path(__file__).resolve().parent))
import dom  # noqa: E402

WORK = Path(__file__).resolve().parents[1]
EVIDENCE = WORK / "verifier" / "evidence"
REPORT_PAGE = "requirements-report/okfreq/StRS-OKFSCHEMA-OKFREQ-001/index.html"
PAGES = [
    ("index.html", "light"),
    ("reference/api.html", "light"),
    ("reference/cli.html", "light"),
    ("tutorials/okfreq-traceability.html", "light"),
    ("explanation/okfreq-coverage-boundaries.html", "light"),
    ("requirements-report/index.html", "light"),
    ("requirements-report/index.html", "dark"),
    (REPORT_PAGE, "light"),
    (REPORT_PAGE, "dark"),
]
GEOMETRY = """() => [...document.body.querySelectorAll('*')]
  .filter(e => !['SECTION','SCRIPT','STYLE'].includes(e.tagName) && !e.closest('svg[id^="mermaid"]'))
  .map(e => { const r = e.getBoundingClientRect();
    return [e.tagName, Math.round(r.x), Math.round(r.y + scrollY), Math.round(r.width), Math.round(r.height)].join(' '); })"""


# The default backlog of 5 refuses a browser's parallel requests on Windows now and then.
ThreadingHTTPServer.request_queue_size = 128


class Quiet(SimpleHTTPRequestHandler):
    def log_message(self, *args) -> None:
        pass


def serve(folder: Path) -> ThreadingHTTPServer:
    server = ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(folder)))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server


def capture(browser, port: int, page_name: str, theme: str) -> dict:
    context = browser.new_context(viewport={"width": 1280, "height": 900}, color_scheme=theme)
    page = context.new_page()
    problems: list[str] = []
    page.on("pageerror", lambda e: problems.append(f"pageerror {e}"))
    page.on("requestfailed", lambda r: problems.append(f"requestfailed {r.url.split('/', 3)[3]} {r.failure}"))
    page.on("response", lambda r: r.status >= 400 and problems.append(f"{r.status} {r.url.split('/', 3)[3]}"))
    page.goto(f"http://localhost:{port}/{page_name}", wait_until="networkidle")
    if page.locator(".mermaid").count():
        page.wait_for_function("() => [...document.querySelectorAll('.mermaid')].every(m => m.querySelector('svg'))")
    page.evaluate("() => document.fonts.ready")
    page.wait_for_timeout(1500)
    images = page.evaluate("() => [...document.images].map(i => [i.complete && i.naturalWidth > 0, i.alt])")
    result = {
        "top": page.screenshot(animations="disabled"),
        "full": page.screenshot(full_page=True, animations="disabled"),
        "geometry": page.evaluate(GEOMETRY),
        "mermaid": page.locator(".mermaid svg").count(),
        "images": (len(images), sum(ok for ok, _ in images), [alt for _, alt in images]),
        "background": page.evaluate("() => getComputedStyle(document.body).backgroundColor"),
        "problems": problems,
    }
    context.close()
    return result


def side_by_side(left: bytes, right: bytes, labels: tuple[str, str], target: Path) -> None:
    a, b = Image.open(io.BytesIO(left)).convert("RGB"), Image.open(io.BytesIO(right)).convert("RGB")
    sheet = Image.new("RGB", (a.width + b.width + 24, max(a.height, b.height) + 36), (220, 0, 120))
    draw = ImageDraw.Draw(sheet)
    draw.text((10, 10), labels[0], fill="white", font_size=18)
    draw.text((a.width + 34, 10), labels[1], fill="white", font_size=18)
    sheet.paste(a, (0, 36))
    sheet.paste(b, (a.width + 24, 36))
    sheet.save(target, optimize=True)


def difference(left: bytes, right: bytes):
    a, b = Image.open(io.BytesIO(left)).convert("RGB"), Image.open(io.BytesIO(right)).convert("RGB")
    if a.size != b.size:
        return f"sizes {a.size} {b.size}", None
    box = ImageChops.difference(a, b).getbbox()
    return ("identical" if box is None else f"differs in box {box}"), box


def anchors(browser, ports: dict, python: str) -> None:
    """Follow each changed link on both sites: where does the window end up?"""
    base_dir = dom.SITE / f"{python}-base"
    pairs = set()
    for path in base_dir.rglob("*.html"):
        name = path.relative_to(base_dir).as_posix()
        a = [n.attrs["href"] for n in dom.parse(path).walk() if "href" in n.attrs]
        b = [n.attrs["href"] for n in dom.parse(dom.SITE / f"{python}-head" / name).walk() if "href" in n.attrs]
        if name == "changelog.html":
            continue
        for x, y in zip(a, b, strict=True):
            if x != y:
                file = x.split("#")[0]
                target = (Path(name).parent / file).as_posix() if file else name
                pairs.add((target, x.split("#")[1], y.split("#")[1]))
    context = browser.new_context(viewport={"width": 1280, "height": 900}, color_scheme="light")
    page = context.new_page()

    def land(port: int, target: str, fragment: str) -> int:
        page.goto("about:blank")
        page.goto(f"http://localhost:{port}/{target}#{fragment}", wait_until="load")
        page.wait_for_timeout(150)
        return page.evaluate("() => Math.round(scrollY)")

    moved, old_moved, offsets = [], [], []
    for target, old, new in sorted(pairs):
        before = land(ports["base"], target, old)
        after = land(ports["head"], target, new)
        kept = land(ports["head"], target, old)
        offsets.append(before)
        if before != after:
            moved.append((target, old, new, before, after))
        if before != kept:
            old_moved.append((target, old, before, kept))
    print("distinct changed link targets followed:", len(pairs), "| with a scroll of 0:", offsets.count(0))
    print("new anchor lands elsewhere than the old link did:", len(moved), moved[:12])
    print("old anchor on head lands elsewhere:", len(old_moved), old_moved[:12])
    context.close()


def main() -> None:
    python = sys.argv[1]
    EVIDENCE.mkdir(parents=True, exist_ok=True)
    servers = {rev: serve(dom.SITE / f"{python}-{rev}") for rev in ("base", "head")}
    ports = {rev: s.server_address[1] for rev, s in servers.items()}
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for name, theme in PAGES:
            a = capture(browser, ports["base"], name, theme)
            b = capture(browser, ports["head"], name, theme)
            again = capture(browser, ports["base"], name, theme)
            full, box = difference(a["full"], b["full"])
            top, _ = difference(a["top"], b["top"])
            noise, _ = difference(a["full"], again["full"])
            noise_top, _ = difference(a["top"], again["top"])
            top_again, _ = difference(b["top"], again["top"])
            geometry = [(i, x, y) for i, (x, y) in enumerate(zip(a["geometry"], b["geometry"])) if x != y]
            slug = name.replace("/index.html", "-index").replace(".html", "").replace("/", "-")
            slug = slug.replace("requirements-report-okfreq-StRS-OKFSCHEMA-OKFREQ-001-index", "requirement-page")
            side_by_side(
                a["top"],
                b["top"],
                (f"base 6d01bc2  py{python}  {name}  {theme}", f"head b4d4682  py{python}"),
                EVIDENCE / f"py{python}-{slug}-{theme}.png",
            )
            if box:
                region = (max(box[0] - 500, 0), box[1] - 30, min(box[2] + 350, 1280), box[3] + 30)
                crops = []
                for shot in (a["full"], b["full"]):
                    buffer = io.BytesIO()
                    Image.open(io.BytesIO(shot)).crop(region).save(buffer, "PNG")
                    crops.append(buffer.getvalue())
                side_by_side(*crops, (f"base 6d01bc2 py{python}", "head b4d4682"), EVIDENCE / f"py{python}-{slug}-{theme}-diff.png")
            height = Image.open(io.BytesIO(b["full"])).size[1]
            print(
                f"{name} [{theme}] height {height}\n   full page: {full}; top: {top}; base against itself: {noise}; top base against itself: {noise_top}; top head against 2nd base: {top_again}\n"
                f"   elements {len(a['geometry'])}/{len(b['geometry'])}, moved or resized: {len(geometry)} {geometry[:6]}\n"
                f"   images {a['images'][:2]} / {b['images'][:2]} alt same: {a['images'][2] == b['images'][2]}; "
                f"mermaid svg {a['mermaid']}/{b['mermaid']}; background {a['background']} / {b['background']}\n"
                f"   problems base {a['problems']}\n   problems head {b['problems']}"
            )
        anchors(browser, ports, python)
        browser.close()
    for server in servers.values():
        server.shutdown()


if __name__ == "__main__":
    main()
