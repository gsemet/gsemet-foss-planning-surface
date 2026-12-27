import json
import subprocess

from lib import *

# ---------------- C1
proj = init("c1")
requirement(proj, "StRS")
requirement(proj, "SwRS", description="The service SHALL write rows and SHALL stop.")
req = bundle(proj)
FILE = req / "tiers" / "swrs" / "SwRS-A-001.md"


def one(level):
    return f"wording:\n  one_shall: {{level: {level}}}\n"


set_wording(proj, None)
run(proj, "lint", "requirements", show=False)  # indexes fresh
BASE_DETAIL = "SwRS-A-001 breaks wording rule one_shall: the description holds 2 SHALL, expected 1"

for label, block in (
    ("no key", None),
    ("not listed", "wording:\n  title_length: {level: warning}\n"),
    ("off", one("off")),
):
    say(f"## C1 {label}")
    set_wording(proj, block)
    for args in (("validate", "requirements"), ("lint", "requirements"),
                 ("lint", "requirements", "--check")):
        code, out = run(proj, *args)
        check(f"C1 {label} {args[0]} {args[2:]} silent exit0", code == 0 and not wording_lines(out), out)

say("## C1 warning")
set_wording(proj, one("warning"))
for args in (("validate", "requirements"), ("lint", "requirements"),
             ("lint", "requirements", "--check")):
    code, out = run(proj, *args)
    lines = wording_lines(out)
    check(f"C1 warning {args[0]} {args[2:]}",
          code == 0 and len(lines) == 1 and lines[0].startswith("W007 ")
          and lines[0].endswith(BASE_DETAIL), out)
code, out = run(proj, "validate", "requirements", "--json")
data = json.loads(out)
check("C1 warning json", code == 0 and len(wording_lines("\n".join(data["warnings"]))) == 1
      and not data["errors"] and data["warnings"][0].startswith("W007 "), out)

say("## C1 error")
set_wording(proj, one("error"))
index = req / "tiers" / "swrs" / "index.md"
index.write_text(index.read_text(encoding="utf-8") + "\nstale line\n", encoding="utf-8")
for args in (("validate", "requirements"), ("lint", "requirements"),
             ("lint", "requirements", "--check")):
    before = tree_hash(proj / "requirements")
    code, out = run(proj, *args)
    lines = wording_lines(out)
    check(f"C1 error {args[0]} {args[2:]}",
          code == 1 and len(lines) == 1 and "W007" not in out
          and lines[0].endswith(BASE_DETAIL + " (wording.one_shall.level: error)"), out)
    check(f"C1 error {args[0]} {args[2:]} writes nothing", before == tree_hash(proj / "requirements"))
code, out = run(proj, "validate", "requirements", "--json")
data = json.loads(out)
check("C1 error json", code == 1 and len(wording_lines("\n".join(data["errors"]))) == 1
      and not wording_lines("\n".join(data["warnings"])), out)
code, out = run(proj, "status", "requirements")
status_error = out
set_wording(proj, one("warning"))
code2, out2 = run(proj, "status", "requirements")
check("C1 status counts error not warning", status_error != out2, status_error + out2)

say("## C1 error + link leaving tiers (junction)")
set_wording(proj, one("error"))
outside = proj / "outside"
outside.mkdir()
(outside / "note.md").write_text("x\n", encoding="utf-8")
link = req / "tiers" / "out"
made = subprocess.run(["cmd", "/c", "mklink", "/J", str(link), str(outside)], capture_output=True)
check("junction made", made.returncode == 0, made.stderr)
for args in (("validate", "requirements"), ("lint", "requirements"),
             ("lint", "requirements", "--check")):
    code, out = run(proj, *args)
    check(f"C1 link {args[0]} {args[2:]} exit2", code == 2, out)
link.rmdir()  # removes the junction only
save("C1")

# ---------------- C2 / C3 / C4 / C5
proj = init("c2")


def reset():
    for folder in ("strs", "swrs"):
        for path in (bundle(proj) / "tiers" / folder).glob("*-A-*.md"):
            path.unlink()


def findings(block, strs=None, swrs=None, extra=()):
    reset()
    requirement(proj, "StRS", **(strs or {}))
    requirement(proj, "SwRS", **(swrs or {}))
    set_wording(proj, block)
    code, out = run(proj, "validate", "requirements", show=False)
    return code, out, wording_lines(out)


