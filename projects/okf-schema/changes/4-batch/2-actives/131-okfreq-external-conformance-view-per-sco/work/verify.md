# CR-131 verification

Result: VERIFIED
Head: f49f4bdc0b07f48ac65215710dfc9befefd8767c
Base: 011a1c0fc24e085793e37ee750210e69da39fff9
open: none

## Basis

- `<w>` is the CR's worktree (clean at the head, before and after this pass), `<v>` is `work/verifier/`.
- Probes ran `okfreq` from the head, on Python 3.12, on disposable bundles (`<v>/h.py`, log
  `<v>/evidence/probe.log`: 235 PASS, 0 FAIL). Browser: `<v>/shot.py`, log `<v>/evidence/browser.log`.
- Gate, cited and not rerun: `work/gates/20261227-023428.log`, first line
  `gate CR-131 branch chantier/batch-03/cr-131-okfreq-the-standard-a-scope-follows-and- head f49f4bdc0b07f48ac65215710dfc9befefd8767c`,
  last line `result: pass at f49f4bdc0b07f48ac65215710dfc9befefd8767c`; `handoff CR-131` shows
  "[x] long gate passed". Tests: `2514 passed, 16 skipped`.
- Forge checks of PR 110 at the head (`gh pr view 110`): preflight (3.12), preflight (3.13) and
  cross-platform (windows-latest) SUCCESS; macos CANCELLED (never blocks); publish and tag SKIPPED.

## Claims

C1 PASS (f49f4bd): one scope, GFM 0.29, one deviation, shown in every report.
    h.py: "validate: 0 2 requirements, 0 errors, 0 warnings"; scope prints follows
    JSON conformance: [{"scope":"markdown","name":"GFM","version":"0.29","url":"https://github.github.com/gfm/",
      "known_deviations":[{"id":"SwRS-MD-001","title":"Nested lists","text":"A list item ... parent paragraph."}]}]
    Markdown: "Follows [GFM](https://github.github.com/gfm/) 0.29: 1 known deviation" and one bullet
    PASS manifest, one-page, site and chunks (section between facts and "Use cases", hint, ID link,
    "Known deviation from GFM 0.29" on the requirement page)

C2 PASS (f49f4bd): several scopes each show their own only.
    h.py, four scopes: {'markdown': [TEXT-NINE, TEXT-TEN], 'export': [TEXT-EXPORT], 'notes': [TEXT-NOTES], 'quiet': []}
    "2 known deviations" in natural ID order (MD-9, MD-10); the StRS-only scope with no coverage
    target appears in every report; 'quiet' reads "Follows SemVer 2.0.0: no known deviation"

C3 PASS (f49f4bd): name only; name and version; with url.
    JSON and manifest keys exactly ['name'], ['name','version'], ['name','url','version'];
    a link in HTML and Markdown only with a url; version '1.10' kept as written

C4 PASS (f49f4bd): a project with neither field gives the same output.
    validate, validate --json, scope, generate-report (JSON, Markdown, one page, site, chunks), dates normalised:
    disposable bundle, 28 outputs identical to 011a1c0 and to 5bfe42a
    requirements/ of 011a1c0, 106 outputs identical to both
    only the published JSON Schema differs (excluded by C4); all exit 0; no `conformance` or `follows` key

C5 PASS (f49f4bd): W008.
    "W008 <scratch>\c5\requirements\tiers\swrs\SwRS-MD-001.md: SwRS-MD-001 has a known_deviation, but its
    scope markdown follows no standard. Name the standard in scopes.markdown.follows of config.yml, or remove the field."
    exact in validate (exit 0), validate --json warnings, lint (exit 0), lint --check (exit 0)
    deviation in no report section (it stays in the existing verbatim `requirements[]` record of the JSON report)
    follows on `Markdown`: same text + " config.yml gives follows to Markdown: correct the letter case."

C6 PASS (f49f4bd): retired requirements are left out.
    deprecated, superseded, archived: in no section, no W008; validate exit 0, 0 errors, 2 warnings
    (the draft and the approved one), and only those two are listed

C7 PASS (f49f4bd): wrong values.
    21 wrong `follows` (non-mapping; name missing, empty, blank, 42, null, date; {}; unquoted 0.29, 1.10,
    2005-10-01; '' and list versions; ftp, javascript:, '', 7, spaced and date urls): exact message and
    exit 1 in validate without requirements and in validate and lint with them
    e.g. "config.yml: scopes.markdown.follows.version must be a non-empty text; put it between quotes, as in '0.29'"
    known_deviation '""', null, empty, blank, 42, 1.5, true, list, map, date: "<file>: known_deviation must
    be a non-empty text", exit 1 (null also gives the schema's own error, as the spec allows)
    scope and all reports: exit 0, no traceback, the wrong value treated as absent

C8 PASS (f49f4bd): text stays text.
    deviation with <script>, javascript: link, code, emphasis, |, line break; name with <b> and *
    HTML (one page, site, chunks, manifest text_html): "&lt;script&gt;alert(1)&lt;/script&gt; x <code>code</code>
    <em>emphasis</em> a | b second line"; no javascript: href; name, version, title escaped
    Markdown: one bullet per requirement, name and title escaped

C9 PASS (f49f4bd): schemas and names.
    h.py: JSON report (format_version 3) and manifest (1) validate with fields, without, optional parts,
    retired and hostile text
    `git diff 011a1c0..HEAD -- tests/fixtures/okfreq_format_names.json`: additions only, no name removed
    gate: test_okfreq_format_names.py 13 passed, test_okfreq_html_stylesheet.py 23 passed

