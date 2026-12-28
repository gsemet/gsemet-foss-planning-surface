"""Read the built requirements pages: the tests of every path of the preview use cases (C2, C15)."""
import pathlib
import re
import sys
from html import unescape

root = pathlib.Path(sys.argv[1])
pages = sorted(root.glob("StRS-MDOKFSTUDIO-PREVIEW-*/index.html"))
paths = tested = accepted = 0
for page in pages:
    html = page.read_text(encoding="utf-8")
    for row in re.split(r'<div class="path-row">', html)[1:]:
        sid = re.search(r'<span class="sid">(S\d+)</span>', row).group(1)
        columns = {}
        for title, body in re.findall(r"<section><h3>(Tested by|Accepted by) <small>\d+</small></h3>(.*?)</section>", row, re.S):
            columns[title] = sorted({unescape(u).split("/blob/", 1)[1].split("/", 1)[1].split("#")[0] for u in re.findall(r'<li><a href="([^"]+)"', body)})
        paths += 1
        tested += bool(columns.get("Tested by"))
        accepted += bool(columns.get("Accepted by"))
        print(page.parent.name[-3:], sid, "| T:", ", ".join(columns.get("Tested by", [])) or "NONE", "| A:", ", ".join(columns.get("Accepted by", [])) or "NONE")
print(f"pages {len(pages)}, paths {paths}, with a file under Tested by {tested}, with a file under Accepted by {accepted}")

text = re.sub(r"<[^>]+>", " ", (root / "StRS-MDOKFSTUDIO-PREVIEW-003" / "index.html").read_text(encoding="utf-8"))
raw = (root / "StRS-MDOKFSTUDIO-PREVIEW-003" / "index.html").read_text(encoding="utf-8")
for phrase in [
    "status region says that the preview is stale, with the reason",
    "The last good page stays, marked stale, with the reason",
    "Last good page stays, marked stale, with the reason",
    "the last good page, marked stale, with the reason, when a later render fails",
    "Last good page stays, diagnostics listed",
    "The last good page stays with the diagnostics listed",
    "the last good page with its diagnostics",
    "status region lists each diagnostic while",
]:
    flat = " ".join(unescape(text).split())
    print(f"{phrase!r}: text {flat.count(phrase)}, raw html {unescape(raw).count(phrase)}")
