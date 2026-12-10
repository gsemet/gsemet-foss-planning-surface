"""List, in headless Chrome, every crossing of text, box and line in docs SVGs, for a human to judge.

Wider than verifier/overlaps.py: also tight text (under 3 px from its box), box against box,
a line through a box, a line running along a box border, and a line close to a text.

Usage: python crossings.py <docs folder> <page folder> <profile folder> <name>...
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
const at = a => `[${Math.round(a.l)},${Math.round(a.t)} ${Math.round(a.r)},${Math.round(a.b)}]`;
const shown = e => !e.closest('defs');
const texts = [...svg.querySelectorAll('text')].filter(shown).map(e => {
  const x = rel(e.getBoundingClientRect()), h = x.b - x.t;
  return {l: x.l + 0.5, r: x.r - 0.5, t: x.t + h * 0.2, b: x.b - h * 0.18, s: e.textContent.trim(), e};
});
const rects = [...svg.querySelectorAll('rect')].filter(shown).map(e => ({...rel(e.getBoundingClientRect()), e}));
const meet = (a, b, m) => Math.min(a.r, b.r) - Math.max(a.l, b.l) > m && Math.min(a.b, b.b) - Math.max(a.t, b.t) > m;
const inside = (a, b) => a.l >= b.l - 0.5 && a.r <= b.r + 0.5 && a.t >= b.t - 0.5 && a.b <= b.b + 0.5;
const before = (a, b) => !!(a.compareDocumentPosition(b) & Node.DOCUMENT_POSITION_FOLLOWING);
const found = [];
texts.forEach((a, i) => {
  texts.slice(i + 1).forEach(b => { if (meet(a, b, 0.5)) found.push(`text/text: "${a.s}" X "${b.s}"`); });
  rects.forEach(c => {
    if (!meet(a, c, 0.5)) {
      const dx = Math.max(c.l - a.r, a.l - c.r), dy = Math.max(c.t - a.b, a.t - c.b);
      if (Math.max(dx, dy) < 2.5) found.push(`close outside (${Math.max(dx, dy).toFixed(1)} px): "${a.s}" ${at(a)} box ${at(c)}`);
      return;
    }
    if (before(a.e, c.e)) { found.push(`box over text: "${a.s}" ${at(c)}`); return; }
    if (!inside(a, c)) { found.push(`text/box edge: "${a.s}" ${at(a)} box ${at(c)}`); return; }
    const gap = Math.min(a.l - c.l, c.r - a.r);
    if (gap < 3) found.push(`tight text (${gap.toFixed(1)} px): "${a.s}" box ${at(c)}`);
  });
  if (a.l < 0 || a.t < 0 || a.r > o.width || a.b > o.height) found.push(`outside canvas: "${a.s}"`);
});
rects.forEach((a, i) => {
  if (a.l < -0.5 || a.t < -0.5 || a.r > o.width + 0.5 || a.b > o.height + 0.5) found.push(`box outside canvas: ${at(a)}`);
  rects.slice(i + 1).forEach(b => {
    if (meet(a, b, 2) && !inside(a, b) && !inside(b, a)) found.push(`box/box: ${at(a)} X ${at(b)}`);
  });
});
const opaque = rects.filter(c => getComputedStyle(c.e).fill !== 'none');
[...svg.querySelectorAll('path,line,polyline,polygon')].filter(shown).forEach(p => {
  const n = p.getTotalLength(), m = p.getScreenCTM();
  const name = (p.getAttribute('d') || p.getAttribute('points')
    || `${p.getAttribute('x1')},${p.getAttribute('y1')} ${p.getAttribute('x2')},${p.getAttribute('y2')}`).slice(0, 60);
  const pts = [];
  for (let d = 0; d <= n; d += 1) {
    const q = p.getPointAtLength(d).matrixTransform(m);
    pts.push({x: q.x - o.left, y: q.y - o.top});
  }
  // The opaque boxes painted after the line hide it: each point keeps those over it.
  const later = opaque.filter(c => before(p, c.e));
  pts.forEach(q => { q.over = later.filter(c => q.x > c.l && q.x < c.r && q.y > c.t && q.y < c.b); });
  texts.forEach(a => {
    if (pts.some(({x, y, over}) => x > a.l - 2 && x < a.r + 2 && y > a.t - 2 && y < a.b + 2
        && !(before(p, a.e) && over.some(c => before(c.e, a.e)))))
      found.push(`line at text: <${name}> "${a.s}" ${at(a)}`);
  });
  rects.forEach(c => {
    const through = pts.filter(({x, y, over}) => x > c.l + 3 && x < c.r - 3 && y > c.t + 3 && y < c.b - 3 && !over.length);
    const whole = pts.every(({x, y}) => x >= c.l - 1 && x <= c.r + 1 && y >= c.t - 1 && y <= c.b + 1);
    if (through.length > 2 && !whole) found.push(`line through box: <${name}> ${at(c)}`);
    const along = pts.filter(({x, y, over}) => !over.length && (
      ((Math.abs(x - c.l) < 2 || Math.abs(x - c.r) < 2) && y > c.t + 4 && y < c.b - 4) ||
      ((Math.abs(y - c.t) < 2 || Math.abs(y - c.b) < 2) && x > c.l + 4 && x < c.r - 4)));
    if (along.length > 12) found.push(`line along box border: <${name}> ${at(c)}`);
  });
});
document.getElementById('out').textContent = 'JSON:' + JSON.stringify([...new Set(found)]) + ':END';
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
            "--window-size=2000,2400",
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
    docs, pages, profile = (pathlib.Path(p).resolve() for p in sys.argv[1:4])
    pages.mkdir(parents=True, exist_ok=True)
    for name in sys.argv[4:]:
        found = measure(docs / f"{name}.svg", pages / f"{name}.html", profile)
        print(f"== {name}: {len(found)}")
        for item in found:
            print(f"  {item}")


if __name__ == "__main__":
    main()
