"""Verifier read of the trust use case pages: the files listed under "Tested by" and "Accepted by" for every path.

Usage: python -I site_paths.py <folder holding the trust StRS pages> [file name of a page]
The folder is out/requirements-chunks/trust or its counterpart in the built site. Reads only.
"""
import pathlib
import re
import sys

root = pathlib.Path(sys.argv[1])
total = bare = 0
for page in sorted(root.glob("StRS-MDOKFSTUDIO-TRUST-*")):
    file = page / "index.html" if page.is_dir() else page
    html = file.read_text(encoding="utf-8")
    html = html.split('<h2>Paths', 1)[1].split('<h2>Behaviours', 1)[0]
    for number, row in enumerate(html.split('<div class="path-row">')[1:], 1):
        total += 1
        found = []
        for heading in ("Tested by", "Accepted by"):
            part = re.search(rf"<h3>{heading}\b(.*?)(?=<h3>|</section>|$)", row, re.S)
            files = re.findall(r'href="[^"]*/blob/[0-9a-f]{40}/([^"#]+)', part.group(1)) if part else []
            bare += not files
            found.append(f"{heading}: {files or 'NONE'}")
        print(f"{page.stem} path {number}: {'; '.join(found)}")
print(f"{total} paths, {bare} empty lists")
