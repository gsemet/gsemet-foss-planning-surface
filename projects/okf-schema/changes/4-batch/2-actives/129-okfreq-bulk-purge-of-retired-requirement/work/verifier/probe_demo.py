"""C1-C7, C12-C14 on the prepared project of section 5, by the real CLI."""

from __future__ import annotations

import datetime
import json
import re

from probe_common import *  # noqa: F403

project = new_project("demo/base")
c = project / "requirements/config.yml"
c.write_text(c.read_text("utf-8").replace("derives_from: [StRS], approval_lock: false", "derives_from: [StRS], approval_lock: true"), encoding="utf-8")
new = ("--project", "DEMO", "--description", "When asked, the tool SHALL act.", "--path", "requirements")
ok(project, "new", "strs", "A user acts", "--scope", "core", "--lifecycle", "proposed",
   "--user-need", "Users need it.", *new)
for number in range(1, 9):
    ok(project, "new", "swrs", f"It acts {number}", "--scope", "core", "--derives-from",
       "StRS-DEMO-CORE-001", "--lifecycle", "draft" if number == 1 else "proposed", *new)
req_ = lambda n: f"SwRS-DEMO-CORE-{n:03d}"
# The files go to the scope folders of section 5.
for tier in ("strs", "swrs"):
    folder = project / "requirements/tiers" / tier
    (folder / "core").mkdir(exist_ok=True)
    for path in folder.glob("*.md"):
        if path.name not in ("index.md", "log.md"):
            path.rename(folder / "core" / path.name)
ok(project, "supersede", req_(3), req_(7), "--yes", "--path", "requirements")
ok(project, "supersede", req_(4), req_(7), req_(8), "--yes", "--path", "requirements")
ok(project, "archive", req_(5), "--path", "requirements", "--yes")
for number in (6, 7):
    edit(project, req_(number), "req_lifecycle: proposed",
         "req_lifecycle: approved\napproved_by: reviewer@example.com\napproved_at: 2026-01-02T09:00:00+01:00")
(project / "docs").mkdir()
(project / "docs/export.md").write_text(
    "# Export\n" + "\n" * 10 + f"See {req_(3)} for the format.\n", encoding="utf-8")
ok(project, "update-coverage", "requirements")
ok(project, "lint", "requirements")
config = project / "requirements/config.yml"
say("lifecycles before: " + ", ".join(
    f"{n}:{re.search(r'req_lifecycle: (\w+)', req(project, req_(n)).read_text('utf-8'))[1]}"
    for n in range(1, 9)))
say("config.yml before (tail):\n" + "\n".join(config.read_text("utf-8").splitlines()[-6:]))
baseline = copy(project, "demo/baseline")

# --- C1 ------------------------------------------------------------------------------------------
say("\n== C1: preview")
before = snapshot(project)
result = run(project, "purge", "--path", "requirements")
P = "requirements/tiers/swrs/core"
expected = f"""To purge: 3 requirements (2 superseded, 1 deprecated), all scopes
  SwRS-DEMO-CORE-003 (superseded, now SwRS-DEMO-CORE-007): {P}/SwRS-DEMO-CORE-003.md
  SwRS-DEMO-CORE-004 (superseded, now SwRS-DEMO-CORE-007, also replaced by SwRS-DEMO-CORE-008): {P}/SwRS-DEMO-CORE-004.md
  SwRS-DEMO-CORE-005 (deprecated, no replacement): {P}/SwRS-DEMO-CORE-005.md
Requirements whose generated fields change: 3
  requirements/tiers/strs/core/StRS-DEMO-CORE-001.md
  {P}/SwRS-DEMO-CORE-007.md
  {P}/SwRS-DEMO-CORE-008.md
Cited elsewhere, not changed: 1
  docs/export.md:12: SwRS-DEMO-CORE-003
Nothing was written. Pass --yes to purge.
"""
check("C1 stdout is the exact text of section 5", result.stdout == expected, result.stdout)
check("C1 exit 0, empty stderr", result.returncode == 0 and not result.stderr, result.stderr)
check("C1 project byte for byte unchanged", snapshot(project) == before)

