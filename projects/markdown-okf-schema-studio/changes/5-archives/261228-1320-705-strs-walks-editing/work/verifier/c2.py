import re, sys, pathlib, html
root = pathlib.Path(sys.argv[1], "out/requirements-chunks/editing")
bad, total = [], 0
pages = sorted(p for p in root.glob("StRS-*") if p.is_dir())
for p in pages:
    s = (p / "index.html").read_text(encoding="utf-8")
    # one block per path heading "Path Sn: ..."
    heads = [(m.start(), m.group(1)) for m in re.finditer(r"Path (S\d+):", s)]
    cols = [(m.start(), m.group(1), int(m.group(2))) for m in re.finditer(r"(Tested by|Accepted by) <small>(\d+)</small>", s)]
    none = len(re.findall(r"(Tested by|Accepted by) <small>0</small>", s))
    if not (p.name[-3:] and heads):
        bad.append((p.name, "no path heading"))
    ids = sorted({h[1] for h in heads})
    total += len(ids)
    print(p.name, "paths", ids, [(c[1].split()[0], c[2]) for c in cols], "zero-columns", none)
print("pages", len(pages), "paths", total, "problems", bad)
