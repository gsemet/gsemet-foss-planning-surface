# CR-130 verification: VERIFIED (C1-C19)

Head: c5b8ee38f5a7fd3cc48cdae8895678576845fa6d
open: none

## Method

Repeat pass after NOT VERIFIED on C19 at f43781d. Only C19 and the move since f43781d are judged. No test suite, lint or type check was run here. `git rev-parse HEAD` and `gh pr view 112 --json headRefOid` give the SHA above; `git status --short` is empty.

The move, at c5b8ee3:

    $ git rev-parse dbe32e4^{tree} 176a5f6^{tree}    -> b59332bc... twice (old and new base: same content)
    $ git rev-parse f43781d^{tree} 5fc0414^{tree}    -> fe01f9c8... twice (rebased head: same content)
    $ git diff --name-status 5fc0414 c5b8ee3         -> M tests/test_acceptance_okfreq.py
    $ git range-diff dbe32e4..f43781d 176a5f6..c5b8ee3   -> two commits "=", one added (c5b8ee3)

c5b8ee3 changes 6 lines, each "export rows" -> "row export" (five `_new_requirement` titles, one title assertion); line count unchanged, no marker or assertion removed. `git grep "export rows" tests` finds nothing. So the product, `requirements/`, docs, skills and examples are the ones judged at f43781d: C1-C18 are carried. Their logs are in `verifier/evidence/f43781d/`.

## Claims

C1 VERIFIED, carried from f43781d: only a test file changed since. `C1.log`, 25 PASS, 0 FAIL: no key, not listed, `off` -> no finding, exit 0; `warning` -> `W007 ... breaks wording rule one_shall: the description holds 2 SHALL, expected 1`, exit 0, in `--json` warnings; `error` -> same text with "(wording.one_shall.level: error)", exit 1, nothing written; with a link leaving `tiers/`, exit 2.

C2 VERIFIED, carried from f43781d: only a test file changed since. `C2-C5.log`, 100 PASS, 0 FAIL (C2 to C5): each of the ten rules, respected and broken, at `warning` and `error`, exact messages.

C3 VERIFIED, carried from f43781d: only a test file changed since. `C2-C5.log`: 60 words and 70 characters pass, 61 and 71 are reported; own limits replace the defaults; a folded description counts the same.

C4 VERIFIED, carried from f43781d: only a test file changed since. `C2-C5.log`: `SHALL NOT` counts one; subject forms; "Export" against "The export writes"; `20 ms`, `20ms` against "WCAG 2.2"; fenced headings are not sections.

C5 VERIFIED, carried from f43781d: only a test file changed since. `C2-C5.log`: `subject` and `actors` with an empty list report nothing; with a list they report.

C6 VERIFIED, carried from f43781d: only a test file changed since. `C6.log`: `draft`, `proposed`, `approved` reported; `deprecated`, `superseded` not.

C7 VERIFIED, carried from f43781d: only a test file changed since. `C7.log`, 35 PASS, 0 FAIL: each wrong setting gives its message, exit 1, no traceback; a null `wording` is accepted.

C8 VERIFIED, carried from f43781d: only a test file changed since. `C8.log`, 6 PASS, both coverage modes: `init` writes the block, `validate` -> "0 errors, 0 warnings", the guideline's example texts give no `W007`.

C9 VERIFIED, carried from f43781d: only a test file changed since. `C9.log`, 0 FAIL, against a build of the base dbe32e4 (same tree as 176a5f6): `init --force` leaves `config.yml` byte for byte, `validate` and `validate --prose` print the same, `new` writes the same text, UUID apart.

C10 VERIFIED, carried from f43781d: only a test file changed since. `C10.log` (4 PASS; its one FAIL is the probe expecting a non-zero exit) and `C10b.log`: a conflicting level is reported and the level kept, exit 0, by `config-merge` and `import`.

C11 VERIFIED, carried from f43781d: only a test file changed since. `C11.log`, 7 PASS: `(nominal)` and `(boundary)` written, titles in `scenarios:` without the kind, the HTML report shows the kinds.