# --- C2, C4, C5, C7, C12, C13, C14 ---------------------------------------------------------------
say("\n== C2/C5/C12/C13/C14: purge --yes")
trace_before = ok(project, "trace", ".", "--json").stdout
log = project / "requirements/tiers/log.md"
log_before = log.read_bytes()
config_before = config.read_text("utf-8")
texts = {n: req(project, req_(n)).read_text("utf-8") for n in range(1, 9)}
strs_before = req(project, "StRS-DEMO-CORE-001").read_text("utf-8")
preview = run(project, "purge", "--path", "requirements", show=False).stdout
result = run(project, "purge", "--path", "requirements", "--yes")
after = snapshot(project)
today = datetime.date.today().isoformat()
closing = result.stdout[len(preview) - len("Nothing was written. Pass --yes to purge.\n"):]
total = len(list((baseline / "requirements/tiers").rglob("*RS-*.md")))
want = (f"Purged 3 requirements. Trace check: OK: {total} requirements before, {total - 3} after, 3 mapped; "
        "files, marker counts and scenario fragments are the same.\n"
        f"Mapping: requirements/mappings/purge-{today}-1.yml\n"
        "Run okfreq update-coverage and okfreq lint to refresh generated fields and indexes.\n")
check("section 5: same report without its last line, then the three closing lines",
      result.returncode == 0 and closing == want, repr(closing))
diff = difference(before, after)
say("diff: " + json.dumps(diff, indent=1))
check("C2 exactly the superseded and deprecated files are gone",
      diff["removed"] == [f"{P}/{req_(n)}.md" for n in (3, 4, 5)])
check("C2 draft, proposed and approved are there", all(exists(project, req_(n)) for n in (1, 2, 6, 7, 8)))
check("C2/section 4: index.md files and folders stay",
      not [p for p in diff["removed"] if p.endswith("index.md")])

config_after = config.read_text("utf-8")
say("config.yml after (tail):\n" + "\n".join(config_after.splitlines()[-9:]))
check("C4 the purged IDs are in retired_ids", all(req_(n) in config_after for n in (3, 4, 5)))
check("C4 comments of config.yml kept", "# kept comment of the scopes" in config_after)
others = [l for l in config_before.splitlines() if "retired_ids" not in l]
check("C4 every other line of config.yml is unchanged",
      all(l in config_after.splitlines() for l in others))

log_after = log.read_bytes()
added = [l for l in log_after.decode().splitlines() if l not in log_before.decode().splitlines()]
say("log lines added:\n" + "\n".join(added))
entry = (f"- Purged 3 retired requirements (all scopes): 2 superseded, 1 deprecated. Their numbers are "
         f"never reused. Old ID to replacement: `requirements/mappings/purge-{today}-1.yml`.")
entries = [l for l in added if l.startswith("- ")]
check("C5 exactly one entry, with the text of section 4", entries == [entry], repr(added))
# Former lines byte for byte: removing the added bytes gives the former file.
old_lines = log_before.splitlines(keepends=True)
new_lines = log_after.splitlines(keepends=True)
it = iter(new_lines)
check("C5 the former lines are kept byte for byte, in order", all(line in it for line in old_lines))
check("C12 log entry does not name the approved requirement", req_(7) not in "\n".join(added))

mapping = project / f"requirements/mappings/purge-{today}-1.yml"
say(f"mapping file:\n{mapping.read_text('utf-8')}")
check("C6/C7 mapping at the place of section 4, with the comment",
      mapping.read_text("utf-8") == f"{req_(3)}: {req_(7)}\n{req_(4)}: {req_(7)}  # also replaced by {req_(8)}\n{req_(5)}: null\n")


def keeps(number):
    def strip(text):
        text = re.sub(r"(?m)^(derived_by|supersedes):.*\n(?:[ \t]*- .*\n)*", "", text)
        return re.sub(r"(?ms)\n*^#+ Links.*?(?=^#{1,2} |\Z)", "\n", text)
    now = req(project, req_(number)).read_text("utf-8")
    import difflib
    say("\n".join(difflib.unified_diff(texts[number].splitlines(), now.splitlines(),
                                       f"{req_(number)} before", f"{req_(number)} after", lineterm="", n=1)))
    return strip(now) == strip(texts[number]), now


