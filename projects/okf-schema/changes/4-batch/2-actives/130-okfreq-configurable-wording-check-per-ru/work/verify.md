# CR-130 verification: VERIFIED (C1-C19, and the posted description)

Head: c4f26d460801fffe7947118e0439be62caef26c7
open: none
Wording: 2 (end of file)

## Method

`okfreq` below is `<worktree>/.venv/Scripts/okfreq.exe` (Python 3.12.10, package installed from `<worktree>/src`), run in throwaway projects under `<scratch>` (`work/scratch/s`, removed at the end). Full output is in `verifier/evidence/<name>.log`; probe scripts are in `verifier/`. 0.21.0 is a build of 5bfe42a. Head: `git rev-parse HEAD` and `gh pr view 112 --json headRefOid` both give the SHA above; `git status --short` is empty. CI: `gh pr checks 112` gives "no checks reported". Gate: `work/gates/20261227-032731.log`, first line "gate CR-130 ... head c4f26d460801fffe7947118e0439be62caef26c7", `$ just preflight`, last line "result: pass at c4f26d4..."; `handoff CR-130` shows "[x] long gate passed". No test, lint or type check was rerun.

## Claims

C1 VERIFIED at c4f26d4. `validate`, `lint`, `lint --check` with no key, rule not listed, `off`, `warning`, `error` (C1.log, 25 PASS, 0 FAIL).
    no key / not listed / off -> "2 requirements, 0 errors, 0 warnings", exit 0
    warning -> "W007 ...SwRS-A-001.md: SwRS-A-001 breaks wording rule one_shall: the description holds 2 SHALL, expected 1", exit 0, in --json warnings
    error -> "Error: ...SwRS-A-001 breaks wording rule one_shall: ... expected 1 (wording.one_shall.level: error)", exit 1, in --json errors; tree hashes unchanged with a stale index (writes nothing)
    status: errors 1 at error, 0 at warning; with a link leaving the tiers and `error`, all three commands exit 2

C2 VERIFIED at c4f26d4. Each of the ten rules, respected and broken, at `warning` and `error` (C2-C5.log, 100 PASS, 0 FAIL for C2-C5). Respected: nothing. Broken, for example:
    title_length: 84 characters, at most 70
    subject: "tool" is not one of: service, reporting capability
    sections: missing "Verification notes"; "Scenario" must come after "Normative behavior"
    scenario_kind: no kind in "### Scenario S2: Empty file"; unknown kind "happy" in "### Scenario S3 (happy): Done"
    use_case_diagram: a use case diagram belongs in the StRS

C3 VERIFIED at c4f26d4 (C2-C5.log). 60 words and 70 characters give nothing; "61 words, at most 60" and "71 characters, at most 70" are reported; own limits of 5 replace them ("6 words, at most 5"); a folded YAML description of 60 / 61 words is counted the same.

C4 VERIFIED at c4f26d4 (C2-C5.log). `SHALL NOT` counts one, lowercase `shall` none; "the service", "Service", "`service`", "A service" are one subject; "Export" is reported, "The export writes" and "Exports" are not; `verbs` replaces the list; "20 ms", "20ms", "4 px" are reported, "WCAG 2.2" and "3 mss" are not; fenced headings are not sections; no scenario heading, no finding.

C5 VERIFIED at c4f26d4 (C2-C5.log). `subject` and `actors` with `names: []` or no names report nothing at `warning` and `error`; with a list they report.

C6 VERIFIED at c4f26d4 (C6.log). The same text as `draft`, `proposed`, `approved`, `deprecated`, `superseded`: A-001 to A-003 reported, the two retired ones not.

C7 VERIFIED at c4f26d4 (C7.log, 35 PASS, 0 FAIL). Each wrong setting gives its message and exit 1, without a traceback; 20 commands give no traceback and write nothing; a null `wording` gives "0 errors, 0 warnings".
    Error: unsupported wording.one_shall.level: strict; expected one of: off, warning, error
    Error: missing wording.one_shall.level; expected one of: off, warning, error
    Error: unknown wording rule: one_shal; expected one of: one_shall, ..., use_case_diagram
    Error: unknown setting: wording.one_shall.max; expected one of: level
    Error: invalid wording.description_length.max_words: expected a whole number above 0
    Error: invalid wording.subject.names: expected a list of texts
    Error: invalid wording.sections.tiers: unknown tier SyRS

C8 VERIFIED at c4f26d4 (C8.log, 6 PASS, both coverage modes). `okfreq init requirements` writes the specification's `wording` block; `okfreq validate requirements` -> "0 requirements, 0 errors, 0 warnings"; `okfreq new strs` and `new swrs` with the guideline's example texts give no W007.

C9 VERIFIED at c4f26d4 (C9.log, 13 PASS, both modes). Project created by 0.21.0 with texts that break rules: `init --force` leaves `config.yml` byte for byte; `validate` and `validate --prose` output is the same as with 0.21.0; no W006, no W007; `new` writes the same text, UUID apart; `init --force` without `config.yml` writes `wording`.

C10 VERIFIED at c4f26d4 (C10.log, C10b.log). A merge without `wording` adds none; a rule is added; another level is reported: "Configuration merged; conflicts: 1 / conflict: wording.one_shall.level" (same for import), level kept, exit 0; unquoted `off` stays off. The one FAIL line of C10.log is my probe expecting a non-zero exit; C10b.log re-proves it.

