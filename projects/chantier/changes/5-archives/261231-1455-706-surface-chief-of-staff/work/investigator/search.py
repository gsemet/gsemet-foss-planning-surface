# C1 / C32 search: old name over lines, joined strings and comment marks; CoS; chief alone.
import re, subprocess, sys, collections
root = sys.argv[1]
mode = sys.argv[2] if len(sys.argv) > 2 else "name"
files = subprocess.run(["git", "-C", root, "ls-files", "-z"], capture_output=True, check=True).stdout.decode().split("\0")
# separator: -, _, space; or a line break with indent, comment marks, quotes, concatenation signs
SEP = r"""(?:[-_ \t\u00a0]|["'`+\\]*\r?\n[ \t]*(?:(?:\#|//|/\*|\*|>|\||<!--|--)[ \t]*)*(?:[fbr]{0,2}["'`+])?[ \t]*|["'`][ \t]*\+?[ \t]*["'`]|\\n|</tspan>\s*<tspan[^>]*>|</text>\s*<text[^>]*>)*"""
NAME = re.compile(r"chiefs?" + SEP + r"of" + SEP + r"staff", re.I)
COS = re.compile(r"(?<![A-Za-z0-9])[Cc][Oo][Ss](?![A-Za-z0-9])|(?<=[a-z])Co[Ss](?![a-z])|(?<![A-Za-z])CoS(?=[A-Z])")
CHIEF = re.compile(r"(?<![A-Za-z])chiefs?(?![A-Za-z])", re.I)
def texts():
    for f in files:
        if not f: continue
        try: t = open(root + "/" + f, encoding="utf-8").read()
        except (UnicodeDecodeError, FileNotFoundError, IsADirectoryError): continue
        yield f, t
out = collections.defaultdict(list)
for f, t in texts():
    if mode == "name":
        for m in NAME.finditer(t):
            out[f].append((t.count("\n", 0, m.start()) + 1, m.group(0)))
    elif mode == "cos":
        for m in COS.finditer(t):
            line = t.count("\n", 0, m.start()) + 1
            out[f].append((line, t.split("\n")[line-1].strip()[:150]))
    elif mode == "chief":
        spans = [m.span() for m in NAME.finditer(t)]
        for m in CHIEF.finditer(t):
            if any(a <= m.start() < b for a, b in spans): continue
            line = t.count("\n", 0, m.start()) + 1
            out[f].append((line, t.split("\n")[line-1].strip()[:150]))
    elif mode == "names":
        pass
if mode == "names":
    for f in files:
        if re.search(r"chief|(?<![a-z])cos(?![a-z])", f, re.I): print(f)
    sys.exit()
show = sys.argv[3] if len(sys.argv) > 3 else "count"
flt = re.compile(sys.argv[4]) if len(sys.argv) > 4 else None
tot = 0; split = 0
for f, hits in sorted(out.items()):
    if flt and not flt.search(f): continue
    tot += len(hits)
    sp = [h for h in hits if mode == "name" and "\n" in h[1]]
    split += len(sp)
    if show == "count": print(f"{len(hits):4d} {len(sp):3d} {f}")
    elif show == "split":
        for l, s in sp: print(f"{f}:{l}: {s!r}")
    elif show == "forms":
        pass
    else:
        for l, s in hits: print(f"{f}:{l}: {s!r}" if mode == "name" else f"{f}:{l}: {s}")
if show == "forms":
    c = collections.Counter(s for f, h in out.items() if not flt or flt.search(f) for _, s in h)
    for s, n in c.most_common(): print(n, repr(s))
print("TOTAL", tot, "split", split, "files", len([f for f in out if not flt or flt.search(f)]))
