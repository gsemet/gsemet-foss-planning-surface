"""Measure, in headless Chrome, text that overlaps text, a box border or a line in docs SVGs.

Usage: python overlaps.py <head docs> <base docs> <page folder> <profile folder> <name>...

Prints, per drawing, the findings at the head that the base does not have ("new"), and
those both have ("on base too"). Glyph boxes are the browser's line boxes, trimmed.
"""

import html
import json
import pathlib
import re
import subprocess
import sys

CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

SCRIPT = r"""
const svg = document.querySelector('svg');
const o = svg.getBoundingClientRect();
const rel = r => ({l: r.left - o.left, t: r.top - o.top, r: r.right - o.left, b: r.bottom - o.top});
const texts = [...svg.querySelectorAll('text')].map(e => {
  const x = rel(e.getBoundingClientRect()), h = x.b - x.t;
  return {l: x.l + 1, r: x.r - 1, t: x.t + h * 0.2, b: x.b - h * 0.2, s: e.textContent.trim(), e};
});
const rects = [...svg.querySelectorAll('rect')].filter(e => !e.closest('defs'))
  .map(e => ({...rel(e.getBoundingClientRect()), e}));
const meet = (a, b) => Math.min(a.r, b.r) - Math.max(a.l, b.l) > 1 && Math.min(a.b, b.b) - Math.max(a.t, b.t) > 1;
const inside = (a, b) => a.l >= b.l - 0.5 && a.r <= b.r + 0.5 && a.t >= b.t - 0.5 && a.b <= b.b + 0.5;
const before = (a, b) => !!(a.compareDocumentPosition(b) & Node.DOCUMENT_POSITION_FOLLOWING);
const found = new Set();
texts.forEach((a, i) => {
  texts.slice(i + 1).forEach(b => { if (meet(a, b)) found.add(`text/text: "${a.s}" X "${b.s}"`); });
  rects.forEach(c => {
    if (!meet(a, c)) return;
    if (before(a.e, c.e)) found.add(`box painted over text: "${a.s}"`);
    else if (!inside(a, c)) found.add(`text/box edge: "${a.s}"`);
  });
  if (a.l < 0 || a.t < 0 || a.r > o.width || a.b > o.height) found.add(`outside canvas: "${a.s}"`);
});
const hidden = (p, a, x, y) => before(a.e, p) === false && rects.some(c => before(p, c.e) && before(c.e, a.e)
  && x >= c.l && x <= c.r && y >= c.t && y <= c.b && getComputedStyle(c.e).fill !== 'none');
[...svg.querySelectorAll('path,line')].filter(e => !e.closest('defs')).forEach(p => {
  const n = p.getTotalLength(), m = p.getScreenCTM();
  for (let d = 0; d <= n; d += 1.5) {
    const q = p.getPointAtLength(d).matrixTransform(m);
    const x = q.x - o.left, y = q.y - o.top;
    texts.forEach(a => {
      if (x > a.l + 1 && x < a.r - 1 && y > a.t + 1 && y < a.b - 1 && !hidden(p, a, x, y))
        found.add(`visible line through text: "${a.s}"`);
    });
  }
});
document.getElementById('out').textContent = 'JSON:' + JSON.stringify([...found]) + ':END';
"""


def measure(svg: pathlib.Path, page: pathlib.Path, profile: pathlib.Path) -> list[str]:
    source = re.sub(r"<\?xml[^>]*\?>", "", svg.read_text(encoding="utf-8"))
    page.write_text(
        "<!doctype html><meta charset='utf-8'><style>body{margin:0}svg{display:block}</style>"
        f"{source}<pre id='out'></pre><script>{SCRIPT}</script>",
        encoding="utf-8",
    )
    run = subprocess.run(
        [
            CHROME,
            "--headless=new",
            "--disable-gpu",
            "--no-first-run",
            "--force-device-scale-factor=1",
            f"--user-data-dir={profile}",
            "--window-size=2000,2000",
            "--dump-dom",
            page.as_uri(),
        ],
        check=False,
        capture_output=True,
        timeout=90,
    )
    dom = run.stdout.decode("utf-8", "replace")
    match = re.search(r"JSON:(\[.*?\]):END", dom, re.S)
    if not match:
        raise SystemExit(f"{svg.name}: no measure")
    return json.loads(html.unescape(match.group(1)))


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    head, base, pages, profile = (pathlib.Path(p).resolve() for p in sys.argv[1:5])
    pages.mkdir(parents=True, exist_ok=True)
    for name in sys.argv[5:]:
        now = measure(head / f"{name}.svg", pages / f"{name}-head.html", profile)
        was = set(measure(base / f"{name}.svg", pages / f"{name}-base.html", profile))
        print(f"== {name}: {len(now)} at head, {len(was)} on base")
        for item in sorted(now):
            print(f"  {'on base too' if item in was else 'NEW'}  {item}")


if __name__ == "__main__":
    main()
