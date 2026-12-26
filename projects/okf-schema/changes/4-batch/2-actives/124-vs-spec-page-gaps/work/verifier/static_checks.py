"""Independent checks of C1, C2, C3, C6, C11 (does not import the change's tests)."""

import re
import subprocess
import sys
from pathlib import Path

WT = Path(sys.argv[1])
PAGE = "docs/source/reference/okf-schema-vs-spec.md"


def read(rel: str) -> str:
    return (WT / rel).read_text(encoding="utf-8")


def base(rel: str) -> str:
    return subprocess.run(
        ["git", "-C", str(WT), "show", f"origin/main:{rel}"],
        capture_output=True,
        check=True,
    ).stdout.decode("utf-8")


def squash(text: str) -> str:
    return " ".join(text.split())


page, okf = read(PAGE), read("skills/okf-schema/references/okf-v0.3.md")


def split_fences(text):
    """Return (outside lines, fenced blocks)."""
    out, blocks, cur, fence, indent = [], [], [], "", 0
    for line in text.split("\n"):
        m = re.match(r"(\s*)(`{3,}|~{3,})(.*)$", line)
        if fence:
            if m and m.group(2).startswith(fence) and not m.group(3).strip():
                blocks.append("\n".join(cur))
                fence, cur = "", []
            else:
                cur.append(line[indent:])
            out.append("")
        elif m:
            indent, fence = len(m.group(1)), m.group(2)
            cur = [m.group(3).strip()]
            out.append("")
        else:
            out.append(line)
    return out, blocks


# numbered sections of OKF, headings outside fences only
okf_out, _ = split_fences(okf)
okf_lines = okf.split("\n")
heads = [(i, len(m[1]), m[2]) for i, l in enumerate(okf_out) if (m := re.match(r"(#{1,6}) (.*)", l))]
sections = {}
for n, (i, lv, title) in enumerate(heads):
    m = re.match(r"(?:Appendix )?((?:\d+|[AB])(?:\.\d+)*)[.:]? ", title)
    if m:
        end = next((j for j, l2, _ in heads[n + 1 :] if l2 <= lv), len(okf_lines))
        sections[m[1]] = (title, "\n".join(okf_lines[i:end]))

print("== C1 quotations")
out, _ = split_fences(page)
i = 0
count = 0
while i < len(out):
    if out[i].startswith(">"):
        j = i
        while j < len(out) and out[j].startswith(">"):
            j += 1
        count += 1
        quote = squash(" ".join(l[1:] for l in out[i:j]))
        above, below = out[i - 1], out[j] if j < len(out) else ""
        named = re.findall(r"§(\d+(?:\.\d+)*)", above + "\n" + below)
        ok = len(named) == 1 and quote in squash(sections[named[0]][1])
        print(f"line {i + 1}-{j}: named {named}; above={above!r}; in section: {ok}; "
              f"raw-substring-of-file: {quote in squash(okf)}; ellipsis: {'...' in quote or chr(8230) in quote}")
        i = j
    else:
        i += 1
print("quotations:", count, "| blockquote lines indented elsewhere:",
      [l for l in out if re.match(r"\s+>", l)])
for s in ("SHOULD NOT reject", "registered centrally. Producers", "conveyed by the surrounding prose",
          "conveyed by the", "registered centrally"):
    print(f"{s!r} in page (white space squashed): {s in squash(page)}")

print("== C2 section numbers")
for no, line in enumerate(page.split("\n"), 1):
    for m in re.finditer(r"§§?(\d+(?:\.\d+)*)|Appendix ([AB](?:\.\d+)?)", line):
        num = m[1] or m[2]
        title = sections.get(num, ("MISSING", ""))[0]
        print(f"L{no} §{num} [{title}] :: {line.strip()}")
print("count of § in page:", page.count("§"))

print("== C3 codes")
ref = read("docs/source/reference/validation-codes.md")
force = [c for c, t in re.findall(r"^### ([EWI]\d+): (.*)$", ref, re.M) if t.strip() != "Retired"]
retired = [c for c, t in re.findall(r"^### ([EWI]\d+): (.*)$", ref, re.M) if t.strip() == "Retired"]
sec = page.split("\n## Rules stricter than OKF 0.3\n")[1].split("\n## ")[0]
stricter = re.findall(r"^\| ([EWI]\d+) \|", sec, re.M)
grp = lambda label: re.findall(r"\b[EWI]\d+\b", re.search(rf"^\*\*{label}\*\*:(.+?)\n\n", sec, re.M | re.S)[1])
follow, own = grp("Follow OKF 0.3"), grp("About the tool's own features or arguments, not about OKF")
allc = stricter + follow + own
print("in force:", len(force), force)
print("retired:", retired)
print("stricter", len(stricter), stricter)
print("follow", len(follow), follow)
print("own", len(own), own)
print("union equals in force:", sorted(allc) == sorted(force), "| duplicates:", len(allc) - len(set(allc)))
print("E2/E5/E6/E7/E9 in groups:", sorted(set(allc) & {"E2", "E5", "E6", "E7", "E9"}))
want = "E4 E8 W1 W2 W3 W4 W5 W6 W7 W8 W10 W12 W13".split()
print("stricter equals spec table:", stricter == want)
print("follow equals spec:", follow == "E1 E3 W9 W11 W16 W18 W19 W20 W21 W22 W23 W24".split())
print("own equals spec:", own == "E0 E10 E11 W0 W14 W15 W17 I1".split())
spec = read("docs/spec/okf-schema.md")
ss = spec.split("\n## Where okf-schema is stricter than OKF 0.3\n")[1].split("\n## ")[0]
sc = re.findall(r"^- `([EWI]\d+)`", ss, re.M)
print("docs/spec list:", len(sc), sc, "equal:", sc == stricter)
print("docs/spec exit 2 rule:", "exit code 2" in ss, "| --strict rule:", "`--strict`" in ss)

print("== C6 order and fences")
pout, pblocks = split_fences(page)
oout, oblocks = split_fences(base(PAGE))
print("new headings:")
for l in pout:
    if re.match(r"#{1,6} ", l):
        print("  ", l)
print("old headings:")
for l in oout:
    if re.match(r"#{1,6} ", l):
        print("  ", l)
print("numbered headings:", [l for l in pout if re.match(r"#{1,6} +\d", l)])
print("old fences:", len(oblocks), "new fences:", len(pblocks))
print("old blocks missing from new:", [b for b in oblocks if b not in pblocks])
print("new blocks not in old:", [b for b in pblocks if b not in oblocks])
inline = lambda o: set(re.findall(r"`([^`\n]*(?:okf-schema|okfkb|okfreq) [^`\n]*)`", "\n".join(o)))
print("old inline commands missing:", inline(oout) - inline(pout))
np = squash(page)
print("old non-blank lines absent from new page (moved-text check):")
for l in base(PAGE).split("\n"):
    if l.strip() and squash(l) not in np:
        print("   -", l)

print("== C11 links")
sha = "527e81aff55992be21507e97004286789126f88c"
links = re.findall(r"https?://[^)\s]*SPEC\.md[^)\s]*", page)
print("page SPEC.md links:", links)
print("docs/spec SPEC.md links:", sorted(set(re.findall(r"https?://[^)\s>]*SPEC\.md[^)\s>]*", spec))))
print("main link on page:", any("/main/SPEC.md" in l for l in links), "| all pinned:", all(sha in l for l in links))
print("copy header commit:", okf.split("\n")[0])
