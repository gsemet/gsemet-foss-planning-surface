# Usage: python -I edit.py <file of replacements>; the file defines EDITS = [(path, old, new), ...]
# All replacements are checked before any file is written.
import sys

ns = {}
exec(open(sys.argv[1], encoding="utf-8").read(), ns)
texts, endings = {}, {}
for p, a, b in ns["EDITS"]:
    if p not in texts:
        s = open(p, encoding="utf-8", newline="").read()
        endings[p] = "\r\n" if "\r\n" in s else "\n"
        texts[p] = s.replace("\r\n", "\n")
    assert texts[p].count(a) == 1, (p, a, texts[p].count(a))
    texts[p] = texts[p].replace(a, b)
for p, t in texts.items():
    open(p, "w", encoding="utf-8", newline="").write(t.replace("\n", endings[p]))
print("edited", len(ns["EDITS"]))
