"""C8-C11, C15, C27, C29: exact stderr, exit 1, project unchanged."""

from __future__ import annotations

import _winapi
import json

from probe_common import *  # noqa: F403

C = "SwRS-DEMO-CORE-{:03d}".format
X = "SwRS-DEMO-EXPORT-{:03d}".format
BASE = ("purge", "--path", "requirements")


def base() -> Path:
    p = new_project("refusals/base")
    write_req(p, "StRS-DEMO-CORE-001", tier="StRS")
    write_req(p, C(2), "proposed")
    write_req(p, C(3), "superseded", f"superseded_by: ../core/{C(7)}.md\n")
    write_req(p, C(5), "deprecated")
    write_req(p, C(7), "proposed")
    ok(p, "update-coverage", "requirements")
    ok(p, "lint", "requirements")
    return p


BASE_PROJECT = base()


def case(name: str) -> Path:
    return copy(BASE_PROJECT, f"refusals/{name}")


def refused(claim: str, p: Path, lines: list[str], *args: str) -> None:
    for extra in ((), ("--yes",)):
        before = snapshot(p)
        result = run(p, *BASE, *args, *extra)
        want = "Error: " + "\n".join(lines) + "\n"
        check(f"{claim} {' '.join(extra) or 'preview'}: exact stderr, exit 1, no stdout, unchanged",
              result.returncode == 1 and result.stderr == want and not result.stdout and snapshot(p) == before,
              f"wanted {want!r} got {result.stderr!r}")


def line_of(p: Path, identifier: str, needle: str) -> int:
    lines = req(p, identifier).read_text("utf-8").split("\n")
    return next(i for i, line in enumerate(lines, 1) if needle in line)


head = f"cannot purge {C(3)} (now {C(7)}): cited by "

# --- C8 ------------------------------------------------------------------------------------------
say("== control: the base has no blocker")
result = run(case("control"), *BASE)
check("control: base previews with exit 0", result.returncode == 0 and "To purge: 2 requirements" in result.stdout)

FIELDS = [
    ("derives_from", f"derives_from: [StRS-DEMO-CORE-001, {C(3)}]\n"),
    ("depends_on", f"depends_on: [{C(3)}]\n"),
    ("relates_to", f"relates_to: [{C(3)}]\n"),
    ("replaced_by", f"replaced_by: [{C(3)}]\n"),
    ("superseded_by", f"superseded_by: ../core/{C(3)}.md\n"),
    ("description", f"description: When asked, the tool SHALL act as {C(3)} did.\n"),
    ("my_note", f"my_note: see {C(3)}\n"),
]
for field, fields in FIELDS:
    say(f"\n== C8 frontmatter field {field}")
    p = case(f"c8-{field}")
    write_req(p, C(2), "proposed", fields)
    refused(f"C8 {field}", p, [head + f"{C(2)} ({field})"])

BODIES = [
    ("plain", f"\nIt replaces {C(3)} here.\n", C(3)),
    ("scenario", f"\nSee {C(3)}#S2 for that.\n", f"{C(3)}#S2"),
    ("code", f"\n```text\nrun {C(3)}\n```\n", f"run {C(3)}"),
    ("link", f"\nSee [the old one](../core/{C(3)}.md).\n", "the old one"),
]
for name, body, needle in BODIES:
    say(f"\n== C8 body: {name}")
    p = case(f"c8-body-{name}")
    write_req(p, C(2), "proposed", body=body)
    say(body.strip())
    refused(f"C8 body {name}", p, [head + f"{C(2)} (body, line {line_of(p, C(2), needle)})"])

# --- C9 (the verbs, counted and not, are in matrix-r1.md) ----------------------------------------
say("\n== C9: a marker on an StRS")
p = case("c9-strs")
write_req(p, "StRS-DEMO-CORE-002", "deprecated", tier="StRS")
(p / "src").mkdir()
(p / "src/export.py").write_text("\n" * 3 + "# @implements_req StRS-DEMO-CORE-002\n", encoding="utf-8")
refused("C9 StRS marker", p, ["cannot purge StRS-DEMO-CORE-002 (no replacement): markers in src/export.py:4"])

