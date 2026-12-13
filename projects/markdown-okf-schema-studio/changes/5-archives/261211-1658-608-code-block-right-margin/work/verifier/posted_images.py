"""Download the images of the rendered PR body and compare them with the evidence files.

Usage: python -I posted_images.py <body.html> <download dir> <evidence dir>
"""

import hashlib
import html
import pathlib
import re
import sys
import urllib.request

body_path, out_dir, evidence = (pathlib.Path(a) for a in sys.argv[1:4])
body = body_path.read_text(encoding="utf-8")
known = {hashlib.sha256(p.read_bytes()).hexdigest(): p.name for p in evidence.glob("*.png")}

images = re.findall(r"<img\b[^>]*>", body)
print("img tags:", len(images))
for index, tag in enumerate(images):
    alt = html.unescape(re.search(r'alt="([^"]*)"', tag).group(1))
    src = html.unescape(re.search(r'src="([^"]*)"', tag).group(1))
    with urllib.request.urlopen(src, timeout=60) as response:
        status, kind, data = response.status, response.headers.get_content_type(), response.read()
    (out_dir / f"posted-{index}.png").write_bytes(data)
    digest = hashlib.sha256(data).hexdigest()
    print(index, alt, status, kind, len(data), "=", known.get(digest, "NO EVIDENCE MATCH"))

print("headings:", [re.sub(r"<[^>]+>", "", h).strip() for h in re.findall(r"<h2[^>]*>(.*?)</h2>", body, re.S)])
print("tables:", body.count("<table"), "mermaid:", body.count("mermaid"), "checked:", len(re.findall(r'<input[^>]*checked', body)), "boxes:", body.count('type="checkbox"'))
