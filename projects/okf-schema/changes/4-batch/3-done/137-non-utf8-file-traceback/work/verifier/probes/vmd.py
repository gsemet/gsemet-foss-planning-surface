"""C4 validate-md row (`--input=` form, so Click does not expand the glob on Windows)."""

import re

from lib import HERE, changed, fresh, put, run, snap, tb

seed = HERE / "seed"
good = (seed / "kb/concepts/broken.md").read_bytes()


def with_line(line):
    return good.replace(b"tags: [probe]\n", b"tags: [probe]\n" + line + b"\n")


VARIANTS = {
    "clean": good,
    "yaml": good.replace(b"title: Broken", b"title: [unclosed"),
    "u8-fm": good.replace(b"title: Broken", b"title: caf\xe9"),
    "u8-body": good.replace(b"needle.", b"needle caf\xe9."),
    "utf16": good.decode().replace("\n", "\r\n").encode("utf-16"),
    "date": with_line(b"when: 2026-13-45"),
    "time": with_line(b"when: 2026-01-01T25:00:00"),
}
ARGV = ["okf-schema", "validate-md", "--input=kb/concepts/**/*.md", "--schemas-dir", "kb/_schema",
        "--bundle-root", "kb"]


def show(label, work, argv):
    for side in ("head", "base"):
        before = snap(work)
        code, out, err = run(side, work, *argv)
        lines = [ln for ln in (out + err).splitlines() if re.search(r"\bE[13]\b|Error", ln)]
        print(f"  {label:22} {side} x{code} tb={tb(out, err)} E1 o{out.count('E1')}/e{err.count('E1')}"
              f" written={changed(before, snap(work))}")
        if side == "head":
            for ln in lines[:4]:
                print("      " + ln.replace(str(work), "<bundle>")[:250])


for name, data in VARIANTS.items():
    work = fresh("vmd", seed)
    put(work / "kb/concepts/broken.md", data)
    show(name, work, ARGV)

print("\n-- root index.md not UTF-8, not an input")
work = fresh("vmd", seed)
put(work / "kb/index.md", (seed / "kb/index.md").read_bytes() + b"\ncaf\xe9\n")
show("root-index not input", work, ARGV)
print("\n-- index.md / log.md not UTF-8, as inputs")
for rel in ("index.md", "log.md", "concepts/sub/index.md"):
    work = fresh("vmd", seed)
    put(work / "kb" / rel, (seed / "kb" / rel).read_bytes() + b"\ncaf\xe9\n")
    show(rel, work, ["okf-schema", "validate-md", f"--input=kb/{rel}", "--schemas-dir", "kb/_schema",
                     "--bundle-root", "kb"])