C11 VERIFIED at c4f26d4 (C11.log). `new swrs` with the rule on writes "### Scenario S1 (nominal): <nominal behavior>" and "S2 (boundary)"; `scenarios:` titles carry no kind; `kinds: [nominal]` or `off` writes none. HTML report page `chunks/default/SwRS-default-001/index.html`: `S1 ... class="k nom">nominal`, `S2 ... class="k bnd">boundary` (the last block of C11.log; it supersedes the weaker "HTML shows the kinds" line above it).

C12 VERIFIED at c4f26d4 (C12.log, 6 PASS). `validate` and `lint --prose`: W001 and W002 identical with and without rules; none without `--prose`; W007 printed without `--prose`.

C13 VERIFIED at c4f26d4 (C13.log). `requirements/config.yml` adds exactly implementation_detail, title_length, sections, use_case_diagram, each `warning`.
    $ okfreq validate requirements   (in <worktree>)
    42 requirements, 0 errors, 0 warnings   exit 0
    copy with the SwRS-021 title lengthened:
    W007 ...SwRS-OKFSCHEMA-OKFREQ-021 breaks wording rule title_length: 83 characters, at most 70
  The other findings of that copy (missing markers, broken links) come from the folders not copied.

C14 VERIFIED at c4f26d4 (C14.log). `git diff --name-status c7eb2fc c4f26d4 -- requirements/tiers`: A SwRS-OKFSCHEMA-OKFREQ-021.md (lifecycle `proposed`), M log.md, M StRS-OKFSCHEMA-OKFREQ-001.md (its `derived_by` entry and generated Links line only), M swrs/okfreq/index.md (generated entry).

C15 VERIFIED at c4f26d4 (C15.log). The shipped guideline names `wording` and nominal, boundary, refusal, failure; `grep -ci studio` -> 0. `okfreq install-skills ./sk` installs three skills; W007 and its repair are in them; grep for links to `docs/` or `src/` finds nothing (exit 1). Gate log: test_skill_resources 23 PASSED, 0 FAILED.

C16 VERIFIED at c4f26d4 on Windows (C16.log). `just refresh-okfreq-examples` on a copy, twice, exit 0; outcome "wording_rules": "W007 for two SHALL; an error with wording.one_shall.level: error; clean once reworded"; after run 2 no unstaged change; the result equals the checked-in example (line endings apart, SVG included); `okfreq validate examples/okfreq-examples/requirements` -> "4 requirements, 0 errors, 0 warnings". The Linux byte comparison of the SVG was not run (named in the PR).

C17 VERIFIED at c4f26d4. `docs/source/reference/okfreq-configuration.md` and `docs/spec/okf-rec.md` hold the key, the ten rules and W007; the block pasted from the docs page -> "0 errors, 0 warnings" (C17.log); `docs/source/specifications/okf-rec.md` names `wording` and W007 and links the reference. Spec examples give the codes named: gate log, tests/test_public_specs.py 216 PASSED, 0 FAILED, 0 SKIPPED.

C18 VERIFIED at c4f26d4 (C18.log, 5 PASS). JSON report with rules off and with W007 warnings: same keys and numbers, date apart; `status` the same. At `error`: same keys, same format_version, errors counted.

C19 VERIFIED at c4f26d4 (C19.log, from the gate log).
    line 12-14: okfreq lint requirements --check --check-links --project-root . -> 0 indexes would change, 0 requirement OKF projections would change
    line 15-16: okfreq update-coverage requirements --check -> 0 files would change
    line 5370: 2612 passed, 16 skipped; line 5621: result: pass at c4f26d4...
  SwRS-021 has `@implements_req` in wording.py and `@tests_req` markers for S1 to S7. Not run, with reason: the 16 skips are acceptance tests that need POSIX console scripts (this machine is Windows); the Linux CI jobs do not run on a pull request whose base is not `main`.

## Posted description (PR 112)

VERIFIED at c4f26d4. `gh pr view 112 --json body` differs from `work/pr-body.md` by one final blank line; it renders (headings, table, lists, no image owed, no Review box, no ticket). Title and bullets match the diff; facts are proved above: levels and `lint` (C1), table (C2), existing and new projects (C5, C8, C9), kinds (C11), retired requirements (C6), `--prose` (C9, C12), own bundle (C13), preflight on Python 3.12.10 (gate log line 34), extra refusals, case-sensitive kind and unwritten tiers (C10b.log), `config-merge` gap (C10b.log), W003 heading reading against 0.21.0 (PR-description.log), SVG edit limited to `aria-label` (`git diff` of the SVG), #107 is CR-127's open PR. Human decisions match `02-answers.md` and the approved specification. Both UNVERIFIED gaps are stated.

Wording: Description: "One difference without any rule: a heading `### Scenario S1 (nominal): X` is now read as scenario S1, titled X, in the `scenarios:` block that `W003` suggests." -> "One difference without any rule: a scenario heading with text in parentheses before the colon, such as `### Scenario S1 (nominal): X` or `### Scenario (empty file): Rows`, is now read without that text (S1 titled X; Rows) in the `scenarios:` block that `W003` suggests."
Wording: Description: "Where `scenario_kind` is on, `okfreq new` writes the kinds in the scenario headings." -> "Where `scenario_kind` is on and its `kinds` include `nominal` and `boundary`, `okfreq new swrs` writes these two kinds in the scenario headings."
