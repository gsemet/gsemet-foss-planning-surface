"""Verifier probe: can a real run lint more files than ``--check`` lists, after a link rewrite?"""

import shutil

from probe_okfkb import OLD_EXTRA, SCRATCH, concept, put, run, snap, updated_template

kb = SCRATCH / "wouldlint/kb"
shutil.rmtree(kb.parent, ignore_errors=True)
kb.parent.mkdir(parents=True)
updated_template(kb)
put(kb, "concepts/new.md", concept("New"))
put(kb, "concepts/old.md", concept("Old"))
put(kb, "concepts/src.md", concept("Source", "See [old](old.md)."))
assert run("base", "okfkb", "update", str(kb))[0] == 0
p = kb / "concepts/old.md"
p.write_bytes(p.read_bytes().replace(b"type: Concept\n", ("type: Concept\n" + OLD_EXTRA).encode()))

code, out, _ = run("head", "okfkb", "update", str(kb), "--check")
listed = [x.replace(str(kb), "<kb>") for x in out.splitlines() if x.startswith(("Would ", "Super", "  "))]
print("check exit", code, listed)
before = snap(kb, times=False)
code, out, _ = run("head", "okfkb", "update", str(kb))
after = snap(kb, times=False)
print("real exit", code, "changed", sorted(k for k in after if after[k] != before.get(k)))
shutil.rmtree(kb.parent)
