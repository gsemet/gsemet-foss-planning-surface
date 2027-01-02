"""C2: for each path of the ten workspace use case pages, count the files under Tested by and Accepted by."""
import pathlib
import re
import sys

root = pathlib.Path(sys.argv[1])
pages = sorted(root.glob("StRS-MDOKFSTUDIO-WORK-*/index.html"))
total = bad = 0
for page in pages:
    html = page.read_text(encoding="utf-8")
    cells = []
    for row in html.split('<div class="path-row">')[1:]:
        sid = re.search(r'<span class="sid">(S\d+)</span>', row).group(1)
        counts = []
        for title in ("Tested by", "Accepted by"):
            found = re.search(rf"<h3>{title} <small>(\d+)</small></h3><ul class=\"files\">(.*?)</ul>", row, re.S)
            counts.append(found.group(2).count("<li>") if found else 0)
        total += 1
        bad += 0 in counts
        cells.append(f"{sid} {counts[0]}/{counts[1]}")
    print(page.parent.name[-8:], ", ".join(cells))
print(f"pages {len(pages)}, paths {total}, paths lacking a file in either column {bad}")
