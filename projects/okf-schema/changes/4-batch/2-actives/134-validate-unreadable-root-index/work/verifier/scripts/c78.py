"""C7 (exit codes), C7b (last line), C8 (lint prints and rewrites nothing for the codes)."""

import shutil

from lib import ROOT, Log, V, bundle, codes, concept, digest, make, run

FM = 'type: Concept\ntitle: B\ndescription: A concept.\ngenerated: {by: "human:v", at: "2026-12-01T00:00:00Z"}'
DASH4 = f"---\n{FM}\n----\n\n# B\n\nText.\n"
NEW = {"W25", "W26", "W27", "W28"}
X = bundle(
    **{
        "index.md": '---\nokf_version: "0.3"\ntitle: [unclosed\n---\n\n# Contents\n\n- [A](a.md)\n',
        "b.md": DASH4,
        "sub/index.md": "Only prose.\n",
        "sub/c.md": concept("C"),
        "log.md": "We changed things.\n",
    }
)


def stable(name, files):
    """Run head 'okfkb update' once so that no command has a pending change."""
    root = make("head", f"stable-{name}", files)
    run("head", root, "okfkb", "update", "kb")
    return root


def copy(side, case, source):
    root = V / "b" / side / case
    if root.exists():
        shutil.rmtree(root)
    shutil.copytree(source, root)
    return root


def last(out):
    return [line for line in out.split("\n") if line.strip()][-1]


def last_summary(out):
    """The command's own last line: the last line that is not a finding."""
    lines = [line for line in out.split("\n") if line.strip() and not line.startswith("  ")]
    return lines[-1]


log = Log("C7.txt")
log("# C7: a bundle with only new codes (W25, W26, W27, W28), made stable by one head 'okfkb update'")
src = stable("x", X)
for rel in ("index.md", "b.md", "sub/index.md", "log.md"):
    log(f"--- {rel}\n{(src / 'kb' / rel).read_text(encoding='utf-8')}")
MD = ("okf-schema", "validate-md", "--schemas-dir", "kb/_schema", "--bundle-root", "kb", "--input", "kb/a.md", "--input", "kb/b.md")
ROWS = [
    (("okf-schema", "validate", "--path", "kb"), 0, NEW),
    (("okf-schema", "validate", "--path", "kb", "--strict"), 1, NEW),
    (MD, 0, {"W25", "W26"}),
    ((*MD, "--strict"), 1, {"W25", "W26"}),
    (("okf-schema", "lint", "--path", "kb", "--check"), 0, NEW),
    (("okf-schema", "lint", "--path", "kb", "--diff"), 0, NEW),
    (("okf-schema", "lint", "--path", "kb"), 0, NEW),
    (("okfkb", "validate", "kb"), 0, NEW),
    (("okf-schema", "kb", "validate", "kb"), 0, NEW),
    (("okfkb", "update", "kb"), 0, NEW),
    (("okfkb", "update", "kb", "--check"), 0, NEW),
    (("okfkb", "update", "kb", "--diff"), 0, NEW),
]
for command, want, printed in ROWS:
    log(f"\n## {' '.join(command)}")
    base_code, base_out = log.cmd("base", copy("base", "c7", src), *command)
    code, out = log.cmd("head", copy("head", "c7", src), *command)
    log.check(code == want, f"exit {want} (got {code}; base {base_code})")
    log.check(set(codes(out)) == printed, f"printed {sorted(printed)} (got {sorted(set(codes(out)))})")
    log.check(set(codes(base_out)) <= {"W19"} or command[1] == "validate-md" and not codes(base_out), f"base printed none ({codes(base_out)})")

log("\n## lint --check and --diff, update: exit codes with a pending change are those of the base")
for command in (("okf-schema", "lint", "--path", "kb", "--check"), ("okfkb", "update", "kb", "--check"), ("okfkb", "update", "kb"), ("okf-schema", "lint", "--path", "kb")):
    got = [log.cmd(side, make(side, "c7p", X), *command)[0] for side in ("base", "head")]
    log.check(got[0] == got[1], f"{' '.join(command)} on the raw bundle: base {got[0]} == head {got[1]}")

log("\n## lint --check still fails on W5 and W18 beside new codes")
for name, text in (("W5", "## July 6\n\n- x\n"), ("W18", "## 2026-07-05\n\n- x\n\n## 2026-07-06\n\n- y\n")):
    s = stable(name, dict(X, **{"log.md": text}))
    code, out = log.cmd("head", copy("head", "c7w", s), "okf-schema", "lint", "--path", "kb", "--check")
    log.check(code == 1 and name in codes(out), f"lint --check exit 1 with {name} (got {code}, {sorted(set(codes(out)))})")

log("\n## okfkb validate: one W1 added to the new codes")
w1 = dict(X, **{"a.md": concept().replace("description: A concept.\n", "")})
s = stable("w1", w1)
base_code, base_out = log.cmd("base", copy("base", "c7", s), "okfkb", "validate", "kb")
code, out = log.cmd("head", copy("head", "c7", s), "okfkb", "validate", "kb")
log.check(code == 1, f"okfkb validate exit 1 (got {code})")
log.check(last_summary(out) == last_summary(base_out), f"failure line counts only failing ones, as at base: {last_summary(out)!r}")

