"""Read the built use case pages: per path, the files listed under Tested by and Accepted by.

usage: python -I site_columns.py <built site>
"""

import re
import sys
from pathlib import Path

site = Path(sys.argv[1]) / "requirements" / "delivery"
total = good = 0
for page in sorted(site.glob("StRS-*/index.html")):
    html = page.read_text(encoding="utf-8")
    for row in html.split('<div class="path-row">')[1:]:
        sid = re.search(r'class="sid">(S\d+)<', row)[1]
        columns = {}
        for heading in ("Tested by", "Accepted by"):
            section = re.search(rf"<h3>{heading} <small>(\d+)</small></h3>(.*?)</section>", row, re.S)
            files = [re.sub(r"<[^>]+>", "", item) for item in re.findall(r"<li>(.*?)</li>", section[2], re.S)] if section else []
            columns[heading] = files
        total += 1
        good += all(columns.values())
        print(f"{page.parent.name}#{sid}: Tested by {columns['Tested by']} | Accepted by {columns['Accepted by']}")
print(f"paths on the pages: {total}, with both columns filled: {good}")
