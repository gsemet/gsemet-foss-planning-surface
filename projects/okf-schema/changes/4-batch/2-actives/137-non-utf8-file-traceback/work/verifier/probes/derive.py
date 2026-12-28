"""C10: with an unreadable Base.schema.yaml, derives_to is not computed and stays as written."""

import re

from lib import HERE, changed, fresh, put, run, snap, tb

seed = HERE / "seed"


def derive_line(path, data):
    return data.replace(b"tags:", b"derived_from:\n  - " + path + b"\ntags:", 1)


def front(work, rel):
    text = (work / "kb" / rel).read_text(encoding="utf-8")
    got = re.findall(r"^(derive[ds]_(?:from|to):[^\n]*)", text, re.M)
    return " ; ".join(g.replace("\n", " ") for g in got) or "(none)"


FAULTS = {
    "syntax": lambda d: d + b"\nzzz: [\n",
    "latin1": lambda d: d + b"\n# \xe9\n",
    "date": lambda d: d + b"\nzzz: 2026-13-45\n",
}
base_schema = seed / "kb/_schema/Base.schema.yaml"
for fault, edit in FAULTS.items():
    work = fresh(f"d-{fault}", seed)
    broken = work / "kb/concepts/broken.md"
    put(broken, derive_line(b"concepts/target", broken.read_bytes()))
    code, out, err = run("head", work, "okfkb", "update", "kb")
    print(f"{fault}: first update x{code}; target: {front(work, 'concepts/target.md')}")
    put(work / "kb/_schema/Base.schema.yaml", edit(base_schema.read_bytes()))
    # move the authored source to another document: a computed derives_to would follow
    put(broken, broken.read_bytes().replace(
        b"derived_from: [concepts/target]", b"derived_from: [concepts/good]"))
    assert b"derived_from: [concepts/good]" in broken.read_bytes()
    for side in ("head",):
        before = snap(work)
        code, out, err = run(side, work, "okfkb", "update", "kb")
        print(f"   {side} update with broken Base x{code} tb={tb(out, err)} W17={'W17' in out + err}"
              f" written={changed(before, snap(work))}")
        print(f"   target: {front(work, 'concepts/target.md')} | good: {front(work, 'concepts/good.md')}")
    put(work / "kb/_schema/Base.schema.yaml", base_schema.read_bytes())
    code, out, err = run("head", work, "okfkb", "update", "kb")
    print(f"   repaired update x{code}; target: {front(work, 'concepts/target.md')} | good: {front(work, 'concepts/good.md')}")
