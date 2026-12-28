"""C9 (fresh bundles), C10 (shipped bundles), C13 (existing codes unchanged)."""

import re
import shutil
import subprocess

from lib import Log, V, codes, make, run

NEW = {"W25", "W26", "W27", "W28"}
W = V / "w"

log = Log("C9-C10.txt")
log("# C9: fresh bundles give none of the four codes")
root = make("head", "c9", {"keep": "x"}, name="pad")
for command in (
    ("okf-schema", "init", "s"),
    ("okf-schema", "init", "sk", "--pattern", "kb"),
    ("okfkb", "init", "k"),
    ("okfreq", "init", "r"),
):
    code, out = log.cmd("head", root, *command)
    log.check(code == 0, f"{' '.join(command)}: exit {code}")
tier = next((root / "r").rglob("tiers")).relative_to(root).as_posix()
req = tier.rsplit("/", 1)[0]
skb = next((root / "sk").rglob("index.md")).parent.relative_to(root).as_posix()
for command in (
    ("okf-schema", "validate", "--path", "s/bundle", "--strict"),
    ("okf-schema", "validate", "--path", skb, "--strict"),
    ("okfkb", "validate", skb),
    ("okfkb", "validate", "k"),
    ("okf-schema", "validate", "--path", "k", "--strict"),
    ("okfreq", "validate", req),
    ("okf-schema", "validate", "--path", tier),
):
    code, out = log.cmd("head", root, *command)
    log.check(not NEW & set(codes(out)) and code == 0, f"{' '.join(command)}: none of W25-W28, exit {code}")

log("\n# C10: shipped bundles at the head")
SHIPPED = (
    "requirements/tiers",
    "examples/ai-llm-knowledge-base",
    "examples/okfkb-hw-knowledge-base",
    "examples/okfreq-examples/requirements/tiers",
)
for rel in SHIPPED:
    code, out = run("head", W, "okf-schema", "validate", "--path", rel)
    found = [c for c in codes(out) if c in NEW]
    tail = [line for line in out.split("\n") if line.strip()][-1]
    log(f"$ okf-schema validate --path {rel}\n  exit {code}, W25-W28: {found}, codes: {sorted(set(codes(out)))}\n  {tail}")
    log.check((W / rel).is_dir() and not found, f"{rel}: none of W25-W28")

log("\n# every other directory of the repository that holds an index.md (decision 7)")
tracked = subprocess.run(["git", "-C", str(W), "ls-files", "*index.md"], capture_output=True, text=True).stdout.split()
roots = []
for path in sorted(tracked, key=lambda p: p.count("/")):
    folder = path.rsplit("/", 1)[0] if "/" in path else "."
    if folder == "." or any(folder == r or folder.startswith(r + "/") for r in roots):
        continue
    roots.append(folder)
for rel in roots:
    if rel.startswith(("tests/", "docs/")):
        continue
    code, out = run("head", W, "okf-schema", "validate", "--path", rel)
    found = sorted({c for c in codes(out) if c in NEW})
    log(f"{rel}: exit {code}, W25-W28: {found}")
    if found:
        log("\n".join(line for line in out.split("\n") if re.search(r"\[W2[5-8]\]", line)))
log.close()

# ---------------------------------------------------------------- C13
log = Log("C13.txt")
log("# C13: base and head output compared with the lines of W25-W28 removed")
SUMMARY = re.compile(r"^(Bundle is conformant|No errors, but|Validation |\S*Validation )")


def normal(out):
    """Findings only: drop the new codes, the summaries, blank lines and file headers."""
    return sorted(
        line.rstrip()
        for line in out.split("\n")
        if re.match(r"\s+(ERROR|WARNING)", line) and not re.search(r"\[W2[5-8]\]", line)
    )


bundles = sorted({p.parent for p in (W / "tests" / "fixtures").rglob("index.md")}, key=lambda p: len(p.parts))
tops = []
for folder in bundles:
    if not any(folder.is_relative_to(top) for top in tops):
        tops.append(folder)
for kind in ("valid", "invalid"):
    base_dir = W / "tests" / "fixtures" / "bundle" / kind
    if base_dir.is_dir():
        tops = [t for t in tops if not t.is_relative_to(base_dir) and t != base_dir]
        tops += sorted(p for p in base_dir.iterdir() if p.is_dir())
tops += [W / rel for rel in SHIPPED]
log(f"{len(tops)} bundles")
COMMANDS = (
    ("okf-schema", "validate", "--path", "kb"),
    ("okf-schema", "validate", "--path", "kb", "--strict"),
    ("okfkb", "validate", "kb"),
    ("okf-schema", "lint", "--path", "kb", "--check"),
)
differences = []
for number, top in enumerate(tops):
    name = top.relative_to(W).as_posix()
    results = {}
    for side in ("base", "head"):
        root = V / "b" / side / "c13"
        if root.exists():
            shutil.rmtree(root)
        shutil.copytree(top, root / "kb")
        results[side] = [run(side, root, *command) for command in COMMANDS]
    for command, (bcode, bout), (code, out) in zip(COMMANDS, results["base"], results["head"]):
        new = sorted(set(codes(out)) & NEW)
        same = normal(bout) == normal(out)
        # only --strict may turn a passing run into a failing one
        exit_ok = code == bcode or ("--strict" in command and bcode == 0 and code == 1 and new)
        if not (same and exit_ok):
            differences.append(f"{name} {' '.join(command)}: exit {bcode}->{code}, same findings: {same}")
            log(differences[-1])
            log(f"--- base\n{bout}\n--- head\n{out}")
    new = sorted(set(codes(results["head"][0][1])) & NEW)
    log(f"{name}: exits base {[r[0] for r in results['base']]} head {[r[0] for r in results['head']]}; new codes {new}")
log.check(not differences, f"no difference beside W25-W28 on {len(tops)} bundles x {len(COMMANDS)} commands")
log.close()