say("\n== section 6: cited by a requirement and by a marker gives both lines")
p = case("c9-both")
write_req(p, C(2), "proposed", f"relates_to: [{C(3)}]\n")
(p / "src").mkdir()
(p / "tests").mkdir()
(p / "src/export.py").write_text(f"# @implements_req {C(3)}\n", encoding="utf-8")
(p / "tests/test_export.py").write_text(f"\n# @tests_req {C(3)}\n", encoding="utf-8")
refused("section 6 both", p, [head + f"{C(2)} (relates_to)",
        f"cannot purge {C(3)} (now {C(7)}): markers in src/export.py:1, tests/test_export.py:2"])

# --- C10 -----------------------------------------------------------------------------------------
say("\n== C10: what does not block")
p = case("c10")
write_req(p, C(3), "superseded", f"superseded_by: ../core/{C(7)}.md\n", f"\nSee {C(5)} and [it](../core/{C(5)}.md).\n")
write_req(p, C(5), "deprecated", f"relates_to: [{C(3)}]\n")
write_req(p, C(30), "proposed")
write_req(p, C(2), "proposed",
          f"external_id: {C(3)}\nexternal_url: https://tracker.example.com/{C(3)}\n"
          f"description: When asked, the tool SHALL follow https://tracker.example.com/item/{C(5)} today.\n",
          f"\nSee https://tracker.example.com/browse/{C(3)} and {C(30)}.\n")
(p / "docs").mkdir()
(p / "docs/note.md").write_text(f"# Note\n\nOld: {C(3)}\n", encoding="utf-8")
ok(p, "update-coverage", "requirements")
ok(p, "lint", "requirements")
links = req(p, C(7)).read_text("utf-8")
check("C10 setup: C007 has supersedes and a Links entry naming the purged one",
      f"- {C(3)}" in links and f"[{C(3)}]" in links)
check("C10 setup: StRS derived_by names the purged ones", C(3) in req(p, "StRS-DEMO-CORE-001").read_text("utf-8"))
result = run(p, *BASE)
check("C10 preview not blocked, the doc listed with file and line",
      result.returncode == 0 and "Cited elsewhere, not changed: 1\n  docs/note.md:3: " + C(3) + "\n" in result.stdout,
      result.stderr)
result = run(p, *BASE, "--yes")
check("C10 --yes purges; C0030 stays", result.returncode == 0 and not exists(p, C(3)) and not exists(p, C(5))
      and exists(p, C(30)), result.stderr)

# --- C11 -----------------------------------------------------------------------------------------
say("\n== C11: two blocked, one free")
p = case("c11")
write_req(p, C(4), "deprecated")
write_req(p, C(2), "proposed", f"relates_to: [{C(3)}]\n")
(p / "src").mkdir()
(p / "src/a.py").write_text(f"# @implements_req {C(4)}\n", encoding="utf-8")
refused("C11", p, [head + f"{C(2)} (relates_to)", f"cannot purge {C(4)} (no replacement): markers in src/a.py:1"])
check("C11 the free third requirement is not deleted", exists(p, C(5)))

# --- C15 -----------------------------------------------------------------------------------------
broken = f"{C(3)} is superseded, but superseded_by names no requirement: correct it first (okfreq validate)."
for name, field in (("absent", ""), ("nothing", "superseded_by: ../core/SwRS-DEMO-CORE-099.md\n")):
    say(f"\n== C15 superseded_by {name}")
    p = case(f"c15-{name}")
    write_req(p, C(3), "superseded", field)
    refused(f"C15 superseded_by {name}", p, [broken])

say("\n== C15 supersession in a circle")
p = case("c15-cycle")
write_req(p, C(3), "superseded", f"superseded_by: ../core/{C(8)}.md\n")
write_req(p, C(8), "superseded", f"superseded_by: ../core/{C(3)}.md\n")
refused("C15 cycle", p, [f"supersession cycle {C(3)} -> {C(8)} -> {C(3)}: correct it first."])

