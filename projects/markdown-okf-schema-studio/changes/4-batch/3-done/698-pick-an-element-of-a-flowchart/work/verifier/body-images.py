"""Download the images of the posted PR body and match each with a file of verifier/evidence/.

usage: python -I body-images.py <pr json> <evidence folder> <new empty download folder>
"""

import hashlib
import json
import pathlib
import re
import sys
import urllib.request

body = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))["body"]
evidence = {hashlib.sha256(p.read_bytes()).hexdigest(): p.name for p in pathlib.Path(sys.argv[2]).glob("*.png")}
out = pathlib.Path(sys.argv[3])
out.mkdir()
found = re.findall(r"!\[([^\]]*)\]\((https://[^)]+)\)", body)
unmatched = 0
for number, (alt, url) in enumerate(found, 1):
    with urllib.request.urlopen(url, timeout=60) as answer:
        data = answer.read()
        kind = answer.headers.get_content_type()
        status = answer.status
    (out / f"{number:02}.png").write_bytes(data)
    name = evidence.get(hashlib.sha256(data).hexdigest())
    unmatched += name is None
    print(f"{number:02} {status} {kind} {alt!r} -> {name}")
print(f"images: {len(found)}, not in evidence: {unmatched}")
