# Records a swept SwRS in coder/r2.md. Stdin Python: DONE = [ids], CORR = [rows], GAPS = [rows], COUNT = number of new gaps.
import re, sys
p = sys.argv[1]
s = open(p, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in s else "\n"
s = s.replace("\r\n", "\n")
g = {}
exec(sys.stdin.read(), g)
if g.get("DONE"):
    s = re.sub(r"(Progress \(SwRS read in full\): .*?)\.\n", lambda m: m.group(1) + ", " + ", ".join(g["DONE"]) + ".\n", s, count=1)
if g.get("CORR"):
    s = s.replace("\n\n### Gaps found", "\n" + "\n".join(g["CORR"]) + "\n\n### Gaps found", 1)
def total(m):
    return "\n".join(g.get("GAPS", [])) + ("\n" if g.get("GAPS") else "") + "\nGap count so far: %d." % (int(m.group(1)) + g.get("COUNT", 0))
s = re.sub(r"\nGap count so far: (\d+)\.", total, s, count=1)
open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))
print(re.search(r"Progress.*", s).group(0), re.search(r"Gap count.*", s).group(0))