for number in (7, 8):
    same, now = keeps(number)
    check(f"C12 {req_(number)} keeps every byte but supersedes, derived_by and Links", same)
    if number == 7:
        check("C12 approved one keeps approved_by and approved_at",
              "approved_by: reviewer@example.com\napproved_at: 2026-01-02T09:00:00+01:00" in now)
        check("C12 preview lists it with no mark", f"\n  {P}/{req_(7)}.md\n" in preview)
for number in (1, 2, 6):
    check(f"{req_(number)} untouched", req(project, req_(number)).read_text("utf-8") == texts[number])
check("no purged ID left under tiers/*RS files",
      not any(req_(n) in p.read_text("utf-8") for p in (project / "requirements/tiers").rglob("*RS-*.md") for n in (3, 4, 5)))

say("\n== C14")
(project.parent / "trace-before.json").write_text(trace_before, encoding="utf-8")
(project.parent / "trace-after.json").write_text(ok(project, "trace", ".", "--json").stdout, encoding="utf-8")
result = run(project, "trace-compare", "../trace-before.json", "../trace-after.json", "--mapping", str(mapping))
check("C14 trace-compare with the written mapping exits 0", result.returncode == 0, result.stderr)

say("\n== C13")
run(project, "update-coverage", "requirements")
run(project, "lint", "requirements")
for args in (("validate", "requirements"), ("update-coverage", "requirements", "--check"),
             ("lint", "requirements", "--check")):
    result = run(project, *args)
    check(f"C13 {' '.join(args)} exits 0", result.returncode == 0)
baseline_copy = copy(baseline, "demo/baseline-validate")
say("-- validate on the untouched baseline, for the new findings")
old = run(baseline_copy, "validate", "requirements")
now = run(project, "validate", "requirements", show=False)
codes = lambda r: sorted(set(re.findall(r"\b([EW]\d+)\b", r.stdout + r.stderr)))
say(f"finding codes before {codes(old)} after {codes(now)}")
new_codes = set(codes(now)) - set(codes(old))
check("C13 the only new finding code is W2 (or none)", new_codes <= {"W2"}, str(new_codes))

say("\n== C7: second purge the same day gives -2")
ok(project, "archive", req_(2), "--path", "requirements", "--yes")
result = run(project, "purge", "--path", "requirements", "--yes")
check("C7 second purge writes -2", (project / f"requirements/mappings/purge-{today}-2.yml").is_file()
      and result.returncode == 0)

say("\n== C7: --mapping")
for name in ("out/map.yml", "out/map.json"):
    p = copy(baseline, "demo/opt")
    (p / "out").mkdir()
    result = run(p, "purge", "--path", "requirements", "--mapping", name, "--yes")
    text = (p / name).read_text("utf-8")
    say(f"{name}:\n{text}")
    check(f"C7 --mapping {name} written there, no mappings/ folder",
          result.returncode == 0 and not (p / "requirements/mappings").exists())
    if name.endswith("json"):
        check("C7/C27 .json is valid JSON with the IDs",
              json.loads(text) == {req_(3): req_(7), req_(4): req_(7), req_(5): None})
        check("C27 .json: the other replacement is in the report", f"also replaced by {req_(8)}" in result.stdout)
p = copy(baseline, "demo/opt")
(p / "taken.yml").write_text("x: y\n", encoding="utf-8")
for extra in ((), ("--yes",)):
    before = snapshot(p)
    result = run(p, "purge", "--path", "requirements", "--mapping", "taken.yml", *extra)
    check(f"C7/C15 existing --mapping file refused {extra}",
          result.returncode == 1 and result.stderr == "Error: taken.yml already exists; choose another name.\n"
          and not result.stdout and snapshot(p) == before, result.stderr)