C12 VERIFIED, carried from f43781d: only a test file changed since. `C12.log`, 6 PASS: `W001` and `W002` the same with and without rules; `W007` without `--prose`.

C13 VERIFIED, carried from f43781d: `requirements/` is unchanged. `C13.log`: `okfreq validate requirements` -> "44 requirements, 0 errors, 0 warnings"; `config.yml` lists exactly the four rules as `warning`; a copy with the SwRS-024 title lengthened gives "W007 ... title_length: 83 characters, at most 70".

C14 VERIFIED, carried from f43781d: both trees compared are unchanged. `C14.log`: `git diff --name-status dbe32e4 f43781d -- requirements/tiers` gives A SwRS-OKFSCHEMA-OKFREQ-024.md, M log.md, M the StRS (generated entry and Links line), M swrs/okfreq/index.md. No wording marker names 021; no conflict marker.

C15 VERIFIED, carried from f43781d: only a test file changed since. `C15.log`: the shipped guideline names `wording` and the four kinds, nothing of Studio; the installed skills explain `W007`, no link to `docs/` or `src/`.

C16 VERIFIED, carried from f43781d: examples and generator unchanged. `C16.log`: `just refresh-okfreq-examples` twice on a copy, exit 0; the 26 tracked example files equal the head, line endings apart; the bundle -> "4 requirements, 0 errors, 0 warnings"; 18 showcase outcomes with `wording_rules`. Seen again at c5b8ee3: CI log "PASSED tests/test_okfreq_html_diagrams.py::test_the_example_svg_is_what_the_command_draws" on 3.12, 3.13, macOS and Windows.

C17 VERIFIED, carried from f43781d: only a test file changed since. `C17.log`: the block pasted from the docs page -> "0 errors, 0 warnings"; the reference page and `docs/spec/okf-rec.md` name the key, ten rules and `W007`; the specifications page names `wording`, `W007` and links the reference; `okfreq-cli.md` has one `validate` row and one `lint` row with `W007` and `W008`.

C18 VERIFIED, carried from f43781d: only a test file changed since. `C18.log`, 5 PASS: same JSON keys and numbers with warnings; `error` counted, `format_version` unchanged.

C19 VERIFIED at c5b8ee3.

Gate `work/gates/20261227-094810.log` (Windows), first line "gate CR-130 ... head c5b8ee38f5a7fd3cc48cdae8895678576845fa6d", last line "result: pass at c5b8ee38f5a7fd3cc48cdae8895678576845fa6d"; `handoff CR-130` shows "[x] long gate passed".

    $ just preflight
    okfreq lint requirements --check --check-links    -> 0 indexes would change / 0 requirement OKF projections would change
    okfreq update-coverage requirements --check       -> 0 files would change
    release-notes ok; ty "All checks passed!"; mypy "Success: no issues found in 42 source files"
    2723 passed, 16 skipped

CI, run 52086077406, headSha c5b8ee38f5a7fd3cc48cdae8895678576845fa6d, conclusion success (`gh run view`, `gh pr checks 112`; log `work/ci-52086077406.log`, merge of c5b8ee3 into 176a5f6):

    preflight (3.12) pass: 2664 passed, 75 skipped
    preflight (3.13) pass: 2664 passed, 75 skipped
    macos pass:            2664 passed, 75 skipped
    cross-platform (windows-latest) pass: 2723 passed, 16 skipped
    3.12, 3.13, macOS: PASSED tests/test_acceptance_okfreq.py::test_validate_and_report_expose_gaps_and_drift_before_delivery

Steps that cannot run on the machine, with the reason: the 16 Windows skips, all "Acceptance tests run the installed POSIX console scripts" (9 in `test_acceptance_core.py`, 2 in `test_acceptance_okfkb.py`, 5 in `test_acceptance_okfreq.py`). All 16 PASSED on 3.12, 3.13 and macOS (counted per job in the CI log), so no other POSIX-only acceptance test is broken by `W007`. The scenarios' links to their tests are unchanged from f43781d (`requirements/` untouched) and `update-coverage --check` passes above.

## Posted description (PR 112)

Not judged in this pass.
