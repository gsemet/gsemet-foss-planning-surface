# Usage: python -I edit.py <file of replacements>; the file defines EDITS = [(path, old, new), ...]
import sys

ns = {}
exec(open(sys.argv[1], encoding="utf-8").read(), ns)
for p, a, b in ns["EDITS"]:
    s = open(p, encoding="utf-8", newline="").read()
    nl = "\r\n" if "\r\n" in s else "\n"
    t = s.replace("\r\n", "\n")
    assert t.count(a) == 1, (p, a, t.count(a))
    open(p, "w", encoding="utf-8", newline="").write(t.replace(a, b).replace("\n", nl))
print("edited", len(ns["EDITS"]))
