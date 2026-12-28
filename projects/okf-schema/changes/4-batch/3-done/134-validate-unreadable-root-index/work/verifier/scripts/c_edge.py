"""Edge causes for W25, and the four W2x examples of validation-codes.md."""

from lib import Log, bundle, codes, concept, make, short

BODY = "\n# Contents\n\n- [A](a.md)\n"
log = Log("C1-edges-and-doc-examples.txt")

blocks = {
    "empty-list": "[]",
    "zero": "0",
    "false": "false",
    "empty-string": '""',
    "empty-map": "{}",
    "tilde": "~",
    "null-word": "null",
    "bad-int-tag": "a: !!int abc",
    "bad-timestamp-tag": "a: !!timestamp abc",
    "list-key": "? [a, b]\n: 1",
    "map-key": "? {a: 1}\n: 2",
    "undefined-alias": "a: *nowhere",
    "tab-indent": "a:\n\tb: 1",
    "bad-offset": "a: 2026-01-01T00:00:00+99:00",
    "python-tag": "a: !!python/name:os.system ''",
}
for name, block in blocks.items():
    log(f"== root index block: {block!r}")
    files = bundle(**{"index.md": f"---\n{block}\n---\n{BODY}"})
    for side in ("base", "head"):
        root = make(side, f"edge-{name}", files)
        code, out = log.cmd(side, root, "okf-schema", "validate", "--path", "kb", "--strict")

examples = {
    "W25": {"index.md": '---\nokf_version: "0.3\n---\n\n# Contents\n\n- [Concept A](concept-a.md)\n'},
    "W26": {"a.md": concept().replace("\n---\n\n# A", "\n----\n\n# A", 1)},
    "W27": {"index.md": '---\nokf_version: "0.3"\n---\n\n- [Concept A](concept-a.md)\n'},
    "W28": {"log.md": "# Log\n\n- Added the first concept.\n"},
}
log("== the examples of validation-codes.md")
for code_name, extra in examples.items():
    files = bundle(**extra)
    if code_name in ("W25", "W27"):
        files["concept-a.md"] = concept("Concept A")
    root = make("head", f"doc-{code_name}", files)
    code, out = log.cmd("head", root, "okf-schema", "validate", "--path", "kb", "--strict")
    log.check(codes(out) == [code_name] and code == 1, f"{code_name} example gives exactly {code_name}, strict exit 1 (got {codes(out)}, {code})")

root = make("head", "doc-help", bundle())
log.cmd("head", root, "okfkb", "validate", "--help")
log.cmd("head", root, "okf-schema", "lint", "--help")
log.close()
print((log.path).read_text(encoding="utf-8"))
