"""C1, C2: one bundle with a non-UTF-8 concept, an impossible date and a warned concept."""

import re
import shutil

from lib import HERE, changed, fresh, put, run, snap, tb


def concept(title, extra="", body="# Body\n\nText.\n"):
    return f"---\ntype: Note\ntitle: {title}\ndescription: About {title}\n{extra}---\n\n{body}"


root = HERE / "b" / "c1-src"
if root.exists():
    shutil.rmtree(root)
put(root / "kb/index.md", "---\nokf_version: \"0.3\"\n---\n\n# Index\n\n- [fm](fm.md)\n")
# bad byte on line 3 (title); bad byte on line 8 (body)
put(root / "kb/fm.md", concept("Fm").encode().replace(b"title: Fm", b"title: caf\xe9"))
put(root / "kb/body.md", concept("Body").encode().replace(b"Text.", b"caf\xe9."))
put(root / "kb/date.md", concept("Date", "when: 2026-13-45\n"))
put(root / "kb/warned.md", concept("Warned", body="# Warned\n\n[gone](nowhere.md)\n"))


def numbered(path):
    for i, line in enumerate(path.read_bytes().split(b"\n"), 1):
        if b"\xe9" in line:
            return i


print("bad byte really on line: fm.md", numbered(root / "kb/fm.md"), "body.md", numbered(root / "kb/body.md"))


def validate(label, work):
    for side in ("head", "base"):
        before = snap(work)
        code, out, err = run(side, work, "okf-schema", "validate", "--path", "kb")
        print(f"== {label} {side}: exit {code} traceback={tb(out, err)} written={changed(before, snap(work))}")
        if side == "head":
            text = (out + err).replace(str(work), "<bundle>")
            print("-- stdout:\n" + out.replace(str(work), "<bundle>").rstrip())
            print("-- stderr:\n" + err.replace(str(work), "<bundle>").rstrip())
            print("-- E1 per file:", {f: len(re.findall(r"\[E1\][^\n]*" + f, text)) for f in
                                      ("fm.md", "body.md", "date.md", "warned.md", "utf16.md", "time.md", "quoted.md")})


validate("C1", fresh("c1", root))

two = fresh("c2-src", root)
for f in ("fm.md", "body.md", "date.md", "warned.md"):
    (two / "kb" / f).unlink()
put(two / "kb/index.md", "---\nokf_version: \"0.3\"\n---\n\n# Index\n")
put(two / "kb/utf16.md", concept("Utf16").encode("utf-16"))
put(two / "kb/time.md", concept("Time", "when: 2026-01-01T25:00:00\n"))
put(two / "kb/quoted.md", concept("Quoted", 'when: "2026-13-45"\n'))
validate("C2", two)
