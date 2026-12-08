"""Description pass: the posted body's images against the head's renders, and its rendered form.

Usage: python -I description_pass.py <posted-body.md> <body.html> <download dir> <renders dir>
"""

import hashlib
import re
import sys
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

body_md, body_html, out, renders = (Path(a) for a in sys.argv[1:5])
text = body_md.read_text(encoding="utf-8")


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()[:16]


images = re.findall(r"!\[([^\]]+)\]\((https://github\.com/user-attachments/assets/[0-9a-f-]+)\)", text)
print(f"images in the body: {len(images)}, distinct urls: {len({u for _, u in images})}")
print(f"renders in {renders.name}: {len(list(renders.glob('*.png')))}")
print("alt names == render names:", sorted(a for a, _ in images) == sorted(p.stem for p in renders.glob("*.png")))
for alt, url in images:
    request = urllib.request.Request(url, headers={"User-Agent": "verifier"})
    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            data = response.read()
            status = response.status
            kind = response.headers.get("Content-Type")
    except Exception as error:  # report, do not hide
        print(f"{alt}: FETCH FAILED {error}")
        continue
    (out / f"{alt}.png").write_bytes(data)
    local = (renders / f"{alt}.png").read_bytes()
    print(f"{alt}: {status} {kind} posted={digest(data)} render={digest(local)} same={data == local}")


class Shape(HTMLParser):
    def __init__(self):
        super().__init__()
        self.count = {}
        self.heads = []
        self.inside = None
        self.depth = 0
        self.checks = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.count[tag] = self.count.get(tag, 0) + 1
        if tag in ("h2", "summary"):
            self.inside = tag
        if tag == "details":
            self.depth += 1
        if tag == "input" and a.get("type") == "checkbox":
            self.checks.append("checked" in a)

    def handle_endtag(self, tag):
        if tag == self.inside:
            self.inside = None
        if tag == "details":
            self.depth -= 1

    def handle_data(self, data):
        if self.inside and data.strip():
            self.heads.append(f"{self.inside}{' (fold)' if self.depth else ''}: {data.strip()}")


shape = Shape()
html = body_html.read_text(encoding="utf-8")
shape.feed(html)
print("html tags:", {t: shape.count.get(t, 0) for t in ("h2", "table", "tr", "img", "details", "summary", "ul", "li", "input")})
print("\n".join(shape.heads))
print("checkboxes checked:", shape.checks)
print("mermaid block in html:", "mermaid" in html)
print("STALE in body:", "STALE" in text, "| UNVERIFIED in body:", "UNVERIFIED" in text)
