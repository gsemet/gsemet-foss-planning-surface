import json
import re

from lib import *

TEN = ("one_shall, description_length, implementation_detail, title_length, title_imperative, "
       "subject, actors, sections, scenario_kind, use_case_diagram")
LV = "expected one of: off, warning, error"

# ---------------- C7
proj = init("c7")
requirement(proj, "StRS")
requirement(proj, "SwRS")
good = (bundle(proj) / "config.yml").read_text(encoding="utf-8")
CASES = [
    ("one_shall: {level: strict}", f"unsupported wording.one_shall.level: strict; {LV}"),
    ("one_shall: {}", f"missing wording.one_shall.level; {LV}"),
    ("one_shall:", f"missing wording.one_shall.level; {LV}"),
    ("one_shal: {level: warning}", f"unknown wording rule: one_shal; expected one of: {TEN}"),
    ("one_shall: {level: warning, max: 3}",
     "unknown setting: wording.one_shall.max; expected one of: level"),
    ("description_length: {level: warning, max_words: 0}",
     "invalid wording.description_length.max_words: expected a whole number above 0"),
    ("description_length: {level: warning, max_words: 2.5}",
     "invalid wording.description_length.max_words: expected a whole number above 0"),
    ("title_length: {level: warning, max_characters: '70'}",
     "invalid wording.title_length.max_characters: expected a whole number above 0"),
    ("title_length: {level: warning, max_characters: true}",
     "invalid wording.title_length.max_characters: expected a whole number above 0"),
    ("title_length: {level: off, max_characters: -1}",
     "invalid wording.title_length.max_characters: expected a whole number above 0"),
    ("subject: {level: warning, names: service}",
     "invalid wording.subject.names: expected a list of texts"),
    ("subject: {level: warning, names: [1]}",
     "invalid wording.subject.names: expected a list of texts"),
    ("sections: {level: warning, tiers: {SyRS: [A]}}",
     "invalid wording.sections.tiers: unknown tier SyRS"),
]
for setting, message in CASES:
    say(f"## C7 {setting}")
    set_wording(proj, "wording:\n  " + setting + "\n")
    code, out = run(proj, "validate", "requirements")
    check(f"C7 {setting}", code == 1 and out.strip() == "Error: " + message
          and "Traceback" not in out, out)

say("## C7 every command reading the configuration")
set_wording(proj, "wording:\n  one_shall: {level: strict}\n")
(proj / "src.yml").write_text("version: 1\n", encoding="utf-8")
before = tree_hash(proj / "requirements")
for args in (
    ("validate", "requirements"), ("validate", "requirements", "--json"), ("lint", "requirements"),
    ("lint", "requirements", "--check"), ("status", "requirements"),
    ("new", "strs", "A reader reads", "--description", "The service SHALL x.", "--project", "A",
     "--user-need", "n", "--path", "requirements"),
    ("new", "swrs", "The export writes", "--description", "The service SHALL x.", "--project", "A",
     "--derives-from", "StRS-A-001", "--path", "requirements"),
    ("update-coverage", "requirements"), ("update-coverage", "requirements", "--check"),
    ("generate-report", "requirements", "--output-json", "r.json"),
    ("scope", "requirements"), ("trace", "requirements"), ("graph", "requirements"),
    ("index", "requirements"), ("search", "x", "requirements"),
    ("supersede", "SwRS-A-001", "StRS-A-001", "--yes", "--path", "requirements"),
    ("archive", "SwRS-A-001", "--yes", "--path", "requirements"),
    ("retire", "SwRS-A-001", "--yes", "--path", "requirements"),
    ("in-file", "SwRS-A-001", "--path", "requirements"),
    ("config-merge", "src.yml", "--path", "requirements"),
):
    code, out = run(proj, *args)
    check(f"C7 no traceback: {args[0]} {args[1]}", "Traceback" not in out, out[-600:])
    quiet(f"    exit {code}")
check("C7 nothing written while refused", before == tree_hash(proj / "requirements"))
say("## C7 null wording")
set_wording(proj, "wording:\n")
code, out = run(proj, "validate", "requirements")
check("C7 null wording accepted as absent", code == 0 and "0 errors, 0 warnings" in out, out)
save("C7")


