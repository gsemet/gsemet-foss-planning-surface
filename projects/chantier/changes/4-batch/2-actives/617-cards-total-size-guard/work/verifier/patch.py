import sys
from pathlib import Path

p = Path(sys.argv[1])
s = p.read_text("utf-8")
start, end = s.index("def measure(rev, folder):"), s.index("def disk(root, folder):")
new = '''SIZES: dict = {}


def measure(rev, folder):
    entries = [e.split("\\t", 1) for e in git("ls-tree", "-r", "-z", rev, "--", folder).decode().split("\\0") if e]
    shas = [meta.split()[2] for meta, _ in entries]
    missing = sorted(set(shas) - set(SIZES))
    if missing:
        out = subprocess.run(["git", "-C", str(wt), "cat-file", "--batch"], input="\\n".join(missing).encode() + b"\\n",
                             check=True, capture_output=True).stdout
        pos = 0
        for sha in missing:
            nl = out.index(b"\\n", pos)
            n = int(out[pos:nl].split()[2])
            SIZES[sha] = lf(out[nl + 1 : nl + 1 + n])
            pos = nl + 1 + n + 1
    return sum(SIZES[x] for x in shas), len(shas)


'''
p.write_text(s[:start] + new + s[end:], encoding="utf-8", newline="\n")