C10 PASS (f49f4bd): older and new projects.
    project created by 5bfe42a (0.21.0), schema without the field: head validate "2 requirements,
    0 errors, 0 warnings", deviation shown; a project created at the head declares known_deviation

C11 PASS (f49f4bd): adding only known_deviation to an approved requirement.
    after update-coverage: "0 errors, 0 warnings"; approved_by, approved_at, verified, status unchanged; body intact

C12 PASS (f49f4bd): shipped guideline.
    grep, "## Standards the product relies on": "in the `follows` of the scope ... not in its `description`",
    "written in the `known_deviation` field"; lifecycle: "or only adds `known_deviation`"; "Studio": absent
    `okfreq init --force` into scratch: repository copy and example copy equal it (line endings aside)

C13 PASS (f49f4bd): example.
    dist md: "Follows [RFC 4180](https://www.rfc-editor.org/rfc/rfc4180) October 2005: 1 known deviation" and
    "- SwRS-CORE-001 Write CSV output: RFC 4180, section 2: records end with LF, ..."; same data in JSON and manifest
    tests/test_export.py: test_export_rows_ends_each_record_with_lf
    `just ... refresh-okfreq-examples` on a scratch copy, twice: exit 0 both (4 requirements, 0 errors,
    0 warnings); run 1 differs from the checked-in files in line endings only; run 2 is byte-identical to run 1

C14 PASS (f49f4bd): browser, area page, requirement page, one page; one, none, five; 1280 and 390 px.
    browser.log: section text as in the Goal; 1 / 0 / 5 requirement links open and show "Known deviation from";
    in-page anchors have targets; no horizontal scroll; no deviation block with none
    curl -L of the three standard URLs (RFC 4180, OKF SPEC.md, GFM): 200 each
    one flag, five-area-390: two use-case cards measured as overlapping; the base gives the same two, the crops
    at base and head show no visible overlap, and it is outside the new section: not the CR's

C15 PASS (f49f4bd): installed skills.
    `okfreq install-skills <scratch>`: okfreq, okfreq-setup, okfreq-gardening name follows, known_deviation, W008
    (embedding.md, on report data, names follows and known_deviations); no link to docs/ or src/
    gate: test_skill_resources.py 27 passed, test_public_specs.py 212 passed

C16 PASS (f49f4bd): project checks.
    gate: `okfreq lint requirements --check --check-links` "0 indexes would change, 0 requirement OKF projections
    would change"; `okfreq update-coverage requirements --check` "0 files would change"; pass at the head
    `okfreq trace --json`: test markers for SwRS-OKFSCHEMA-OKFREQ-023 S1 to S8
    worktree clean after the gate (`git status --porcelain` empty)
    not runnable on this machine (Windows): 16 acceptance tests skip (POSIX console scripts), run by the
    Linux forge checks; the example SVG is byte-exact on Linux only

C17 PASS (f49f4bd): this project's reports.
    `okfreq validate <w>/requirements`: "42 requirements, 0 errors, 0 warnings"
    reports: only `core`, "Follows OKF 0.3: 5 known deviations", CORE-001, 004, 005, 006, 010; none for okfkb, okfreq

C18 PASS (f49f4bd): the five texts against okf-schema-vs-spec.md and okf-v0.3.md.
    001 "§5.1: two `sources` entries with the same `id` are an error (E8)": page, E8 row "This rule is ours";
        §5.1 calls `id` an optional stable key and states no uniqueness
    004 "§5.4: `superseded_by` holds one path ... `replaced_by` ... no link is rewritten to them": page bullet
        "`replaced_by` is our extension"; §5.4 "One path". The page words it for okfkb and okfreq; CORE-004
        (core) states that okf-schema does not use `replaced_by` to rewrite a link
    005 "§6.4: a path field that resolves to a concept is not an edge": page bullet "Path fields are not graph
        edges"; §6.4 makes such a field an edge
    006 "§10: ... only the paths of `computation`, `executor` and `attester` are checked": page bullet "Attested
        Computation rules are not checked yet"; §10 is attested computations
    010 "§3.2: a link that leaves the bundle stops the commands ... exit code 2": page "A link to the outside
        stops the command" (symbolic link or junction); §3.2 rule 5 says not to follow such a symbolic link
    Left out: "okfkb and okfreq treat a file that is not a concept in their own way" (spec section 6: those
    scopes follow no standard; for okf-schema, W19 is what §3.2 asks). No other difference in that section

C19 PASS (f49f4bd): the five requirements and the new test.
    `git diff 011a1c0..HEAD -- requirements/tiers/swrs/core`: one added `known_deviation:` line per file, nothing else
    live bundle, gate: "PASSED ...::test_live_core_scope_states_the_okf_version_and_the_differences_kept"
    way out (the CR adds this check), this one test on a scratch copy of the head: unchanged "1 passed";
    with the line removed from CORE-006: "1 failed", "Right contains one more item: 'SwRS-OKFSCHEMA-CORE-010'"

## Images

All 24 captures and the two card crops were opened. The new section and blocks read correctly at both
widths, with and without deviations; no user name or home folder shows. Pairs: `<v>/evidence/before-after.md`.
The PR description carries no image.

## Notes (no claim fails on them)

- The Markdown summary keeps a deviation's Markdown raw, so raw HTML or a `javascript:` link written in the
  field reaches the `.md` file as written. The spec asks for this ("keeps its Markdown"), and scope
  descriptions already behave so. A host that renders that file as HTML must sanitize it.
- A requirement file with a UTF-8 BOM is refused at the base too (pre-existing).
