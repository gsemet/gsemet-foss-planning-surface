# CR-130 verification: NOT VERIFIED (C19; C1-C18 verified)

Head: f43781df7d439d09a7711730cc3307172621a829
Failed: "C19": CI `preflight` is red at this head (3.12, 3.13, macOS): an acceptance test now gets a `W007` it does not expect. See "C19".
open: C19

## Method

Restack pass (old head c4f26d4 on c7eb2fc, now f43781d on dbe32e4). `okfreq` is `<worktree>/.venv/Scripts/okfreq.exe` (Python 3.12.10, package from `<worktree>/src`). The earlier probe scripts and `verifier/restack.py` were run at f43781d; output is in `verifier/evidence/f43781d/`. `git rev-parse HEAD` and `gh pr view 112 --json headRefOid` give the SHA above; `git status --short` is empty. Gate: `work/gates/20261227-042547.log`, first line "gate CR-130 ... head f43781df7d439d09a7711730cc3307172621a829", last line "result: pass at f43781d..."; `handoff CR-130` shows "[x] long gate passed". No test suite, lint or type check was run here.

## Claims

C1 VERIFIED at f43781d. `evidence/f43781d/C1.log`, 25 PASS, 0 FAIL: no key, not listed, `off` -> no finding, exit 0; `warning` -> `W007 ... breaks wording rule one_shall: the description holds 2 SHALL, expected 1`, exit 0, in `--json` warnings; `error` -> same text with "(wording.one_shall.level: error)", exit 1, nothing written; with a link leaving `tiers/`, exit 2.

C2 VERIFIED at f43781d. C2-C5.log, 100 PASS, 0 FAIL (C2 to C5): each of the ten rules, respected and broken, at `warning` and `error`, exact messages.

C3 VERIFIED at f43781d. C2-C5.log: 60 words and 70 characters pass, 61 and 71 are reported; own limits replace the defaults; a folded description counts the same.

C4 VERIFIED at f43781d. C2-C5.log: `SHALL NOT` counts one; subject forms; "Export" against "The export writes"; `20 ms`, `20ms` against "WCAG 2.2"; fenced headings are not sections.

C5 VERIFIED at f43781d. C2-C5.log: `subject` and `actors` with an empty list report nothing; with a list they report.

C6 VERIFIED at f43781d. C6.log: `draft`, `proposed`, `approved` reported; `deprecated`, `superseded` not.

C7 VERIFIED at f43781d. C7.log, 35 PASS, 0 FAIL: each wrong setting gives its message, exit 1, no traceback; a null `wording` is accepted.

C8 VERIFIED at f43781d. C8.log, 6 PASS, both coverage modes: `init` writes the block, `validate` -> "0 errors, 0 warnings", the guideline's example texts give no `W007`.

C9 VERIFIED at f43781d. C9.log, 0 FAIL, against a build of the new base dbe32e4 (the log's "0.21.0" labels are this base): `init --force` leaves `config.yml` byte for byte, `validate` and `validate --prose` print the same, `new` writes the same text, UUID apart. The comparison with 5bfe42a is carried from c4f26d4: the added base changes are other CRs'.

C10 VERIFIED at f43781d. C10.log (4 PASS; its one FAIL is the probe expecting a non-zero exit) and C10b.log: a conflicting level is reported and the level kept, exit 0, by `config-merge` and `import`.

C11 VERIFIED at f43781d. C11.log, 7 PASS: `(nominal)` and `(boundary)` written, titles in `scenarios:` without the kind, the HTML report shows the kinds.

C12 VERIFIED at f43781d. C12.log, 6 PASS: `W001` and `W002` the same with and without rules; `W007` without `--prose`.

C13 VERIFIED at f43781d. C13.log: `okfreq validate requirements` -> "44 requirements, 0 errors, 0 warnings", so the two requirements the new base brought meet the four rules; `config.yml` lists exactly those four as `warning`; a copy with the SwRS-024 title lengthened gives "W007 ... title_length: 83 characters, at most 70".

C14 VERIFIED at f43781d. C14.log: `git diff --name-status dbe32e4 f43781d -- requirements/tiers` gives A SwRS-OKFSCHEMA-OKFREQ-024.md, M log.md, M the StRS (generated entry and Links line), M swrs/okfreq/index.md. 024 is the old 021 with the same uuid; the only other difference is `tests/test_project_contract.py` in `tested_in_files`. No wording marker names 021; no conflict marker.

C15 VERIFIED at f43781d. C15.log: the shipped guideline names `wording` and the four kinds, nothing of Studio; the installed skills explain `W007`, no link to `docs/` or `src/`. Gate log: tests/test_skill_resources.py 28 PASSED, 0 FAILED.

C16 VERIFIED at f43781d. C16.log: `just refresh-okfreq-examples` twice on a copy, exit 0; all 26 tracked example files equal f43781d, line endings apart, SVG included; the example bundle -> "4 requirements, 0 errors, 0 warnings"; the showcase gives 18 outcomes with `wording_rules`, `trace_compare`, `known_deviations`. Linux: CI 3.12 "PASSED ...test_the_example_svg_is_what_the_command_draws" (CI.log), which closes the earlier Linux SVG gap.

C17 VERIFIED at f43781d. C17.log: the block pasted from the docs page -> "0 errors, 0 warnings"; the reference page and `docs/spec/okf-rec.md` name the key, ten rules and `W007`; the specifications page names `wording`, `W007` and links the reference; `okfreq-cli.md` has one `validate` row and one `lint` row with `W007` and `W008`. Gate log: tests/test_public_specs.py 216 PASSED, 0 FAILED.

C18 VERIFIED at f43781d. C18.log, 5 PASS: same JSON keys and numbers with warnings; `error` counted, `format_version` unchanged.

C19 NOT VERIFIED at f43781d. The first half holds: gate log "0 indexes would change", "0 requirement OKF projections would change", "0 files would change", "2723 passed, 16 skipped", "result: pass" (Windows). "`just preflight` is green" does not hold on Linux or macOS.

    $ gh pr checks 112          (run 52052211548, head f43781d)
    preflight (3.12) fail; preflight (3.13) fail; macos fail; cross-platform (windows-latest) pass
    FAILED tests/test_acceptance_okfreq.py::test_validate_and_report_expose_gaps_and_drift_before_delivery
    AssertionError: assert '4 requirements, 0 errors, 1 warnings' in '4 requirements, 0 errors, 2 warnings ...
    1 failed, 2663 passed, 75 skipped          (3.12 and macOS; 3.13 failed the same test, then was canceled)

The second warning is `W007 ... SwRS-default-001 breaks wording rule title_imperative: the title starts with the verb export`. It is this CR's: the base's CI passed at dbe32e4 (run 52046362200), and the same steps replayed with the CLI give 1 warning at dbe32e4 and 2 at f43781d (`CI-replay.log`; excerpt of the jobs in `CI.log`). The test creates a SwRS titled "export rows" in a new project, which now has the rules; the branch does not touch that file. Section 7 of the specification asks that such tests get texts that follow the rules, or name `W007`. The test is skipped on Windows, so neither the gate nor the c4f26d4 pass could see it: that pass verified C19 wrongly, with these tests among the skips it named.

## Posted description (PR 112)

Not judged in this pass. It is now out of date, for the next description pass: `SwRS-OKFSCHEMA-OKFREQ-021` (now 024); preflight "at c4f26d4"; both `UNVERIFIED` gaps (the Linux SVG test passed; the Linux jobs now run, and are red); "Stacked on the branch of CR-127 (#107)" (the base is CR-131's branch, #110).
