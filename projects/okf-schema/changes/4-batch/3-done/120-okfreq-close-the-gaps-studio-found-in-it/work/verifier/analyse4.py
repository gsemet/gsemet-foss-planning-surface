import re, sys, difflib, json
from pathlib import Path
S = Path(sys.argv[1])
STAMP = re.compile(r"\d{4}-\d\d-\d\dT[\d:.]+\+00:00")
def files(d): return {p.relative_to(S/d).as_posix(): STAMP.sub("<time>", p.read_bytes().decode("utf-8")) for p in (S/d).rglob("*") if p.is_file()}
b, h = files("out-base-chunks"), files("out-head-chunks")
print("same file set:", set(b) == set(h))
print("byte-equal (time normalised):", [n for n in b if b[n] == h[n]])
print("differ:", [n for n in b if b[n] != h[n]])
print("search-index.js equal:", b["search-index.js"] == h["search-index.js"])
links = lambda t: re.findall(r'href="([^"]+)"', t)
print("every href equal in every body:", all(links(b[n]) == links(h[n]) for n in b if n.endswith(".html")) )
for n in b:
    if n.endswith(".html") and b[n] != h[n]:
        sm = difflib.SequenceMatcher(None, b[n], h[n], autojunk=False)
        ops = [(t, b[n][i1:i2][:70], h[n][j1:j2][:70]) for t, i1, i2, j1, j2 in sm.get_opcodes() if t != "equal"]
        print("==", n, len(ops), "edits"); [print("  ", o) for o in ops[:6]]
