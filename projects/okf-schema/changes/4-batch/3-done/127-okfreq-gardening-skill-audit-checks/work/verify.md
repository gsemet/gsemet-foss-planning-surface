# CR-127 verification: VERIFIED

Head: f062ed398dce8412637c97465fc09799093bf5e9
open: none (C1 to C13 carried from bac9373, C14 and C15 judged again; base fde135f; PR 107 open at this head)
Note, not a claim: the reworded sentence does not cover an absent outside folder (see "Observation").

## Common facts

- Delta pass: `git log bac9373..HEAD` -> one commit, f062ed3; `git diff bac9373253cdf734b307130ab0e9c21c6834cfd9 f062ed398dce8412637c97465fc09799093bf5e9` -> two hunks, docs/source/reference/okfreq-configuration.md and requirements/tiers/log.md.
- `git rev-parse HEAD` -> f062ed398dce8412637c97465fc09799093bf5e9; `git status --porcelain` -> empty; `sha256sum uv.lock` -> 41f8e8697169dcb40f09b10a8bcdf1b39256c483763757f14869bcda164cbf1b, unchanged.
- Long gate, cited and not rerun: `gates/20261226-230723.log`, first line `gate CR-127 branch chantier/batch-03/cr-127-okfreq-warn-on-missing-markers-and-a-dee head f062ed398dce8412637c97465fc09799093bf5e9`, `2527 passed, 16 skipped`, last line `result: pass at f062ed398dce8412637c97465fc09799093bf5e9`. `handoff CR-127` -> `[x] long gate passed`.
- CI: `gh pr view 107 --json state,headRefOid,statusCheckRollup` -> OPEN, f062ed3..., `[]`. No check is listed at this head.
- No image was captured.

## Claims

C1 PASS, carried from bac9373: the interdiff rewords one docs paragraph and one log.md decision, no code, test or config moved. Judged at bac9373. `okfreq validate` (verifier/p1.py, approved SwRS with one kind of marker or none) -> `4 requirements, 0 errors, 3 warnings`, exit 0. SwRS-default-001 (test marker only): `W006 <file>: SwRS-default-001 has no implementation marker (@implements_req) in the source_dirs of config.yml. Put the marker beside the code or the test that already does this; never add one only to silence this finding. If no marker can apply, ask the owner for an annotation_exemption with its exemption_reason.` 002: `has no test marker (@tests_req) in the test_dirs`. 003: `has no implementation marker (@implements_req) in the source_dirs and no test marker (@tests_req) in the test_dirs`. Each string is once in `--json` warnings, errors `[]`. `lint` exit 0; `lint --check` after it exit 0 with the three W006.

C2 PASS, carried from bac9373: the interdiff rewords one docs paragraph and one log.md decision, no code, test or config moved. Judged at bac9373. `okfreq validate` (p2.py) -> draft, deprecated, superseded, exempt with a reason, fully marked and StRS: no finding. Approved SwRS-default-006 and a custom lifecycle `shipped` (007): one W006 each. `8 requirements, 0 errors, 2 warnings`, exit 0.

C3 PASS, carried from bac9373: the interdiff rewords one docs paragraph and one log.md decision, no code, test or config moved. Judged at bac9373. `okfreq validate` (p3.py) in the three StRS coverage modes -> the same four W006 each time (no implementation, no test, neither, `@accepts_req` only, which is not a test marker). SwRS with one of two scenarios tested: none. In mode 3 a wrong fragment gives `tests/test_a.py:3: @tests_req SwRS-default-005#S9 names no declared scenario of SwRS-default-005 (declared: S1, S2)`, exit 1, and no W006 for that requirement.

C4 PASS, carried from bac9373: the interdiff rewords one docs paragraph and one log.md decision, no code, test or config moved. Judged at bac9373. `validate`, `lint --check`, `lint` (p1.py, p3.py), whole setting matrix. Key absent: exit 0 with W006. `warning`: the same. `error`: `Error: <file>: <requirement> has no ... marker ... of config.yml. <advice> (missing_markers: error)`, no W006, exit 1 for all three; `lint` changed no file (sha256 snapshot; a stale swrs/index.md stayed unwritten, while at warning level it was written); `--json` errors hold it; `okfreq status` -> `errors: 1`. `error` plus a junction leaving tiers/: all three exit 2, `Concept path is outside the bundle: swrs/away`. `strict`: `Error: unsupported missing_markers: strict; expected one of: warning, error`, exit 1, no traceback, all three.