log("\n## okfkb validate: success line with no finding, with W19 alone, and with new codes")
CLEAN = bundle()
for name, files in (("clean", CLEAN), ("w19", bundle(**{"note.md": "# Note\n\nText.\n"}))):
    s = stable(name, files)
    lines = {}
    for side in ("base", "head"):
        code, out = log.cmd(side, copy(side, "c7", s), "okfkb", "validate", "kb")
        lines[side] = (code, last(out) if name == "clean" else last_summary(out))
    log.check(lines["base"] == lines["head"] and lines["head"][0] == 0, f"{name}: unchanged: {lines['head']}")
EXPECT = "Validation passed (0 errors, 0 failing warnings, {n} warning(s) that do not fail)."
for name, files, n in (
    ("one-new", bundle(**{"log.md": "prose\n"}), 1),
    ("new-and-w19", bundle(**{"log.md": "prose\n", "note.md": "# Note\n"}), 2),
):
    s = stable(name, files)
    code, out = log.cmd("head", copy("head", "c7", s), "okfkb", "validate", "kb")
    log.check(code == 0 and last_summary(out) == EXPECT.format(n=n), f"{name}: {last_summary(out)!r} exit {code}")
log.close()

log = Log("C7b.txt")
log("# C7b: the last line of 'okf-schema validate'")
NEWLINE = "No errors, but the bundle does not follow OKF 0.3 ({n} warning(s))."
CASES = {
    "W25-only": bundle(**{"index.md": "---\n- a\n---\n\n# C\n\n- [A](a.md)\n"}),
    "W26-only": bundle(**{"b.md": DASH4}),
    "W27-only": bundle(**{"index.md": '---\nokf_version: "0.3"\n---\n'}),
    "W28-only": bundle(**{"log.md": "prose\n"}),
    "W28-and-W1": bundle(**{"log.md": "prose\n", "a.md": concept().replace("description: A concept.\n", "")}),
    "clean": bundle(),
    "W19-only": bundle(**{"note.md": "# Note\n"}),
    "W1-only": bundle(**{"a.md": concept().replace("description: A concept.\n", "")}),
    "W5-only": bundle(**{"log.md": "## July 6\n\n- x\n"}),
    "W24-only": bundle(**{"index.md": ROOT.replace("0.3", "9.9")}),
    "E3-and-W28": bundle(**{"log.md": "---\na: 1\n---\nprose\n"}),
}
for name, files in CASES.items():
    log(f"\n## {name}")
    for extra in ((), ("--strict",)):
        results = {}
        for side in ("base", "head"):
            results[side] = log.cmd(side, make(side, "c7b", files), "okf-schema", "validate", "--path", "kb", *extra)
        head_line, base_line = last_summary(results["head"][1]), last_summary(results["base"][1])
        new = NEW & set(codes(results["head"][1]))
        errors = any(c.startswith("E") for c in codes(results["head"][1]))
        if new and not errors and not extra:
            n = len(codes(results["head"][1]))
            log.check(head_line == NEWLINE.format(n=n) and "conformant" not in head_line, f"{name}: new last line {head_line!r}")
        elif not new:
            log.check(head_line == base_line and results["head"][0] == results["base"][0], f"{name} {' '.join(extra)}: same as base: {head_line!r}")
        else:
            log.check(head_line.startswith("Validation failed"), f"{name} {' '.join(extra)}: failure line {head_line!r}")
log("\n## validate-md keeps 'Validation passed: <n> warning(s).'")
code, out = log.cmd("head", make("head", "c7bmd", bundle(**{"b.md": DASH4})), "okf-schema", "validate-md", "--schemas-dir", "kb/_schema", "--input", "kb/b.md")
log.check(last_summary(out) == "Validation passed: 1 warning(s).", last_summary(out))
log.close()

log = Log("C8.txt")
log("# C8: lint prints the four codes with validate's text and leaves the reported bytes")
FILES = bundle(
    **{
        "index.md": '---\nokf_version: "0.3"\ntitle: [unclosed\n---\n\nOnly prose, no section.\n',
        "b.md": DASH4,
        "sub/index.md": "Only prose.\n",
        "sub/c.md": concept("C"),
        "log.md": "We changed things.\n",
    }
)
root = make("head", "c8", FILES)
_, vout = log.cmd("head", root, "okf-schema", "validate", "--path", "kb")
before = {rel: (root / "kb" / rel).read_bytes() for rel in FILES}
_, lout = log.cmd("head", root, "okf-schema", "lint", "--path", "kb")
after = {rel: (root / "kb" / rel).read_bytes() for rel in FILES}


def findings(out):
    return sorted(line.strip() for line in out.split("\n") if "[W2" in line)


log.check({c for c in codes(lout)} >= NEW, f"lint prints the four ({sorted(set(codes(lout)))})")
vset = findings(vout)
lset = findings(lout)
# W26 line numbers move when lint adds keys above the closing line
import re

strip = lambda items: [re.sub(r"line \d+", "line N", item) for item in items]
log.check(strip(vset) == strip(lset), "lint's texts are those of validate (W26 line number aside)")
for rel in ("index.md", "sub/index.md", "log.md"):
    log(f"{rel}: sha256 before {digest_b if False else __import__('hashlib').sha256(before[rel]).hexdigest()[:16]} after {__import__('hashlib').sha256(after[rel]).hexdigest()[:16]}")
    log.check(before[rel] == after[rel], f"{rel}: bytes unchanged by lint")
b_before = before["b.md"].decode()
b_after = after["b.md"].decode()
log(f"b.md before:\n{b_before}b.md after:\n{b_after}")
log.check("\n----\n" in b_after and b_after.split("----\n", 1)[1] == b_before.split("----\n", 1)[1], "b.md: ---- line and what follows unchanged")
log.close()
