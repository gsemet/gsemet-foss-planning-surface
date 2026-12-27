# CR-131 verification

Result: VERIFIED
Head: dbe32e4e840a88552e5d190ceb85eaa09663af1f
Base: 8a57c2318e6837954c2f60d39e83468fec2c99d4
open: none

## Basis

- Repeat pass after a restack. Previous pass: VERIFIED at f49f4bd on base 011a1c0.
- `<w>` is the CR's worktree, `<v>` is `work/verifier/`.
- Interdiff: `git range-diff 011a1c0..f49f4bd 8a57c23..dbe32e4`, and the added and removed lines of the
  two diffs compared. The CR's lines are the same, except: the merged `validate` and `lint` rows of
  `okfreq-cli.md`, one `versionchanged` header in `cli.py`, the changelog headings the base already has,
  the outcome count in `test_examples.py` (17), and one generated line in `SwRS-OKFSCHEMA-OKFREQ-005.md`
  (`tests/test_project_contract.py`, the file that holds the base's `# @tests_req ...OKFREQ-005#S7`).
- The base now holds the `W006` missing-marker warning and `trace-compare`. Probes ran again at the head
  (`<v>/h2.py`, log `<v>/evidence/probe-dbe32e4.log`: 230 PASS, 3 FAIL; `<v>/h3.py`, log
  `<v>/evidence/probe-dbe32e4-marked.log`: 0 FAIL). The 3 FAIL are "0 warnings" expectations of C1, C10
  and C11 on probe requirements with no marker; the only warning is the base's `W006`. With markers,
  all three give "0 errors, 0 warnings".
- Gate, cited and not rerun: `work/gates/20261227-034702.log`, first line
  `gate CR-131 branch chantier/batch-03/cr-131-okfreq-the-standard-a-scope-follows-and- head dbe32e4e840a88552e5d190ceb85eaa09663af1f`,
  last line `result: pass at dbe32e4e840a88552e5d190ceb85eaa09663af1f`; `handoff CR-131` shows
  "[x] long gate passed". Tests: `2638 passed, 16 skipped`.
- Forge checks of PR 110 at the head (`gh pr view 110`): preflight (3.12), preflight (3.13),
  cross-platform (windows-latest) and macos SUCCESS; publish and tag SKIPPED.
- `git status --porcelain` shows ` M CHANGELOG.md`: line endings only (CRLF, written while the gate ran
  `cz changelog`); `git hash-object --path` of the file and `HEAD:CHANGELOG.md` are both 58389fb.
  Nothing is staged. `verdict CR-131 VERIFIED` was refused for it (exit 2): "error: CR-131: the
  worktree has uncommitted work: a verdict binds to a head, commit first". The file was left as it is.

## Claims

C1 PASS (dbe32e4): one scope, GFM 0.29, one deviation, shown in every report.
    h3.py: "validate: 0 2 requirements, 0 errors, 0 warnings"; h2.py: scope prints follows, JSON
    conformance holds name, version, url, ID, title and text; Markdown, manifest, one-page, site and chunks
    show it, the ID links to the requirement page, that page shows the deviation: all PASS

C2 PASS (dbe32e4): several scopes each show their own only.
    h2.py, four scopes: each report lists its own deviations only, natural ID order, the StRS-only scope
    with no coverage target included, the scope with none says "no known deviation": all PASS

C3 PASS (dbe32e4): name only; name and version; with url.
    h2.py: JSON and manifest keys exactly those given; a link only with a url; '1.10' kept: all PASS

C4 PASS (dbe32e4): a project with neither field gives the same output.
    h2.py, head against the base 8a57c23: disposable bundle "28 outputs head, 28 base, differing: []";
    requirements/ of 8a57c23 "108 outputs head, 108 base, differing: []"; only the published JSON Schema
    differs (excluded by C4). The specification names 5bfe42a: the base has since gained `W006` and
    `trace-compare`, so the comparison is with the base, which isolates what this CR changes

C5 PASS (dbe32e4): W008.
    h2.py: "W008 <scratch>\c5\requirements\tiers\swrs\SwRS-MD-001.md: SwRS-MD-001 has a known_deviation,
    but its scope markdown follows no standard. Name the standard in scopes.markdown.follows of config.yml,
    or remove the field." exact in validate, validate --json warnings, lint, lint --check, exit 0 each;
    the deviation is in no report section; the letter-case sentence is added for `Markdown`
    `W006` follows it on the unmarked probe requirement; no other code is `W008` (grep of src/)

C6 PASS (dbe32e4): retired requirements are left out.
    h2.py: deprecated, superseded, archived in no report file; W008 for the draft and approved ones only

C7 PASS (dbe32e4): wrong values.
    h2.py: each wrong `follows` and `known_deviation` gives the exact message and exit 1 in validate and
    lint; scope and all reports exit 0, no traceback, the wrong value treated as absent: all PASS

C8 PASS (dbe32e4): text stays text.
    h2.py, hostile name, title and text: no raw script or javascript: link in one-page, site, chunks or
    manifest; code and emphasis converted; Markdown one escaped bullet per requirement: all PASS

C9 PASS (dbe32e4): schemas and names.
    h2.py: JSON report (format_version 3) and manifest (1) validate with and without the fields
    `git diff 8a57c23..HEAD -- tests/fixtures/okfreq_format_names.json`: names added only, none removed

C10 PASS (dbe32e4): older and new projects.
    h3.py: project created by 5bfe42a, head validate "2 requirements, 0 errors, 0 warnings", deviation
    shown; a project created at the head declares known_deviation

C11 PASS (dbe32e4): adding only known_deviation to an approved requirement.
    h3.py: "before: 0 2 requirements, 0 errors, 0 warnings", "after:" the same; approval, verified, status
    and body unchanged. h2.py, no marker: one `W006` before and the same one after

C12 PASS (dbe32e4): shipped guideline.
    `okfreq init` into scratch: the installed copy, `HEAD:requirements/guidelines/...` and the example's
    copy are one blob, 1429bba; it holds "## Standards the product relies on" (`follows`,
    `known_deviation`), "or only adds `known_deviation`", the base's `W006` text, and no "Studio"

C13 PASS (dbe32e4): example.
    `examples/okfreq-examples/dist/requirements-report.md`: "Follows [RFC 4180](...) October 2005: 1 known
    deviation" and the SwRS-CORE-001 bullet; gate at the head ran `just refresh-all-examples`
    ("4 requirements, 0 errors, 0 warnings") and left no content change in the worktree

C14 PASS (f49f4bd): browser, area page, requirement page, one page; one, none, five; 1280 and 390 px.
    carried from f49f4bd: the base changes no HTML, stylesheet or script file of the report
    (`git diff --stat 011a1c0 8a57c23`) and the CR's HTML lines are the same; the HTML section checks of
    C1 to C3 pass again at dbe32e4. Proof: `<v>/evidence/browser.log`, captures in `<v>/evidence/`

C15 PASS (dbe32e4): installed skills.
    `okfreq install-skills <scratch>`: "installed: okfreq, okfreq-gardening, okfreq-setup"; follows,
    known_deviation or W008 named in each (24 matches, 5 files); no link to docs/ or src/

C16 PASS (dbe32e4): project checks.
    gate: `okfreq lint requirements --check --check-links` "0 indexes would change / 0 requirement OKF
    projections would change"; `update-coverage --check` "0 files would change"; 2638 passed
    `okfreq trace --json` and grep: test markers for SwRS-OKFSCHEMA-OKFREQ-023 S1 to S8
    OKFREQ-005: the five files of `tested_in_files` are the five the trace finds
    16 tests skip on this machine (Windows); the Linux and macOS forge checks pass

C17 PASS (dbe32e4): this project's reports.
    `okfreq validate <w>/requirements`: "43 requirements, 0 errors, 0 warnings"
    generate-report: only `core`, "Follows [OKF](...) 0.3: 5 known deviations", CORE-001, 004, 005, 006, 010

C18 PASS (f49f4bd): the five texts against okf-schema-vs-spec.md and okf-v0.3.md.
    carried from f49f4bd: the five requirement files have the same lines, and the base changes neither
    okf-schema-vs-spec.md nor okf-v0.3.md (`git diff --stat 011a1c0 8a57c23`). Per text: 001 §5.1 (E8),
    004 §5.4, 005 §6.4, 006 §10, 010 §3.2 rule 5, each matched to its bullet of the page

C19 PASS (dbe32e4): the five requirements and the new test.
    `git diff --numstat 8a57c23..dbe32e4 -- requirements/tiers/swrs/core`: one added line per file
    gate at the head: "PASSED tests/test_project_contract.py::test_live_core_scope_states_the_okf_version_and_the_differences_kept"
    carried from f49f4bd: the test fails when the line is removed from CORE-006 (same test and files)

## Images

No new or changed image; the captures opened at f49f4bd stand. The PR description is not judged in this
pass.

## Notes (no claim fails on them)

- The Markdown summary keeps a deviation's Markdown raw, as the specification asks (carried from f49f4bd).
- A requirement file with a UTF-8 BOM is refused at the base too (carried from f49f4bd).