say("\n== C15 an existing --mapping file")
p = case("c15-mapping")
(p / "old.yml").write_text("a: b\n", encoding="utf-8")
refused("C15 --mapping", p, ["old.yml already exists; choose another name."], "--mapping", "old.yml")

say("\n== C15 a file to change resolves outside the project (junction)")
p = case("c15-leaves")
outside = fresh("refusals/outside-c15")
_winapi.CreateJunction(str(outside), str(p / "requirements/mappings"))
import datetime
name = f"requirements/mappings/purge-{datetime.date.today().isoformat()}-1.yml"
for extra in ((), ("--yes",)):
    result = run(p, *BASE, *extra)
    check(f"C15 leaves the project {extra}", result.returncode == 1 and not result.stdout
          and result.stderr == f"Error: {name} leaves the project; it is not changed.\n"
          and not list(outside.iterdir()) and exists(p, C(3)), result.stderr)
os.rmdir(p / "requirements/mappings")

say("\n== section 6: all refusals together")
p = case("c15-all")
write_req(p, C(2), "proposed", f"relates_to: [{C(3)}]\n")
write_req(p, C(8), "superseded")
(p / "old.yml").write_text("a: b\n", encoding="utf-8")
refused("section 6 together", p, [
    head + f"{C(2)} (relates_to)",
    f"{C(8)} is superseded, but superseded_by names no requirement: correct it first (okfreq validate).",
    "old.yml already exists; choose another name."], "--mapping", "old.yml")

# --- C27 -----------------------------------------------------------------------------------------
say("\n== C27 a superseded requirement of export points into core")
p = case("c27-scope")
write_req(p, X(2), "superseded", f"superseded_by: ../core/{C(3)}.md\n")
write_req(p, C(3), "superseded", f"superseded_by: ../core/{C(7)}.md\n")
ok(p, "update-coverage", "requirements")
refused("C27 --scope core", p, [head + f"{X(2)} (superseded_by)"], "--scope", "core")
q = copy(p, "refusals/c27-export-first")
first = run(q, *BASE, "--scope", "export", "--yes")
second = run(q, *BASE, "--scope", "core", "--yes")
check("C27 purging export first, then core, succeeds", first.returncode == 0 and second.returncode == 0
      and not exists(q, X(2)) and not exists(q, C(3)))
q = copy(p, "refusals/c27-all")
result = run(q, *BASE, "--yes")
check("C27 purging every scope succeeds", result.returncode == 0 and not exists(q, X(2)) and not exists(q, C(3)))

say("\n== C27 a requirement with the project's own `archived` blocks, without --scope")
p = case("c27-archived")
write_req(p, C(2), "archived", f"superseded_by: ../core/{C(3)}.md\n")
refused("C27 archived", p, [head + f"{C(2)} (superseded_by)"])

say("\n== C27 replaced_by, and a chain that gives null")
p = case("c27-replaced")
write_req(p, C(3), "superseded", f"superseded_by: ../core/{C(5)}.md\nreplaced_by: [{C(7)}, {C(2)}]\n")
result = run(p, *BASE)
check("C27 preview: null chain, others in the order of replaced_by",
      f"  {C(3)} (superseded, no replacement in force, also replaced by {C(7)}, {C(2)}): " in result.stdout)
result = run(p, *BASE, "--mapping", "m.yml", "--yes")
text = (p / "m.yml").read_text("utf-8") if (p / "m.yml").exists() else ""
say("m.yml:\n" + text)
check("C27 entry is null although another replacement is in force",
      f"{C(3)}: null  # also replaced by {C(7)}, {C(2)}\n" in text)