def rule_case(claim, rule, values, good, bad, ident, detail):
    for level in ("warning", "error"):
        block = f"wording:\n  {rule}: {{level: {level}{values}}}\n"
        code, out, lines = findings(block, **good)
        check(f"{claim} {rule} {level} respected: nothing", code == 0 and not lines, out)
        code, out, lines = findings(block, **bad)
        path = f"{ident}.md"
        message = f"{ident} breaks wording rule {rule}: {detail}"
        if level == "warning":
            ok = (code == 0 and len(lines) == 1 and lines[0].startswith("W007 ")
                  and lines[0].endswith(f"{path}: {message}"))
        else:
            ok = (code == 1 and len(lines) == 1 and "W007" not in out
                  and lines[0].endswith(f"{path}: {message} (wording.{rule}.level: error)"))
        check(f"{claim} {rule} {level} broken", ok, out)
        if ok:
            say("    " + lines[0].split("tiers")[-1])


say("## C2 each rule")
S = lambda **kw: {"swrs": kw}
T = lambda **kw: {"strs": kw}
SW = "SwRS-A-001"
ST = "StRS-A-001"
rule_case("C2", "one_shall", "", {}, S(description="The service writes."), SW,
          "the description holds 0 SHALL, expected 1")
rule_case("C2", "description_length", "", {},
          S(description="The service SHALL " + " ".join(["w"] * 69) + "."), SW,
          "72 words, at most 60")
rule_case("C2", "implementation_detail", "", {},
          S(title="The export calls `parse()`", description="The service SHALL answer in 20 ms."),
          SW, "the title holds `parse()`; the description holds 20 ms")
rule_case("C2", "title_length", "", {}, S(title="The export " + "x" * 73), SW,
          "84 characters, at most 70")
rule_case("C2", "title_imperative", "", {}, S(title="Export the rows"), SW,
          "the title starts with the verb Export")
rule_case("C2", "subject", ", names: [service, reporting capability]",
          S(description="The service SHALL write."), S(description="The tool SHALL write."), SW,
          '"tool" is not one of: service, reporting capability')
rule_case("C2", "actors", ", names: [reader, writer]", {}, T(title="Rows leave the system"), ST,
          "the title names none of: reader, writer")
rule_case("C2", "sections", "", {},
          S(body="## {title}\n\n### Scenario S1 (nominal): a\n\n### Normative behavior\n\n{description}\n"),
          SW, 'missing "Verification notes"; "Scenario" must come after "Normative behavior"')
rule_case("C2", "scenario_kind", "", {},
          S(body="## {title}\n\n### Scenario S2: Empty file\n\n### Scenario S3 (happy): Done\n"), SW,
          'no kind in "### Scenario S2: Empty file"; unknown kind "happy" in "### Scenario S3 (happy): Done"')
rule_case("C2", "use_case_diagram", "",
          T(body="## {title}\n\n### Use case diagram\n\n```mermaid\nflowchart LR\n a-->b\n```\n"),
          S(body="## {title}\n\n### Use case diagram\n\ntext\n"), SW,
          "a use case diagram belongs in the StRS")

say("## C2 StRS sections default")
rule_case("C2", "sections", "", {},
          T(body="## {title}\n\n### Normative behavior\n\n{description}\n"), ST,
          'missing "User Need"')

say("## C3 limits")


def words(n):
    return "The service SHALL " + " ".join(["w"] * (n - 3))


def expect(claim, block, kw, want):
    code, out, lines = findings(block, **kw)
    if want is None:
        check(claim, not lines, out)
    else:
        check(claim, len(lines) == 1 and want in lines[0], out)
        if lines:
            say("    " + lines[0].split("tiers")[-1])