say("\n== C3: --scope, in another case")
p = copy(baseline, "demo/scope")
write_req(p, "SwRS-DEMO-EXPORT-001", "deprecated")
write_req(p, "SwRS-DEMO-EXPORT-002", "proposed")
ok(p, "update-coverage", "requirements")
for scope in ("export", "EXPORT"):
    q = copy(p, "demo/scope-run")
    result = run(q, "purge", "--path", "requirements", "--scope", scope, "--yes")
    check(f"C3 --scope {scope} purges export only",
          result.returncode == 0 and not exists(q, "SwRS-DEMO-EXPORT-001")
          and all(exists(q, req_(n)) for n in (3, 4, 5)) and "scope export\n" in result.stdout)
q = copy(p, "demo/scope-run")
result = run(q, "purge", "--path", "requirements", "--scope", "Core", "--yes")
check("C3 --scope Core purges core only", result.returncode == 0 and exists(q, "SwRS-DEMO-EXPORT-001")
      and not any(exists(q, req_(n)) for n in (3, 4, 5)))

say("\n== C4: the highest number is purged, okfreq new does not give it again")
p = copy(baseline, "demo/number")
new_export = ("new", "swrs", "Export", "--scope", "export", "--derives-from", "StRS-DEMO-CORE-001", *new)
ok(p, *new_export)
ok(p, *new_export)
ok(p, "archive", "SwRS-DEMO-EXPORT-002", "--path", "requirements", "--yes")
ok(p, "update-coverage", "requirements")
run(p, "purge", "--path", "requirements", "--scope", "export", "--yes")
result = run(p, *new_export)
check("C4 the next export requirement is 003, not the purged 002",
      exists(p, "SwRS-DEMO-EXPORT-003") and not exists(p, "SwRS-DEMO-EXPORT-002"))

say("\n== section 5 / C13: the log links to a purged file")
p = copy(baseline, "demo/loglink")
history = p / "requirements/tiers/log.md"
history.write_text(history.read_text("utf-8") + "\n## 2026-01-01\n\n- Added [the old one](swrs/core/SwRS-DEMO-CORE-005.md).\n", encoding="utf-8")
kept = history.read_bytes()
result = run(p, "purge", "--path", "requirements", "--yes")
check("section 5: the line about old links in the log is printed",
      "tiers/log.md keeps 1 link to the old files; okfreq validate reports them as W2 warnings." in result.stdout)
check("C5 the log with a link keeps its former lines", all(l in history.read_bytes().splitlines(True) for l in kept.splitlines(True)))
run(p, "update-coverage", "requirements", show=False)
run(p, "lint", "requirements", show=False)
for args in (("validate", "requirements"), ("update-coverage", "requirements", "--check"), ("lint", "requirements", "--check")):
    result = run(p, *args, show=args[0] == "validate")
    check(f"C13 (log link) {' '.join(args)} exits 0", result.returncode == 0)
    w2 = [l for l in (result.stdout + result.stderr).splitlines() if l.startswith("W2 ")]
    check(f"C13 (log link) {args[0]}: every W2 is on tiers/log.md", all("log.md" in l.split(":", 2)[1] + l.split(":", 2)[0] or "log.md" in l for l in w2) and not any("index.md" in l for l in w2), str(w2))

say("\n== C18: nothing to purge")
p = new_project("demo/empty")
write_req(p, "StRS-DEMO-CORE-001", tier="StRS")
write_req(p, "SwRS-DEMO-CORE-001", "approved", "approved_by: a@example.com\napproved_at: 2026-01-01T09:00:00+01:00\n")
write_req(p, "SwRS-DEMO-CORE-002", "draft")
for extra in ((), ("--yes",), ("--scope", "CORE"), ("--scope", "core", "--yes")):
    before = snapshot(p)
    result = run(p, "purge", "--path", "requirements", *extra)
    line = "No superseded or deprecated requirement to purge" + (" in scope core" if "--scope" in extra else "") + ".\n"
    check(f"C18 {extra}: exact line, exit 0, unchanged",
          result.returncode == 0 and result.stdout == line and not result.stderr and snapshot(p) == before)
save("demo.log")
