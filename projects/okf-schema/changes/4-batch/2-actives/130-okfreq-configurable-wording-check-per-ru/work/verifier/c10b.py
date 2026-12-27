from lib import *

proj = init("c10b")
set_wording(proj, "wording:\n  one_shall: {level: warning}\n")
(proj / "conf.yml").write_text("wording:\n  one_shall: {level: error}\n", encoding="utf-8")
cfg = bundle(proj) / "config.yml"
for command in ("config-merge", "import"):
    say(f"## C10 {command} conflicting level")
    before = cfg.read_text(encoding="utf-8")
    code, out = run(proj, command, "conf.yml", "--path", "requirements")
    after = cfg.read_text(encoding="utf-8")
    check(f"C10 {command} conflict reported, level kept",
          "conflict: wording.one_shall.level" in out and "level: warning" in after
          and "level: error" not in after, out + after)

say("## known gap: config-merge writes a wrong value of the source, next command refuses")
(proj / "bad.yml").write_text("wording:\n  title_length: {level: strict}\n", encoding="utf-8")
code, out = run(proj, "config-merge", "bad.yml", "--path", "requirements")
code2, out2 = run(proj, "validate", "requirements")
check("gap: merge writes wrong value, validate refuses", code == 0 and "strict" in cfg.read_text(encoding="utf-8")
      and code2 == 1 and "unsupported wording.title_length.level: strict" in out2, out + out2)
say("## same for another setting (missing_markers)")
proj = init("c10c")
(proj / "bad.yml").write_text("missing_markers: nope\n", encoding="utf-8")
code, out = run(proj, "config-merge", "bad.yml", "--path", "requirements")
code2, out2 = run(proj, "validate", "requirements")
say("merge exit", code, "validate exit", code2)

say("## extra refusal shapes (PR: four more messages)")
proj = init("c7b")
for block in ("wording: yes\n", "wording: []\n", "wording:\n  one_shall: warning\n",
              "wording:\n  sections: {level: warning, tiers: [A]}\n",
              "wording:\n  sections: {level: warning, tiers: {StRS: A}}\n",
              "wording:\n  scenario_kind: {level: warning, kinds: nominal}\n",
              "wording:\n  title_imperative: {level: warning, verbs: [1]}\n",
              "wording:\n  implementation_detail: {level: warning, units: ms}\n"):
    set_wording(proj, block)
    code, out = run(proj, "validate", "requirements")
    check(f"shape refused {block!r}", code == 1 and "Traceback" not in out and out.startswith("Error: invalid wording"), out)

say("## PR claims: case-sensitive kind; default tiers need not be configured")
proj = init("c7c")
requirement(proj, "StRS")
requirement(proj, "SwRS", body="## {title}\n\n### Scenario (Nominal): x\n")
set_wording(proj, "wording:\n  scenario_kind: {level: warning}\n")
code, out = run(proj, "validate", "requirements")
check("kind compared case-sensitively", 'unknown kind "Nominal"' in out, out)
set_config(proj, "  SwRS: {folder: swrs, prefix: SwRS, derives_from: [StRS], approval_lock: false}\n", "")
import shutil
shutil.rmtree(bundle(proj) / "tiers" / "swrs")
set_wording(proj, "wording:\n  sections: {level: warning}\n")
code, out = run(proj, "validate", "requirements")
check("unwritten default tiers: unconfigured SwRS not refused", code == 0 and "unknown tier" not in out, out)
set_wording(proj, "wording:\n  sections: {level: warning, tiers: {SwRS: [A]}}\n")
code, out = run(proj, "validate", "requirements")
check("written tiers: unknown tier refused", code == 1 and "unknown tier SwRS" in out, out)

say("## W003 suggestion reads the kind (PR claim: difference without any rule)")
proj = init("c7d")
set_wording(proj, None)
set_config(proj, "strs_test_coverage_mode: linked-swrs\n", "strs_test_coverage_mode: linked-swrs-and-acceptance-paths\n")
requirement(proj, "StRS", body="## {title}\n\n### Normative behavior\n\n{description}\n\n### Scenario S1 (nominal): X\n\n- GIVEN a\n\n## User Need\n\nn\n")
code, out = run(proj, "validate", "requirements")
save("C10b")
