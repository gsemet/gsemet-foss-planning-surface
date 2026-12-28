"""C12: each case the vs-spec page still lists passes validate --strict. C11: the statements of
the leftovers that a command can prove."""

from lib import V, Log, bundle, codes, concept, make

log = Log("C11-C12.txt")
PAGE = V / "w" / "docs" / "source" / "reference" / "okf-schema-vs-spec.md"
text = PAGE.read_text(encoding="utf-8")
listed = text.split("These cases are known, and there can be others:")[1].split("This page documents")[0]
log("== docs/source/reference/okf-schema-vs-spec.md, the cases listed at the head")
log(listed.strip())
log("")

ROOT_HEAD = '---\nokf_version: "0.3"\n---\n\n'
DATED = "\n## 2026-07-01\n\n- Created the bundle.\n"
cases = {
    "link-in-prose": {"index.md": ROOT_HEAD + "# About\n\nThe size is explained in [one note](a.md).\n"},
    "entries-above-first-date": {"log.md": "# Log\n\n- Changed a thing.\n\n## 2026-07-01\n\n- Created.\n"},
    "level-1-other-form": {"log.md": "# Log\n" + DATED + "\n# July 6\n\n- x\n"},
    "level-3-other-form": {"log.md": "# Log\n" + DATED + "\n### July 6\n\n- x\n"},
    "underlined-dashes": {"log.md": "# Log\n" + DATED + "\nJuly 6\n---\n\n- x\n"},
    "underlined-equals": {"log.md": "# Log\n" + DATED + "\nJuly 6\n===\n\n- x\n"},
    "indented": {"log.md": "# Log\n" + DATED + "\n  ## July 6\n\n- x\n"},
    "order-of-other-headings": {"log.md": "# Log\n\n### 2026-07-01\n\n- x\n\n### 2026-07-06\n\n- y\n"},
}
for name, extra in cases.items():
    log(f"== case {name}")
    for rel, body in extra.items():
        log(f"{rel}: {body!r}")
    root = make("head", f"c12-{name}", bundle(**extra))
    code, out = log.cmd("head", root, "okf-schema", "validate", "--path", "kb", "--strict")
    log.check(code == 0 and codes(out) == [], f"{name}: exit 0 and no finding")

gone = ["not a readable YAML mapping", "no section that groups", "does not group its entries", "`----`"]
log.check(not any(g in listed for g in gone), "the page lists none of the four former cases")

log("== leftover 4: which folder without index.md gets W4")
for name, files, want in (
    ("sub-concept", {"a.md": concept(), "index.md": bundle()["index.md"], "sub/b.md": concept("B"),
                     "_schema/Concept.schema.yaml": bundle()["_schema/Concept.schema.yaml"]}, True),
    ("sub-log", bundle(**{"sub/log.md": "## 2026-07-01\n\n- x\n"}), True),
    ("sub-annex", bundle(**{"sub/notes.md": "# Notes\n"}), False),
    ("root", bundle(**{"index.md": None}), False),
):
    root = make("head", f"w4-{name}", files)
    code, out = log.cmd("head", root, "okf-schema", "validate", "--path", "kb")
    log.check(("W4" in codes(out)) is want, f"{name}: W4 {'given' if want else 'not given'}")

log("== leftover 6: the command of bootstrap-knowledge-base.md")
root = V / "b" / "head" / "kb-init"
import shutil

shutil.rmtree(root, ignore_errors=True)
root.mkdir(parents=True)
log.cmd("head", root, "okfkb", "init", "knowledge")
code, out = log.cmd("head", root, "okfkb", "validate", "knowledge/")
log.check(code == 0, "okfkb validate knowledge/ runs, exit 0")
code, out = log.cmd("head", root, "okfkb", "validate", "--strict", "knowledge/")
log.check(code == 2 and "No such option" in out, "okfkb validate has no --strict option")
log.close()
print((log.path).read_text(encoding="utf-8"))