# ---------------- C8
SPEC_BLOCK = """wording:
  one_shall: {level: warning}
  description_length: {level: warning, max_words: 60}
  implementation_detail: {level: warning}
  title_length: {level: warning, max_characters: 70}
  title_imperative: {level: warning}
  subject: {level: warning, names: []}
  actors: {level: warning, names: []}
  sections:
    level: warning
    tiers:
      StRS: [Normative behavior, User Need]
      SwRS: [Normative behavior, Scenario, Verification notes]
  scenario_kind: {level: warning}
  use_case_diagram: {level: warning}
"""
STMT = "When a reader requests an export, the service SHALL write the selected rows as UTF-8 CSV."


def new_pair(proj, exe=None):
    a = run(proj, "new", "strs", "A reader exports the selected rows", "--description", STMT,
            "--project", "A", "--user-need", "Readers need the rows in another tool.",
            "--path", "requirements", exe=exe)
    strs = sorted((bundle(proj) / "tiers" / "strs").rglob("StRS*.md"))[-1]
    ident = strs.stem
    b = run(proj, "new", "swrs", "The export writes the selected rows as CSV", "--description",
            STMT, "--project", "A", "--derives-from", ident, "--path", "requirements", exe=exe)
    swrs = sorted((bundle(proj) / "tiers" / "swrs").rglob("SwRS*.md"))[-1]
    return a[0], b[0], strs, swrs


for name, mode in (("c8", "linked-swrs"), ("c8b", "linked-swrs-and-acceptance-paths")):
    say(f"## C8 {mode}")
    proj = new_project(name)
    run(proj, "init", "requirements")
    config = (bundle(proj) / "config.yml").read_text(encoding="utf-8")
    check(f"C8 {name} init writes the spec block", SPEC_BLOCK in config, config)
    set_config(proj, "strs_test_coverage_mode: linked-swrs\n", f"strs_test_coverage_mode: {mode}\n")
    if mode != "linked-swrs":
        schema_note = None
    code, out = run(proj, "validate", "requirements")
    check(f"C8 {name} empty validate", code == 0 and "0 errors, 0 warnings" in out, out)
    ca, cb, strs, swrs = new_pair(proj)
    code, out = run(proj, "validate", "requirements")
    check(f"C8 {name} new texts give no W007", ca == 0 and cb == 0 and not wording_lines(out)
          and "W007" not in out, out)
    say(swrs.read_text(encoding="utf-8"))
save("C8")

# ---------------- C11
say("## C11 acceptance-paths mode")
proj = SCRATCH / "c8b"
swrs = sorted((bundle(proj) / "tiers" / "swrs").rglob("SwRS*.md"))[-1]
strs = sorted((bundle(proj) / "tiers" / "strs").rglob("StRS*.md"))[-1]
text = swrs.read_text(encoding="utf-8")
say(text.split("---", 2)[1])
check("C11 headings carry kinds", "### Scenario S1 (nominal): <nominal behavior>" in text
      and "### Scenario S2 (boundary): <boundary or failure behavior>" in text, text)
front = text.split("---", 2)[1]
check("C11 scenarios titles have no kind", "scenarios:" in front and "nominal)" not in front
      and "(boundary)" not in front and "title: <nominal behavior>" in front, front)
code, out = run(proj, "generate-report", "requirements", "--html-chunks", "chunks",
                "--output-json", "r.json", "--html-single", "one.html")
check("C11 report generated", code == 0, out)
found = {}
for path in [proj / "chunks" / "manifest.json", proj / "r.json", proj / "one.html",
             *sorted((proj / "chunks").rglob("*.html"))]:
    content = path.read_text(encoding="utf-8")
    hits = re.findall(r".{0,60}(?:nominal|boundary)(?![ a-z]* behavior).{0,60}", content)
    if hits:
        found[path.name] = hits[:6]
say(json.dumps(found, indent=1))
check("C11 HTML shows the kinds", any("nominal" in h for k, v in found.items() if k.endswith(".html") for h in v), found)