p = case("c27-json")
write_req(p, C(3), "superseded", f"superseded_by: ../core/{C(5)}.md\nreplaced_by: [{C(7)}]\n")
result = run(p, *BASE, "--mapping", "m.json", "--yes")
data = json.loads((p / "m.json").read_text("utf-8"))
say("m.json:\n" + json.dumps(data))
check("C27 .json valid, null, the other in the report",
      data == {C(3): None, C(5): None} and f"also replaced by {C(7)}" in result.stdout)

# --- C6 ------------------------------------------------------------------------------------------
say("\n== C6 every mapping shape, read back by okfreq trace-compare")
p = new_project("refusals/c6")
write_req(p, "StRS-DEMO-CORE-001", tier="StRS")
sup = lambda target, scope="core": f"superseded_by: ../{scope}/{target}.md\n"
# direct 1->2; chain 3->4->5->6; two olds 7,8->9; through export 10->X1->X2 (in force);
# ends on draft 11->12; ends on deprecated 13->14; deprecated 15.
write_req(p, C(1), "superseded", sup(C(2)))
write_req(p, C(2))
write_req(p, C(3), "superseded", sup(C(4)))
write_req(p, C(4), "superseded", sup(C(5)))
write_req(p, C(5), "superseded", sup(C(6)))
write_req(p, C(6))
write_req(p, C(7), "superseded", sup(C(9)))
write_req(p, C(8), "superseded", sup(C(9)))
write_req(p, C(9))
write_req(p, C(10), "superseded", sup(X(1), "export"))
write_req(p, X(1), "superseded", sup(X(2), "export"))
write_req(p, X(2))
write_req(p, C(11), "superseded", sup(C(12)))
write_req(p, C(12), "draft")
write_req(p, C(13), "superseded", sup(C(14)))
write_req(p, C(14), "deprecated")
write_req(p, C(15), "deprecated")
ok(p, "update-coverage", "requirements")
ok(p, "lint", "requirements")
trace_before = ok(p, "trace", ".", "--json").stdout
result = run(p, *BASE, "--scope", "core", "--mapping", "m.yml", "--yes")
text = (p / "m.yml").read_text("utf-8") if (p / "m.yml").exists() else ""
say("m.yml:\n" + text)
expected = {1: C(2), 3: C(6), 4: C(6), 5: C(6), 7: C(9), 8: C(9), 10: X(2), 11: C(12), 13: "null",
            14: "null", 15: "null"}
want = "".join(f"{C(n)}: {v}\n" for n, v in expected.items())
check("C6 the mapping holds exactly the purged IDs, natural order, each case", text == want, text)
check("C6 the retired export one stays", exists(p, X(1)) and result.returncode == 0, result.stderr)
(p.parent / "c6-before.json").write_text(trace_before, encoding="utf-8")
(p.parent / "c6-after.json").write_text(ok(p, "trace", ".", "--json").stdout, encoding="utf-8")
result = run(p, "trace-compare", "../c6-before.json", "../c6-after.json", "--mapping", "m.yml")
check("C6 the reader of trace-compare reads it", result.returncode == 0, result.stderr)

# --- C29 -----------------------------------------------------------------------------------------
say("\n== C29 a scope that only requirements carry")
p = case("c29")
write_req(p, "SwRS-DEMO-LEGACY-001", "deprecated")
write_req(p, "SwRS-DEMO-LEGACY-002", "proposed")
q = copy(p, "refusals/c29-run")
result = run(q, *BASE, "--scope", "LEGACY", "--yes")
check("C29 --scope legacy purges its retired requirements only", result.returncode == 0
      and "scope legacy\n" in result.stdout and not exists(q, "SwRS-DEMO-LEGACY-001")
      and exists(q, "SwRS-DEMO-LEGACY-002") and exists(q, C(3)) and exists(q, C(5)), result.stderr)
refused("C29/C15 unknown scope with a requirement-only scope", p,
        ["unknown scope: nope; config.yml has: core, export; requirements also have: legacy"], "--scope", "nope")
refused("C29 unknown scope, every requirement in a configured scope", case("c29-configured"),
        ["unknown scope: nope; config.yml has: core, export"], "--scope", "nope")
save("refusals.log")
