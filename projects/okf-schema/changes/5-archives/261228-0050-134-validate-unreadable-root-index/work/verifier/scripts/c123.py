"""C1, C2, C3: unreadable frontmatter of the root index.md (W25)."""

from lib import ROOT, Log, bundle, codes, concept, make

BODY = "\n# Contents\n\n- [A](a.md)\n"
CAUSES = {
    "invalid-yaml": ('---\nokf_version: "0.3"\ntitle: [unclosed\n---\n' + BODY, "invalid YAML at line", "correct the YAML"),
    "duplicate-key": ('---\nokf_version: "0.3"\nokf_version: "0.3"\n---\n' + BODY, "invalid YAML at line 3", "correct the YAML"),
    "list": ("---\n- a\n- b\n---\n" + BODY, "a list, not a mapping", "key: value"),
    "text": ("---\njust a text\n---\n" + BODY, "a text, not a mapping", "key: value"),
    "number": ("---\n42\n---\n" + BODY, "not a mapping", "key: value"),
    "bad-date": ('---\nokf_version: "0.3"\ndate: 2026-13-45\n---\n' + BODY, "month must be in", "correct the value"),
    "never-closed": ('---\nokf_version: "0.3"\n' + BODY, "never closed", "add a line '---'"),
    "never-closed-blank": ('---\n\n\nokf_version: "9.9"\n' + BODY, "never closed", "add a line '---'"),
    "bom": ("\ufeff" + ROOT, "byte order mark", "without it"),
    "bom-unknown-version": ('\ufeff---\nokf_version: "9.9"\n---\n' + BODY, "byte order mark", "without it"),
}
NONE = {
    "empty-block": "---\n---\n" + BODY,
    "comment-block": "---\n# only a comment\n---\n" + BODY,
    "leading-rule": "---\n" + BODY,
    "good": ROOT,
}

log = Log("C1-C2.txt")
log("# C1: one bundle per cause of W25; validate, validate --strict (base then head)")
for name, (text, cause, fix) in CAUSES.items():
    log(f"\n## {name}: index.md = {text.split(chr(10) + '# Contents')[0]!r}")
    for side in ("base", "head"):
        root = make(side, f"c1-{name}", bundle(**{"index.md": text}))
        code, out = log.cmd(side, root, "okf-schema", "validate", "--path", "kb")
        scode, sout = log.cmd(side, root, "okf-schema", "validate", "--path", "kb", "--strict")
        if side == "head":
            w25 = [line for line in out.split("\n") if "[W25]" in line]
            log.check(len(w25) == 1, f"{name}: exactly one W25 ({len(w25)})")
            msg = w25[0] if w25 else ""
            log.check("index.md" in msg and cause in msg and fix in msg, f"{name}: path, cause '{cause}', fix '{fix}'")
            log.check(code == 0 and scode == 1, f"{name}: exit 0 / strict 1 (got {code}/{scode})")
            log.check("Traceback" not in out + sout, f"{name}: no traceback")
            log.check("W24" not in codes(out), f"{name}: no W24")
for name, text in NONE.items():
    log(f"\n## none: {name}: {text[:30]!r}")
    root = make("head", f"c1-{name}", bundle(**{"index.md": text}))
    code, out = log.cmd("head", root, "okf-schema", "validate", "--path", "kb", "--strict")
    log.check("W25" not in codes(out), f"{name}: no W25")

log("\n# C2: validate-md --bundle-root; W25 once, never with W24")
md = ("okf-schema", "validate-md", "--schemas-dir", "kb/_schema", "--bundle-root", "kb")
for name, (text, cause, _fix) in CAUSES.items():
    files = bundle(**{"index.md": text, "b.md": concept("B")})
    root = make("head", f"c2-{name}", files)
    log(f"\n## {name}")
    code, out = log.cmd("head", root, *md, "--input", "kb/a.md", "--input", "kb/b.md")
    scode, _ = log.cmd("head", root, *md, "--input", "kb/a.md", "--input", "kb/b.md", "--strict")
    log.check(codes(out).count("W25") == 1 and "W24" not in codes(out), f"{name}: one W25, no W24 ({codes(out)})")
    log.check(code == 0 and scode == 1, f"{name}: validate-md exit 0 / strict 1 (got {code}/{scode})")
    code, out = log.cmd("head", root, *md, "--input", "kb/index.md", "--input", "kb/a.md", "--input", "kb/b.md")
    log.check(codes(out).count("W25") == 1 and "W24" not in codes(out), f"{name}: index among inputs: one W25 ({codes(out)})")
log("\n## control: a readable unknown version gives W24 and no W25")
root = make("head", "c2-w24", bundle(**{"index.md": '---\nokf_version: "9.9"\n---\n' + BODY}))
code, out = log.cmd("head", root, "okf-schema", "validate", "--path", "kb")
log.check(codes(out) == ["W24"], f"control: W24 alone ({codes(out)})")
log.close()

log = Log("C3.txt")
log("# C3: root index.md with date 2026-13-45; six commands, base then head")
TEXT = CAUSES["bad-date"][0]
COMMANDS = [
    ("okf-schema", "validate", "--path", "kb"),
    ("okf-schema", "lint", "--path", "kb", "--check"),
    ("okf-schema", "lint", "--path", "kb", "--diff"),
    ("okf-schema", "lint", "--path", "kb"),
    ("okf-schema", "index", "--path", "kb"),
    ("okf-schema", "list", "--path", "kb"),
    ("okfkb", "validate", "kb"),
    ("okfkb", "update", "kb", "--check"),
    ("okfkb", "update", "kb", "--diff"),
    ("okfkb", "update", "kb"),
    ("okf-schema", "kb", "validate", "kb"),
]
for command in COMMANDS:
    log(f"\n## {' '.join(command)}")
    for side in ("base", "head"):
        root = make(side, "c3", bundle(**{"index.md": TEXT}))
        code, out = log.cmd(side, root, *command)
        if side == "head":
            log.check("Traceback" not in out, f"{' '.join(command)}: no traceback (exit {code})")
log("\n# other commands that read a bundle: a traceback at head only would be a regression")
OTHERS = [
    ("okf-schema", "stats", "--path", "kb"),
    ("okf-schema", "backlinks", "--help"),
    ("okfkb", "query", "kb"),
    ("okfkb", "search", "kb", "Text"),
    ("okfkb", "read", "kb", "concepts"),
]
for command in OTHERS:
    result = {}
    for side in ("base", "head"):
        root = make(side, "c3-o", bundle(**{"index.md": TEXT}))
        code, out = log.cmd(side, root, *command)
        result[side] = "Traceback" in out
    log.check(not (result["head"] and not result["base"]), f"{' '.join(command)}: no new traceback (base {result['base']}, head {result['head']})")
log.close()