say("## C11 kinds without nominal/boundary, and rule off: no kind written")
for label, block in (("kinds [nominal] only", "wording:\n  scenario_kind: {level: warning, kinds: [nominal]}\n"),
                     ("off", "wording:\n  scenario_kind: {level: off}\n"),
                     ("error level", "wording:\n  scenario_kind: {level: error}\n")):
    proj = init("c11" + label[0])
    set_wording(proj, block)
    ca, cb, strs, swrs = new_pair(proj)
    heads = [l for l in swrs.read_text(encoding="utf-8").splitlines() if l.startswith("### Scenario")]
    say(label, heads)
    expected = label == "error level"
    check(f"C11 {label}", any("(nominal)" in h for h in heads) is expected
          and any("(boundary)" in h for h in heads) is expected, heads)
save("C11")

# ---------------- C12
proj = init("c12")
requirement(proj, "StRS")
requirement(proj, "SwRS", description="Two words", title="Export `x`",
            body="## {title}\n\n### Scenario: x\n\n- GIVEN <a precondition here>\n")
results = {}
for label, block in (("with", "wording:\n  one_shall: {level: warning}\n  title_imperative: {level: warning}\n"),
                     ("without", None)):
    set_wording(proj, block)
    for prose in (False, True):
        say(f"## C12 {label} rules, prose={prose}")
        code, out = run(proj, "validate", "requirements", *(["--prose"] if prose else []))
        results[label, prose] = (code, [l for l in out.splitlines() if "W001" in l or "W002" in l],
                                 wording_lines(out))
        code, out = run(proj, "lint", "requirements", *(["--prose"] if prose else []))
        results[label, prose, "lint"] = (code, [l for l in out.splitlines() if "W001" in l or "W002" in l],
                                         wording_lines(out))
for suffix in ((), ("lint",)):
    name = "lint" if suffix else "validate"
    w = results[("with", True, *suffix)]
    wo = results[("without", True, *suffix)]
    check(f"C12 {name} W001/W002 same with and without", w[:2] == wo[:2] and len(w[1]) == 2, (w, wo))
    check(f"C12 {name} no W001/W002 without --prose",
          not results[("with", False, *suffix)][1] and not results[("without", False, *suffix)][1])
    check(f"C12 {name} W007 without --prose, same with it",
          len(results[("with", False, *suffix)][2]) == 2
          and results[("with", False, *suffix)][2] == w[2] and not wo[2], results[("with", False, *suffix)])
save("C12")

# ---------------- C18
proj = init("c18")
requirement(proj, "StRS")
requirement(proj, "SwRS", description="It works.", title="Export the rows")
reports = {}
for label, block in (("off", None),
                     ("warn", "wording:\n  one_shall: {level: warning}\n  title_imperative: {level: warning}\n"),
                     ("error", "wording:\n  one_shall: {level: error}\n  title_imperative: {level: warning}\n")):
    say(f"## C18 {label}")
    set_wording(proj, block)
    code, out = run(proj, "validate", "requirements")
    code, out = run(proj, "generate-report", "requirements", "--output-json", f"{label}.json",
                    "--output-summary-md", f"{label}.md")
    reports[label] = json.loads((proj / f"{label}.json").read_text(encoding="utf-8"))
    code, out = run(proj, "status", "requirements")
    reports[label + " status"] = json.loads(out[: out.rindex("}") + 1])


def nodate(value):
    if isinstance(value, dict):
        return {k: nodate(v) for k, v in value.items() if "generated" not in k and "date" not in k}
    if isinstance(value, list):
        return [nodate(v) for v in value]
    return value


def keys(value, prefix=""):
    if isinstance(value, dict):
        return {k for name, v in value.items() for k in [prefix + name, *keys(v, prefix + name + ".")]}
    if isinstance(value, list):
        return {k for v in value for k in keys(v, prefix + "[].")}
    return set()


say("top keys:", sorted(reports["off"]))
check("C18 warnings: same keys and numbers", nodate(reports["off"]) == nodate(reports["warn"]),
      (reports["off"], reports["warn"]))
check("C18 status same with warnings", reports["off status"] == reports["warn status"])
check("error level: same keys", keys(reports["off"]) == keys(reports["error"]))
check("error level: format_version unchanged",
      reports["off"].get("format_version") == reports["error"].get("format_version") == 3)