DL = "wording:\n  description_length: {level: warning}\n"
TL = "wording:\n  title_length: {level: warning}\n"
expect("C3 60 words pass", DL, S(description=words(60)), None)
expect("C3 61 words fail", DL, S(description=words(61)), "61 words, at most 60")
expect("C3 70 chars pass", TL, S(title="T" * 70), None)
expect("C3 71 chars fail", TL, S(title="T" * 71), "71 characters, at most 70")
DL5 = "wording:\n  description_length: {level: warning, max_words: 5}\n"
TL5 = "wording:\n  title_length: {level: warning, max_characters: 5}\n"
expect("C3 own word limit 5 pass", DL5, {"strs": {"description": words(5)}, "swrs": {"description": words(5)}}, None)
expect("C3 own word limit 5 fail", DL5, {"strs": {"description": words(5)}, "swrs": {"description": words(6)}}, "6 words, at most 5")
expect("C3 own char limit 5", TL5, {"strs": {"title": "Abcde"}, "swrs": {"title": "Abcdef"}}, "6 characters, at most 5")
for n, want in ((60, None), (61, "61 words, at most 60")):
    text = words(n).split()
    folded = ">-\n" + "\n".join("  " + " ".join(text[i:i + 7]) for i in range(0, n, 7))
    expect(f"C3 folded YAML {n} words", DL, S(description=words(n), raw_description=folded), want)

say("## C4 details")
OS = "wording:\n  one_shall: {level: warning}\n"
expect("C4 SHALL NOT counts as one", OS, S(description="The service SHALL NOT write."), None)
expect("C4 SHALL and SHALL NOT is two", OS, S(description="The service SHALL write and SHALL NOT stop."), "holds 2 SHALL")
expect("C4 lowercase shall is not counted", OS, S(description="The service shall write."), "holds 0 SHALL")
SU = "wording:\n  subject: {level: warning, names: [service]}\n"
for subject in ("the service", "Service", "`service`", "The `service`", "A service", "an service"):
    both = {"description": f"{subject} SHALL write."}
    expect(f"C4 subject same: {subject!r}", SU, {"strs": both, "swrs": both}, None)
for text in ("When a reader requests an export, the service SHALL write.",
             "If a reader asks then the service SHALL write."):
    expect(f"C4 subject after comma/then: {text!r}", SU, {"strs": {"description": text}, "swrs": {"description": text}}, None)
expect("C4 unknown subject quoted", SU, {"strs": {"description": "The service SHALL x."}, "swrs": {"description": "When asked, the big tool SHALL write."}}, '"big tool" is not one of: service')
expect("C4 no SHALL no subject finding", SU, {"strs": {"description": "x"}, "swrs": {"description": "x"}}, None)
TI = "wording:\n  title_imperative: {level: warning}\n"
expect("C4 Export the rows", TI, S(title="Export the rows"), "starts with the verb Export")
expect("C4 lowercase export", TI, S(title="export the rows"), "starts with the verb export")
expect("C4 The export writes", TI, S(title="The export writes the rows"), None)
expect("C4 Exports is not Export", TI, S(title="Exports the rows"), None)
expect("C4 verbs replaces the list: own verb", "wording:\n  title_imperative: {level: warning, verbs: [Ship]}\n", S(title="Ship the rows"), "verb Ship")
expect("C4 verbs replaces the list: default gone", "wording:\n  title_imperative: {level: warning, verbs: [Ship]}\n", S(title="Export the rows"), None)
ID = "wording:\n  implementation_detail: {level: warning}\n"
for text, want in (("answers in 20 ms.", "holds 20 ms"), ("answers in 20ms.", "holds 20ms"),
                   ("is 4 px wide.", "holds 4 px"), ("meets WCAG 2.2.", None),
                   ("keeps 3 mss.", None), ("uses `x` here.", "holds `x`")):
    expect(f"C4 detail {text!r}", ID, S(description="The service SHALL state it " + text), want)
expect("C4 custom units", "wording:\n  implementation_detail: {level: warning, units: [kg]}\n", S(description="The service SHALL lift 3 kg in 20 ms."), "holds 3 kg")
SE = "wording:\n  sections:\n    level: warning\n    tiers:\n      SwRS: [Normative behavior, Verification notes]\n"
expect("C4 heading in fenced code is not a section", SE,
       S(body="## {title}\n\n### Normative behavior\n\n```\n### Verification notes\n```\n"), 'missing "Verification notes"')
expect("C4 heading in tilde fence is not a section", SE,
       S(body="## {title}\n\n### Normative behavior\n\n~~~~md\n### Verification notes\n~~~~\n"), 'missing "Verification notes"')
