"""Fetch the images the posted PR body shows, and match each with a capture of this work folder.

usage: python -I desc_images.py <work folder> <new empty download folder>
"""

import hashlib
import html
import pathlib
import re
import subprocess
import sys
import urllib.request

work = pathlib.Path(sys.argv[1])
out = pathlib.Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=False)

body = subprocess.run(
    ["gh", "api", "repos/gsemet/chantier/pulls/727",
     "-H", "Accept: application/vnd.github.full+json", "--jq", ".body_html"],
    check=True, capture_output=True, encoding="utf-8",
).stdout

known = {}
for folder in (work / "verifier" / "evidence" / "before", work / "verifier" / "evidence" / "after"):
    for png in folder.glob("*.png"):
        known.setdefault(hashlib.sha256(png.read_bytes()).hexdigest(), []).append(f"{folder.name}/{png.name}")

for tag in re.findall(r"<img [^>]*>", body):
    src = html.unescape(re.search(r'src="([^"]+)"', tag).group(1))
    alt = re.search(r'alt="([^"]*)"', tag).group(1)
    name = re.sub(r"[^a-z0-9-]", "_", alt.lower())
    with urllib.request.urlopen(src, timeout=60) as answer:
        data = answer.read()
        status, kind = answer.status, answer.headers.get("content-type")
    (out / f"{name}.png").write_bytes(data)
    digest = hashlib.sha256(data).hexdigest()
    print(alt, status, kind, len(data), digest[:12], "=", known.get(digest, "NO MATCH"))