C5 PASS, carried from bac9373: the interdiff rewords one docs paragraph and one log.md decision, no code, test or config moved. Judged at bac9373. `missing_markers: error` with every marker present: `okfreq validate` -> `3 requirements, 0 errors, 0 warnings`, exit 0; `lint --check` -> 0 files would change, exit 0.

C6 PASS, carried from bac9373: the interdiff rewords one docs paragraph and one log.md decision, no code, test or config moved. Judged at bac9373. Marker keywords renamed to `@code_for` and `@check_for`: the requirement marked with the new words has no finding; the one marked with the old words: `has no implementation marker (@code_for) in the source_dirs and no test marker (@check_for) in the test_dirs`.

C7 PASS, carried from bac9373: the interdiff rewords one docs paragraph and one log.md decision, no code, test or config moved. Judged at bac9373. Scopes `{}`, null, list and '' x three modes x level absent or `error` x `validate`, `validate --json`, `lint --check`, `lint`, `status` -> no traceback; exit 0 at warning, 1 at error (`status` 0).

C8 PASS, carried from bac9373: the interdiff rewords one docs paragraph and one log.md decision, no code, test or config moved. Judged at bac9373. `okfreq init` -> config.yml has no `missing_markers`; `validate` -> `0 requirements, 0 errors, 0 warnings`. `config-merge`: a file without the key into a config without it: conflicts 0, key not added; a file with `missing_markers: error`: conflicts 0, key added; a file without the key into a config with `error`: conflicts 0, `error` stays.

C9 PASS, carried from bac9373: the interdiff rewords one docs paragraph and one log.md decision, no code moved. Judged at bac9373. p4.py, base 5bfe42a (`git archive`, imported through PYTHONPATH) against the head, same project, three modes: `generate-report` JSON identical once date and version are normalised; `trace --json` byte identical; `update-coverage --check` same exit and text; the report schema files are identical (`diff` exit 0). Base `validate` says 0 warnings, the head one W006.

C10 PASS, carried from bac9373: the interdiff rewords one docs paragraph and one log.md decision, not requirements/config.yml, a requirement or a marker. Judged at bac9373. `requirements/config.yml` holds `missing_markers: error`; `okfreq validate requirements` -> `41 requirements, 0 errors, 0 warnings`; `trace --json` missing_ids `[]`, warnings `[]`. p5.py on a throwaway copy: `lint --check` exit 0 (two W2 log.md links, only because docs/ is not copied); after removing the only `# @implements_req SwRS-OKFSCHEMA-CORE-007` (src/okf_schema/file_links.py): exit 1, the Error names SwRS-OKFSCHEMA-CORE-007 with `(missing_markers: error)`. tests/test_project_contract.py::test_this_repository_refuses_a_missing_marker asserts the level and ran in the gate.

C11 PASS, carried from bac9373: the interdiff rewords one docs paragraph and one log.md decision, no file under skills/ moved. Judged at bac9373. `okfreq install-skills <scratch>/c11-skills` -> okfreq, okfreq-gardening with references/audit.md, okfreq-setup. SKILL.md lines 114 and 179 link references/audit.md. audit.md holds the checks Marker placement, Tests against scenarios, Parent fit, StRS consistency, Missing StRS, Readability, then Large bundles; line 89: `An approved StRS is only reported: its fix needs the owner.` No docs/ or src/ link. `diff -r` installed against the worktree skill: no difference. `trace` on requirements: missing_ids `[]`.

C12 PASS, carried from bac9373: the interdiff rewords one docs paragraph and one log.md decision, no file under skills/ moved. Judged at bac9373. verifier/plant.py builds the project (two StRS, one approved; four SwRS; 120-word limit in project.guidelines.md). The installed skill alone was followed: `status`, `validate --prose` (one W006, SwRS-default-004), `lint --prose --check` exit 0, `index`, `graph --json`, `trace --json`, the marker grep, then every requirement, code, test, README and CHANGELOG. No file changed: sha256 of 21 files identical (verifier/c12-hashes.json). Limit: the auditor also planted the defects, so this is not a blind audit. Reported:
- 1 Marker placement: header block src/notes.py:3-4 (SwRS-001, 003) far from add() l.11 and search() l.20; move proposed, the user decides.
- 2 Tests against scenarios: SwRS-default-001 l.42-46, refusal of blank text (src/notes.py:12-13), no test; test_add_keeps_order (tests/test_notes.py:13), cited in its verification notes, has no marker. Unplanted: tests/test_notes.py:36-39 asserts the delete refusal only partly.
- 3 Parent fit: SwRS-default-004 l.13-14 (delete) derives from StRS-default-002 "finds a note"; StRS-default-001 proposed, the owner decides.
- 4 StRS consistency: approved StRS-default-001 l.33-34 says up to 100 notes; SwRS-default-002, src/notes.py:8 and the tests say 50. Only reported, to the owner.
- 5 Missing StRS: the `export` command (src/notes.py:35, README.md:3, CHANGELOG.md:8); none created.
- 6 Readability: StRS-default-002 has 304 words against 120; no diagram rule, so no missing diagram.
- Phase 4, W006: marker proposed at delete(), src/notes.py:24.
- Check 7: a brief can be written from it alone: task (checks 1 to 6 on one scope, read-only, write only the report), inputs (bundle root, scope with source_dirs and test_dirs, audit.md, guidelines, config.yml, report path), output (a table per StRS with requirement, check, file:line, proposed change, who decides; then unattached findings), limits (what was not read), then the synthesis order it gives.