expect("C4 heading in Links block is not a section", SE,
       S(body="## {title}\n\n### Normative behavior\n\n<!-- okf:links:start -->\n### Verification notes\n<!-- okf:links:end -->\n"), 'missing "Verification notes"')
expect("C4 level and case ignored, others anywhere", SE,
       S(body="# {title}\n\n## NORMATIVE BEHAVIOR\n\n## Other\n\n#### verification notes\n"), None)
expect("C4 first heading (title) is ignored", SE,
       S(body="## Normative behavior\n\n### Verification notes\n"), 'missing "Normative behavior"')
expect("C4 level 5 is not a section", SE,
       S(body="## {title}\n\n##### Normative behavior\n\n### Verification notes\n"), 'missing "Normative behavior"')
expect("C4 replaced tiers: a tier not listed is not checked", SE, T(body="## {title}\n\nnothing\n"), None)
expect("C4 Mermaid outside Use case diagram allowed in a SwRS",
       "wording:\n  use_case_diagram: {level: warning}\n",
       S(body="## {title}\n\n### Flow\n\n```mermaid\nflowchart LR\n a-->b\n```\n"), None)
expect("C4 scenario_kind: no scenario no finding", "wording:\n  scenario_kind: {level: warning}\n",
       S(body="## {title}\n\n### Normative behavior\n\nx\n"), None)
expect("C4 actors whole words", "wording:\n  actors: {level: warning, names: [reader]}\n",
       T(title="Readership grows"), "names none of: reader")
expect("C4 actors ignore case", "wording:\n  actors: {level: warning, names: [reader]}\n",
       T(title="A READER exports rows"), None)

say("## C5 empty lists")
for rule in ("subject", "actors"):
    for level in ("warning", "error"):
        block = f"wording:\n  {rule}: {{level: {level}, names: []}}\n"
        code, out, lines = findings(block, strs={"title": "Nobody", "description": "The tool SHALL x."},
                                    swrs={"description": "The tool SHALL x."})
        check(f"C5 {rule} {level} empty list silent", code == 0 and not lines, out)
        block = f"wording:\n  {rule}: {{level: {level}}}\n"
        code, out, lines = findings(block, strs={"title": "Nobody", "description": "The tool SHALL x."},
                                    swrs={"description": "The tool SHALL x."})
        check(f"C5 {rule} {level} no names key silent", code == 0 and not lines, out)
    block = f"wording:\n  {rule}: {{level: error, names: [reader]}}\n"
    code, out, lines = findings(block, strs={"title": "Nobody", "description": "The tool SHALL x."},
                                swrs={"description": "The tool SHALL x."})
    check(f"C5 {rule} with a list checks", code == 1 and lines, out)
    for line in lines:
        say("    " + line.split("tiers")[-1])
save("C2-C5")

# ---------------- C6
proj = init("c6")
requirement(proj, "StRS")
for number, lifecycle in enumerate(("draft", "proposed", "approved", "deprecated", "superseded"), 1):
    front = ["superseded_by: /swrs/SwRS-A-001.md"] if lifecycle == "superseded" else []
    requirement(proj, "SwRS", number=number, lifecycle=lifecycle, front=front,
                description="The service writes.")
set_wording(proj, "wording:\n  one_shall: {level: warning}\n")
code, out = run(proj, "validate", "requirements")
hit = sorted({line.split(": ")[1].split()[0] for line in wording_lines(out)})
check("C6 draft/proposed/approved checked, deprecated/superseded not",
      hit == ["SwRS-A-001", "SwRS-A-002", "SwRS-A-003"], hit)
say("## ordering: findings follow requirement order then table order")
requirement(proj, "SwRS", number=1, title="Export `x` rows " + "y" * 70, description="It writes in 2 ms.")
set_wording(proj, "wording:\n  title_imperative: {level: warning}\n  title_length: {level: warning}\n"
                  "  implementation_detail: {level: warning}\n  one_shall: {level: warning}\n")
code, out = run(proj, "validate", "requirements")
order = [(line.split(": ")[1].split()[0], line.split("wording rule ")[1].split(":")[0]) for line in wording_lines(out)]
check("findings order", order[:4] == [("SwRS-A-001", r) for r in ("one_shall", "implementation_detail", "title_length", "title_imperative")]
      and [o[0] for o in order] == sorted(o[0] for o in order), order)
save("C6")
