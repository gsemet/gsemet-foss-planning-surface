"""Verifier: a superseded link as the only pending change (no index, no lint), at head.

The knowledge base is fully updated first, then only ``concepts/old.md`` is marked
deprecated with a ``superseded_by``.
"""

from __future__ import annotations

import shutil
import sys

from probe_okfkb import CR, OLD_EXTRA, SCRATCH, concept, delta, put, run, snap, updated_template


def main() -> None:
    root = SCRATCH / "q" / "link_alone"
    shutil.rmtree(root, ignore_errors=True)
    kb = root / "kb"
    root.mkdir(parents=True)
    updated_template(kb)
    put(kb, "concepts/new.md", concept("New"))
    put(kb, "concepts/old.md", concept("Old"))
    put(kb, "concepts/src.md", concept("Source", "See [old](old.md)."))
    assert run("base", "okfkb", "update", str(kb))[0] == 0
    code, out, _ = run("head", "okfkb", "update", str(kb), "--check")
    assert code == 0 and "All files are properly linted." in out, out
    old = kb / "concepts/old.md"
    old.write_bytes(old.read_bytes().replace(b"type: Concept\n", ("type: Concept\n" + OLD_EXTRA).encode()))

    lines = []
    for args in (("--check",), ("--diff",), (), ("--check",)):
        before = snap(kb)
        code, out, _ = run("head", "okfkb", "update", str(kb), *args)
        shown = out.split("\n\n" + str(kb))[0].replace(str(kb), "<kb>")
        lines.append(f"$ okfkb update <kb> {' '.join(args)}".rstrip())
        lines.append(shown.rstrip())
        lines.append(f"[exit {code}; files changed: {delta(before, snap(kb))}]")
    text = "\n".join(lines) + "\n"
    (CR / "work/verifier/evidence/link-alone.txt").write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