say("errors off/warn/error:", reports["off"].get("errors"), reports["warn"].get("errors"), reports["error"].get("errors"))
say("status off/warn/error:", reports["off status"], reports["warn status"], reports["error status"])
check("error level counted by status", reports["error status"]["errors"] == reports["off status"]["errors"] + 1)
say("diff off->error:", {k: (reports["off"].get(k), reports["error"].get(k)) for k in reports["off"]
                          if nodate(reports["off"].get(k)) != nodate(reports["error"].get(k)) and k != "requirements"})
save("C18")

# ---------------- C10
proj = init("c10")
set_wording(proj, None)
base = (bundle(proj) / "config.yml").read_text(encoding="utf-8")
(proj / "nowording.yml").write_text("version: 1\nscopes:\n  extra: {source_dirs: [src], test_dirs: [tests]}\n", encoding="utf-8")
say("## C10 merge without wording")
code, out = run(proj, "config-merge", "nowording.yml", "--path", "requirements")
after = (bundle(proj) / "config.yml").read_text(encoding="utf-8")
check("C10 no wording added", code == 0 and "wording" not in after and "extra" in after, after)
say("## C10 merge a rule")
(proj / "rule.yml").write_text("wording:\n  one_shall: {level: warning}\n", encoding="utf-8")
code, out = run(proj, "config-merge", "rule.yml", "--path", "requirements")
after = (bundle(proj) / "config.yml").read_text(encoding="utf-8")
say(after)
check("C10 rule added", code == 0 and re.search(r"one_shall:\s*\{?\s*level: warning", after), after)
say("## C10 conflicting level")
(proj / "conf.yml").write_text("wording:\n  one_shall: {level: error}\n", encoding="utf-8")
before = (bundle(proj) / "config.yml").read_bytes()
code, out = run(proj, "config-merge", "conf.yml", "--path", "requirements")
check("C10 conflict reported", code != 0 and "wording.one_shall.level" in out
      and (bundle(proj) / "config.yml").read_bytes() == before, out)
say("## C10 unquoted off")
(proj / "off.yml").write_text("wording:\n  title_length: {level: off}\n", encoding="utf-8")
code, out = run(proj, "config-merge", "off.yml", "--path", "requirements")
after = (bundle(proj) / "config.yml").read_text(encoding="utf-8")
say(after)
requirement(proj, "StRS", title="A reader " + "x" * 80)
code2, out2 = run(proj, "validate", "requirements")
check("C10 off stays off after merge", code == 0 and re.search(r"level: '?off'?", after)
      and code2 == 0 and not wording_lines(out2), after + out2)
say("## C10 off written by hand survives an unrelated merge")
(proj / "more.yml").write_text("wording:\n  one_shall: {level: warning}\n  sections: {level: off}\n", encoding="utf-8")
code, out = run(proj, "config-merge", "more.yml", "--path", "requirements")
code2, out2 = run(proj, "validate", "requirements")
check("C10 still read as off", code == 0 and code2 == 0 and not wording_lines(out2), out + out2)
save("C10")

# ---------------- C17 (block from the docs page)
page = (TREE / "docs" / "source" / "reference" / "okfreq-configuration.md").read_text(encoding="utf-8")
section = page.split("## Wording checks", 1)[1]
block = section.split("```yaml\n", 1)[1].split("```", 1)[0]
proj = init("c17")
set_wording(proj, None)
requirement(proj, "StRS")
requirement(proj, "SwRS")
(bundle(proj) / "config.yml").write_text(
    (bundle(proj) / "config.yml").read_text(encoding="utf-8") + block, encoding="utf-8")
say("## C17 pasted block from the documentation page")
say(block)
code, out = run(proj, "validate", "requirements")
check("C17 pasted docs block accepted", code == 0 and "0 errors, 0 warnings" in out, out)
for name in ("one_shall description_length implementation_detail title_length title_imperative "
             "subject actors sections scenario_kind use_case_diagram W007 wording").split():
    for doc in ("docs/source/reference/okfreq-configuration.md", "docs/spec/okf-rec.md",
                "docs/source/specifications/okf-rec.md"):
        if name not in (TREE / doc).read_text(encoding="utf-8"):
            say(f"MISSING {name} in {doc}")
save("C17")