C13 PASS, carried from bac9373: the interdiff rewords one docs paragraph and one log.md decision, no file under examples/ and no code moved. Judged at bac9373. `just refresh-okfreq-examples` twice -> exit 0 both, `git status --porcelain` empty after each (verifier/refresh-1.log, refresh-2.log); outcome `missing_markers`: "W006 for a SwRS with no marker; an error with missing_markers: error; clean once marked"; 3 example tests passed; `okfreq validate examples/okfreq-examples/` -> `4 requirements, 0 errors, 0 warnings` (retired SwRS-CORE-003 gives no W006).

C14 PASS. Judged at f062ed3. The interdiff touches docs/source/reference/okfreq-configuration.md:103-104 only among the documents this claim reads; grep of W006|missing_markers there still gives lines 89, 184, 187, 190, 193, 195-197, none inside the hunk. gates/20261226-230723.log:4119-4125: tests/test_public_specs.py rec-invalid-missing-markers, -error and -unknown PASSED. The other documents and specification pages: carried from bac9373, unchanged.

C15 PASS. Judged at f062ed3 (requirements/tiers/log.md moved). gates/20261226-230723.log, `just preflight`: line 12 `okfreq lint requirements --check --check-links --project-root .` -> `0 indexes would change`, `0 requirement OKF projections would change`; line 15 `okfreq update-coverage requirements --check` -> `0 files would change`; line 5449 `result: pass at f062ed398dce8412637c97465fc09799093bf5e9`. `git status --porcelain` after -> empty, so no generated diff is left. Scenario links: carried from bac9373, no test moved.

## The reworded sentence (f062ed3)

verifier/p6.py, real `okfreq` at f062ed3, disposable project with one StRS and one SwRS, both scope lists set to an absolute folder outside the project:

- existing folder holding the markers: `trace --json` -> `scope default: a folder of source_dirs outside the project is not scanned` and the same for test_dirs, no path; `update-coverage` -> 2 files updated, no document under tiers/ holds the folder. The new wording holds. PASS.
- absent folder: `update-coverage` -> 0 files updated, no document holds it (holds); `trace --json` -> `scope default: missing directory <scratch>/p6-absent`, the full path (core.py:2287). See "Observation".

## Extra checks asked in the earlier prompt (carried from bac9373: no code moved)

- Scope folder given as an absolute path outside the project: all modes `validate` exit 0 with W006, the folder is not scanned; `trace --json` warnings `scope default: a folder of source_dirs outside the project is not scanned` and the same for test_dirs, no path in them; `update-coverage` wrote 2 files, no document under tiers/ holds the folder or a home folder. An absolute folder inside the project is still scanned (0 warnings). PASS.
- `(?i)` id_pattern forms (`(?i)...`, `(?i)^...$`, `(?x) ... # id`, `(?i)(?s)...`), modes 1 and 3: `validate` exit 0, 0 errors, W006 only for the unmarked SwRS, no traceback. PASS.

## Observation (outside the claims, no verdict effect)

- "The scan warning, in the `warnings` of `okfreq trace --json`, names no path" (okfreq-configuration.md:103-104, log.md:19) is true of the not-scanned warning; an absolute outside folder that does not exist gives the `missing directory` warning with its full path (p6.py above). It is listed under Known gaps in work/pr-body.md.
- The earlier remark on the JSON report is answered in the docs: they no longer say that no report receives such a path. The JSON report still copies the configured scopes (seen at bac9373, carried: no code moved).
