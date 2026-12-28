"""C7c: okfreq leaves W27 out and reports W25, W26, W28 with unchanged exit codes."""

import shutil

from lib import Log, V, codes, make

log = Log("C7c.txt")
log("# C7c: okfreq init, first 'okfreq new strs', then validate, lint --check, lint")
NEW_STRS = (
    "okfreq", "new", "strs", "A user reads the report", "--description",
    "The tool SHALL print a report.", "--project", "demo", "--user-need", "Users read reports.",
)


def fresh(side, case):
    root = make(side, case, {"keep": "x"}, name="pad")
    for command in (("okfreq", "init", "."), NEW_STRS):
        code, out = log.cmd(side, root, *command)
        assert code == 0, out
    return root


def tiers(root):
    for rel in (".agents/requirements", "requirements"):
        if (root / rel / "tiers").is_dir():
            return rel
    raise AssertionError("no tiers")


root = fresh("head", "c7c")
req = tiers(root)
for command in (("okfreq", "validate", req), ("okfreq", "lint", req, "--check")):
    code, out = log.cmd("head", root, *command)
    log.check("W27" not in codes(out) and "W27" not in out, f"{' '.join(command)}: no W27 (exit {code}, {codes(out)})")
code, out = log.cmd("head", root, "okf-schema", "validate", "--path", f"{req}/tiers")
log.check("W27" in codes(out), f"okf-schema validate on tiers/ before the index is written: W27 ({codes(out)})")
code, out = log.cmd("head", root, "okfreq", "lint", req)
log.check("W27" not in out and code == 0, f"okfreq lint: no W27, exit {code}")
code, out = log.cmd("head", root, "okf-schema", "validate", "--path", f"{req}/tiers")
log.check("W27" not in codes(out), f"okf-schema validate on tiers/ after the index is written: no W27 ({codes(out)})")

log("\n# W25, W26, W28 on tiers/: printed by the three, exit codes as at the base")
base_root = fresh("head", "c7c-src")
assert log.cmd("head", base_root, "okfreq", "lint", req)[0] == 0
tree = base_root / req / "tiers"


def edit(path, function):
    path.write_bytes(function(path.read_text(encoding="utf-8")).encode("utf-8"))


def unreadable(t):
    edit(t / "index.md", lambda s: "---\n- a\n---\n" + (s.split("---\n", 2)[2] if s.startswith("---") else s))


def bad_date(t):
    edit(t / "index.md", lambda s: "---\nd: 2026-13-45\n---\n" + (s.split("---\n", 2)[2] if s.startswith("---") else s))


def delimiter(t):
    target = next(p for p in sorted(t.rglob("*.md")) if p.name not in ("index.md", "log.md"))
    edit(target, lambda s: s.replace("\n---\n", "\n--- \n", 1))


def delimiter_root(t):
    edit(t / "index.md", lambda s: s.replace("\n---\n", "\n----\n", 1) if s.startswith("---") else '---\nokf_version: "0.3"\n----\n' + s)


def logprose(t):
    edit(t / "log.md", lambda s: "# Log\n\nWe changed things.\n")


log(f"tiers/index.md of the source:\n{(tree / 'index.md').read_text(encoding='utf-8')}")
for name, code_name, breaker in (
    ("W25-list", "W25", unreadable),
    ("W25-bad-date", "W25", bad_date),
    ("W26-requirement", "W26", delimiter),
    ("W26-root-index", "W26", delimiter_root),
    ("W28-log", "W28", logprose),
):
    log(f"\n## {name}")
    for command in (("okfreq", "validate", req), ("okfreq", "lint", req, "--check"), ("okfreq", "lint", req)):
        results = {}
        for side in ("base", "head"):
            target = V / "b" / side / "c7c-x"
            if target.exists():
                shutil.rmtree(target)
            shutil.copytree(base_root, target)
            breaker(target / req / "tiers")
            results[side] = log.cmd(side, target, *command)
        code, out = results["head"]
        bcode, bout = results["base"]
        log.check(code_name in codes(out) and "Traceback" not in out, f"{name}: {command[1]} {command[-1] if command[-1].startswith('--') else ''} prints {code_name} ({codes(out)})")
        log.check(code == bcode or "Traceback" in bout, f"{name}: {command[1]} exit {code}, base {bcode}{' (base traceback)' if 'Traceback' in bout else ''}")
log.close()
