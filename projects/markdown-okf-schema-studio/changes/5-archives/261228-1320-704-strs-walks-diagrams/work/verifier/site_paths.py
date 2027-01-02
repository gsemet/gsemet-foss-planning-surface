import re, sys, pathlib
root = pathlib.Path(sys.argv[1]) / "requirements" / "diagrams"
total = tb = ab = 0
for page in sorted(root.glob("StRS-*/index.html")):
    text = page.read_text(encoding="utf-8")
    for row in text.split('<div class="path-row">')[1:]:
        sid = re.search(r'<span class="sid">(S\d+)</span>', row).group(1)
        cols = {}
        for title, body in re.findall(r'<section><h3>(Tested by|Accepted by)(.*?)</section>', row.split("<h2>")[0], re.S):
            cols[title] = [re.sub(r".*/blob/[0-9a-f]{40}/", "", h) for h in re.findall(r'href="([^"]+)"', body)]
        total += 1
        tb += bool(cols.get("Tested by"))
        ab += bool(cols.get("Accepted by"))
        print(page.parent.name, sid, "| tested:", ",".join(cols.get("Tested by", [])) or "-", "| accepted:", ",".join(cols.get("Accepted by", [])) or "-")
print(f"paths {total} tested {tb} accepted {ab}")
