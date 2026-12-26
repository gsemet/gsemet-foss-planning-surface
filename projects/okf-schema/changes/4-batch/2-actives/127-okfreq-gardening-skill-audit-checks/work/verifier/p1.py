"""C1, C2, C4, C5, C6."""

import json

from common import *  # noqa: F403

say("=== C1")
root = project("c1")
strs = new(root, "strs", "A user reads reports")
a = new(root, "swrs", "Read one report", "--derives-from", strs)
b = new(root, "swrs", "Write one report", "--derives-from", strs)
c = new(root, "swrs", "Drop one report", "--derives-from", strs)
write(root / "tests/test_a.py", marker("tests", a))
write(root / "src/b.py", marker("implements", b))
_, plain = run(["validate", root])
run(["validate", root, "--prose"])
_, js = run(["validate", root, "--json"], quiet=True)
data = json.loads(js)
say("$ okfreq validate --json -> keys", sorted(data), "errors", data["errors"])
for line in data["warnings"]:
    say("  warnings:", line)
expected = {
    a: "has no implementation marker (@implements_req) in the source_dirs of config.yml.",
    b: "has no test marker (@tests_req) in the test_dirs of config.yml.",
    c: "has no implementation marker (@implements_req) in the source_dirs and no test "
    "marker (@tests_req) in the test_dirs of config.yml.",
}
for ident, tail in expected.items():
    want = f"W006 {doc(root, ident)}: {ident} {tail} {ADVICE}"
    say(f"exact text {ident}: in --json={data['warnings'].count(want)}, printed={want in plain}")
run(["lint", root, "--check"])
run(["lint", root])
run(["lint", root, "--check"])

say("\n=== C2")
root = project("c2")
strs = new(root, "strs", "A user reads reports", lifecycle="proposed")
ids = {}
for name in ["draft", "deprecated", "superseded", "exempt", "strsonly", "both", "approved", "shipped"]:
    if name == "strsonly":
        continue
    ids[name] = new(
        root,
        "swrs",
        f"Do {name} work",
        "--derives-from",
        strs,
        lifecycle="draft" if name == "draft" else "proposed",
    )
edit(doc(root, ids["deprecated"]), "req_lifecycle: proposed", "req_lifecycle: deprecated")
target = doc(root, ids["both"]).relative_to(root / "requirements/tiers").as_posix()
edit(
    doc(root, ids["superseded"]),
    "req_lifecycle: proposed",
    f"req_lifecycle: superseded\nsuperseded_by: /{target}",
)
add_front(doc(root, ids["exempt"]), "annotation_exemption: true\nexemption_reason: Declarative only.")
edit(
    doc(root, ids["approved"]),
    "req_lifecycle: proposed",
    "req_lifecycle: approved\napproved_by: owner@example.com\napproved_at: 2026-12-01T09:00:00+01:00",
)
edit(doc(root, ids["shipped"]), "req_lifecycle: proposed", "req_lifecycle: shipped")
schema = root / "requirements/tiers/_schema/base.schema.yaml"
edit(schema, "    - superseded\n    description", "    - superseded\n    - shipped\n    description")
edit(schema, "      superseded: deprecated\n", "      superseded: deprecated\n      shipped: stable\n")
write(root / "src/both.py", marker("implements", ids["both"]))
write(root / "tests/test_both.py", marker("tests", ids["both"]))
say("ids:", ids, "StRS without marker:", strs)
_, out = run(["validate", root])
reported = {name for name, ident in ids.items() if any(f" {ident} " in l for l in w006(out))}
say("W006 for:", sorted(reported), "| lines:", len(w006(out)), "| StRS named:", any(strs in l for l in w006(out)))

say("\n=== C4 / C5")
root = project("c4")
strs = new(root, "strs", "A user reads reports")
a = new(root, "swrs", "Read one report", "--derives-from", strs)
write(root / "tests/test_a.py", marker("tests", a))
run(["lint", root], quiet=True)
# make the navigation stale, to see whether lint writes
index = root / "requirements/tiers/index.md"
original_index = index.read_text(encoding="utf-8")
want_tail = (
    f"{doc(root, a)}: {a} has no implementation marker (@implements_req) in the source_dirs "
    f"of config.yml. {ADVICE} (missing_markers: error)"
)
for value in [None, "warning", "error", "strict"]:
    set_key(root, "missing_markers", value)
    b2 = new(root, "swrs", "Probe nothing", "--derives-from", strs, lifecycle="draft") if value is None else None
    say(f"\n--- missing_markers: {value if value else '(absent)'}")
    for args in (["validate"], ["lint", "--check"], ["lint"]):
        if args == ["lint"]:
            # stale navigation again, so a lint that writes is visible
            for extra in (root / "requirements/tiers/swrs").rglob("index.md"):
                extra.unlink()
        before = snapshot(root)
        _, out = run([*args, root])
        after = snapshot(root)
        changed = sorted(k for k in set(before) | set(after) if before.get(k) != after.get(k))
        say(f"  files changed: {changed}")
        if value == "error":
            say(f"  exact error text present: {want_tail in out}; W006 lines: {len(w006(out))}")
        elif value != "strict":
            say(f"  W006 lines: {len(w006(out))}")
        else:
            say(f"  Traceback: {'Traceback' in out}")
    if value == "error":
        _, js = run(["validate", root, "--json"], quiet=True)
        say("  validate --json errors:", json.loads(js)["errors"], "warnings:", json.loads(js)["warnings"])
        run(["status", root])

say("\n--- error + a link that leaves tiers/ (junction)")
import _winapi

set_key(root, "missing_markers", "error")
outside = SCRATCH / "c4-outside"
outside.mkdir(exist_ok=True)
link = root / "requirements/tiers/swrs/away"
_winapi.CreateJunction(str(outside), str(link))
for args in (["validate"], ["lint", "--check"], ["lint"]):
    run([*args, root])
link.rmdir()
outside.rmdir()

say("\n=== C5")
write(root / "src/a.py", marker("implements", a))
say("config tail:", config(root).read_text(encoding="utf-8").splitlines()[-1])
run(["lint", root], quiet=True)
run(["validate", root])
run(["lint", root, "--check"])

say("\n=== C6")
root = project("c6")
strs = new(root, "strs", "A user reads reports")
a = new(root, "swrs", "Read one report", "--derives-from", strs)
b = new(root, "swrs", "Write one report", "--derives-from", strs)
edit(config(root), "'@implements_req'", "'@code_for'")
edit(config(root), "'@tests_req'", "'@check_for'")
write(root / "src/a.py", f"# @code_for {a}\n# @implements_req {b}\n")
write(root / "tests/test_a.py", f"# @check_for {a}\n# @tests_req {b}\n")
_, out = run(["validate", root])
say("W006 count:", len(w006(out)), "| names a:", any(f" {a} " in l for l in w006(out)))
