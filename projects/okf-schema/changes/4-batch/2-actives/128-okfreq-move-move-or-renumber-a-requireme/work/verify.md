# Verification of CR-128

Result: VERIFIED
Head: 63b7f566fc1fc1b72d0d83131e5111d4d1b36ed4
open: none

## Judged at 63b7f56

Windows, Python 3.12, plus the CI logs of PR 108 for Linux. No test suite, lint or type check run here.

C13 PASS (63b7f56). A failing write leaves the project unchanged, says so, and leaves no temporary file.
RO2: `verifier/probe_ro2.py <worktree> <scratch>` -> `verifier/evidence/probe_ro2.log`, real `okfreq` CLI on disposable git projects, files locked with `attrib +R`, TEMP redirected. Result line: `21 cases, 0 bad: []`.
- `okfreq move SwRS-DEMO-CORE-001 --scope export --path requirements --yes`, read-only source file, test file, `requirements/config.yml`, moved requirement, citing requirement, parent StRS, log, every file at once; and `--from bulk.yml` with the second removal refused after the first: each `exit 1`, `Error: ... Permission denied` (or `WinError 5`), `Nothing was changed.`, `changed: []`, `attributes changed on remaining files: []`, temporary folder empty.
- Success (nothing read-only; unrelated files read-only; bulk): `exit 0`, temporary folder empty.
- Old file held open: `exit 1`, `WinError 32`, `Nothing was changed.`, unchanged, temporary folder empty.
- Real SIGINT after settings, new file, requirement, source, removal, log, mapping, projection: each `exit 1`, `Error: Interrupted.\nNothing was changed.`, `changed []`, `temp []`.
CI at 63b7f56 (`verifier/evidence/ci-63b7f56.log` and the job logs), Linux and Windows: `test_a_failed_write_leaves_the_project_unchanged` (8 steps), failed trace check, old ID still a requirement, interrupted move, and the four read-only tests: PASSED.
On Linux a read-only moved requirement does not refuse the removal, so the move succeeds (`test_a_read_only_moved_requirement`, success branch, PASSED): no write fails there.

C14 PASS (63b7f56). The delta changes the rollback (`_delete`, `_put_back`). CI at 63b7f56, `preflight (3.12)` and `cross-platform (windows-latest)` logs: `PASSED ...::test_a_file_that_cannot_be_put_back_is_named_with_its_copy`, `PASSED ...::test_a_created_file_that_cannot_be_deleted_is_named`.

C15 PASS (63b7f56). `gh pr checks 108 -R gsemet/okf-schema`: `preflight (3.12)`, `preflight (3.13)`, `cross-platform (windows-latest)`, `macos` pass. Job logs (`HEAD is now at fa29e83 Merge 63b7f56... into b40352d...`), extract in `verifier/evidence/ci-63b7f56.log`:
- Linux (3.12 and 3.13): `test_a_source_file_keeps_its_bytes[lf|crlf|mixed|bom|not_utf8]`, `test_requirement_files_keep_their_line_endings`, `test_a_source_file_keeps_its_mode` (executable bit), `test_a_linked_source_file_stays_a_link`: all PASSED; 151 move tests passed, none skipped; `2818 passed, 77 skipped`.
- Windows: the same byte, line ending and link cases PASSED; only `test_a_source_file_keeps_its_mode` skipped (`Windows has no executable bit`); `2878 passed, 17 skipped`.

C16 PASS (63b7f56). `verifier/c16c.py` -> `verifier/evidence/c16c.log`, prepared project: baseline `validate` exit 0, 3 warnings (W006, two W007); after `move --yes`, `update-coverage`, `lint`: `validate` exit 0, 0 errors, the same three (W007 now under the new ID) plus `W2 tiers/log.md`; `update-coverage --check` `0 files would change` exit 0; `lint --check` `0 indexes would change` exit 0.
Note, outside this claim's proof: on the repository copy of C17 (`verifier/evidence/c16b.log`, baseline 0 warnings), the same commands exit 0 and add the five `W2 tiers/log.md` and one `W008`: the moved `SwRS-OKFSCHEMA-CORE-010` has a `known_deviation` and scope `okfreq` follows no standard. The move keeps the field, as section 2 asks, and W008 (a check that came with the base, not in the specification) is right about the result; the preview does not announce it.

C17 PASS (63b7f56). `verifier/c17b.py <worktree> <scratch>` -> `verifier/evidence/c17b.log`, copy of the head made with `git archive` and `git init` (without `skills-evals/results`, `.github/changes`: paths too long; `git grep` finds no marker of the old ID there). `old-ID markers before: 28`; `okfreq move SwRS-OKFSCHEMA-CORE-010 --scope okfreq --path requirements --yes` -> `SwRS-OKFSCHEMA-OKFREQ-025`, `Trace check: OK: 45 requirements before, 45 after, 1 mapped`; `old-ID markers after: 0; new-ID ... 28`; `same files, verbs, fragments and numbers: True`; `docs/source/explanation/project-feature-coverage.md:49` listed; `worktree status after: b''`.

C18 PASS (63b7f56). `git grep -i -E "(never|not|cannot|must not)...(renumber|change ... ID|rename ... ID)"` over `skills`, `src/okf_schema/data`, `docs`, `README.md`, guideline copies and example: hits on requirement IDs name `okfreq move`; the others are scenario IDs (`SKILL.md:314`, `okf-rec.md:710`, guideline line 339/341), the settings line `operations.md:221` and the notes at `okfreq-cli.md:543`, `examples/okfreq-examples/README.md:153`. `git grep -c "An id is never reused and is not renumbered when a path is reordered or removed"`: 1 in each of the three guideline copies, at HEAD and at b40352d. CI logs: `test_public_specs` 216, `test_skill_resources` 28, `test_shipped_files` 24 PASSED.

C22 PASS (63b7f56). `work/gates/20261227-104534.log`, first line `gate CR-128 ... head 63b7f566fc1fc1b72d0d83131e5111d4d1b36ed4`, `$ just preflight`, `2878 passed, 17 skipped`, `0 files would change`, `0 indexes would change`, last `result: pass at 63b7f56...`; `chantier handoff CR-128`: `[x] long gate passed`. `git status --short` after it: empty, so preflight's generated files (`cz changelog`, examples, guideline) equal the committed ones: the two new `CHANGELOG.md` lines are the generator's output, not a hand edit (specification section 6). `SwRS-OKFSCHEMA-OKFREQ-022` links: as at c0b1cf7 (`cli.py`, `move.py`; `tests/test_okfreq_move.py`).

## Carried claims

C1 PASS, carried from c0b1cf7: the interdiff adds only read-only handling to `move.py` (`_delete`, `_put_back`, `_discard`), its tests and two CHANGELOG lines; the rest is the rebase's context; CI ran the move tests at 63b7f56 with no failure.
PROBE `okfreq move SwRS-DEMO-CORE-001 --scope export --path requirements`: exit 0, report ending `Nothing was written. Pass --yes to apply.`, then `project changed by the preview: []; git status: ''; temp: []`. TEST pins the exact text.
Note, no claim failed for it: the preview lists a citation that stays in the moved file under its new path, which does not exist yet.

C2 PASS, carried from c0b1cf7: the interdiff adds only read-only handling to `move.py` (`_delete`, `_put_back`, `_discard`), its tests and two CHANGELOG lines; the rest is the rebase's context; CI ran the move tests at 63b7f56 with no failure.
PROBE with `--yes`: exit 0, `old file exists: False; new file exists: True`; the diff of the moved file holds only `id`, `scope`, the relative links and the old ID in the body; `uuid`, `x-team: blue # the team`, `-0010` and the web address unchanged.

C3 PASS, carried from c0b1cf7: the interdiff adds only read-only handling to `move.py` (`_delete`, `_put_back`, `_discard`), its tests and two CHANGELOG lines; the rest is the rebase's context; CI ran the move tests at 63b7f56 with no failure.
PROBE: approval fields absent from every diff; `validate` exit 0, 0 errors; log: `Moved SwRS-DEMO-CORE-001 (Export rows) from scope core to export; it is now SwRS-DEMO-EXPORT-002, approval kept. ... Also edited, approval kept: SwRS-DEMO-CORE-002.`

C4 PASS, carried from c0b1cf7: the interdiff adds only read-only handling to `move.py` (`_delete`, `_put_back`, `_discard`), its tests and two CHANGELOG lines; the rest is the rebase's context; CI ran the move tests at 63b7f56 with no failure.
TEST `test_relation_field_follows` (each field), `test_superseded_by_path_follows`, `test_relative_superseded_by_of_a_moved_file_gets_the_slash_form`: passed. C17RUN: `Requirements that name it: 3`, trace check OK.

C5 PASS, carried from c0b1cf7: the interdiff adds only read-only handling to `move.py` (`_delete`, `_put_back`, `_discard`), its tests and two CHANGELOG lines; the rest is the rebase's context; CI ran the move tests at 63b7f56 with no failure.
TEST `test_bodies_and_links_follow`, `test_relative_links_of_a_moved_file_still_reach_their_target`: passed. PROBE diff: `[count](SwRS-DEMO-CORE-002.md)` -> `[count](../core/SwRS-DEMO-CORE-002.md)`, `/swrs/core/...` -> `/swrs/export/...`.

C6 PASS, carried from c0b1cf7: the interdiff adds only read-only handling to `move.py` (`_delete`, `_put_back`, `_discard`), its tests and two CHANGELOG lines; the rest is the rebase's context; CI ran the move tests at 63b7f56 with no failure.
PROBE `okfreq trace-compare trace-before.json trace-after.json --mapping requirements/mappings/move-2026-12-27-1.yml`: exit 0, `OK: 5 requirements before, 5 after, 1 mapped; files, marker counts and scenario fragments are the same.` TEST `test_markers_follow`, default and custom keywords.

C7 PASS, carried from c0b1cf7: the interdiff adds only read-only handling to `move.py` (`_delete`, `_put_back`, `_discard`), its tests and two CHANGELOG lines; the rest is the rebase's context; CI ran the move tests at 63b7f56 with no failure.
PROBE bulk with two bad entries: exit 1, `unknown requirement: SwRS-NONE-001` and `unknown scope: nowhere; ...`, `changed by the refused bulk: []`. Good bulk, both directions, two citing each other: exit 0, `Moved 2 requirements. Trace check: OK: 6 ... 2 mapped`, citations rewritten both ways. TEST `test_bulk_moves_requirements_that_cite_each_other`.

C8 PASS, carried from c0b1cf7: the interdiff adds only read-only handling to `move.py` (`_delete`, `_put_back`, `_discard`), its tests and two CHANGELOG lines; the rest is the rebase's context; CI ran the move tests at 63b7f56 with no failure.
PROBE: moved the highest core number (004) away, then `okfreq new swrs ... --scope core` created `SwRS-DEMO-CORE-005`; `retired_ids` lists the old IDs, the config comment kept. TEST `test_number_follows_the_used_ones_and_the_old_one_is_retired`.

C9 PASS, carried from c0b1cf7: the interdiff adds only read-only handling to `move.py` (`_delete`, `_put_back`, `_discard`), its tests and two CHANGELOG lines; the rest is the rebase's context; CI ran the move tests at 63b7f56 with no failure.
PROBE: `move-2026-12-27-1.yml` (`SwRS-DEMO-CORE-001: SwRS-DEMO-EXPORT-002`), then `-2.yml`; `--mapping <scratch>/elsewhere/map.json` wrote JSON and added nothing in `mappings/`; an existing file: exit 1, `already exists; choose another name.`, nothing changed. `trace-compare` read the first one (C6).

C10 PASS, carried from c0b1cf7: the interdiff adds only read-only handling to `move.py` (`_delete`, `_put_back`, `_discard`), its tests and two CHANGELOG lines; the rest is the rebase's context; CI ran the move tests at 63b7f56 with no failure.
PROBE: `every former log line kept in order, byte for byte: True`, new `## 2026-12-27` entry above. TEST `test_log_gains_an_entry_and_keeps_its_lines` (heading present, absent, no log).

C11 PASS, carried from c0b1cf7: the interdiff adds only read-only handling to `move.py` (`_delete`, `_put_back`, `_discard`), its tests and two CHANGELOG lines; the rest is the rebase's context; CI ran the move tests at 63b7f56 with no failure.
PROBE: `Cited elsewhere, not changed: 5` with file:line (doc, docstring, second marker place, script, web address), ignored `ignored/note.md` not listed, files unchanged. TEST `test_citations_are_listed_and_left_with_git`, `..._without_git` (three cases), `..._stop_at_the_project_folder`: passed.

C12 PASS, carried from c0b1cf7: the interdiff adds only read-only handling to `move.py` (`_delete`, `_put_back`, `_discard`), its tests and two CHANGELOG lines; the rest is the rebase's context; CI ran the move tests at 63b7f56 with no failure.
PROBE, preview and `--yes`, each exit 1, empty stdout, `changed []`, exact messages: unknown ID, unknown scope, already in scope, not lockable, id pattern, markers name the new ID, mapping exists, names no requirement, leaves the project. RO: `Error: requirement ID collision: SwRS-DEMO-EXPORT-002`, preview and `--yes`, `changed []` (the PROBE's own case of that name built a duplicate ID and is not the proof).

C19 PASS, carried from c0b1cf7: the delta touches no skill file; `test_skill_resources` PASSED at 63b7f56.
`okfreq install-skills <scratch>/skills`: installed `okfreq`, `okfreq-gardening`, `okfreq-setup`. Installed `okfreq/references/operations.md` "Move a requirement": both modes, bulk file, refusal table, exit codes, **Recovery**. Search of the installed files for links to `docs/` or `src/`: `none`.

C20 PASS, carried from c0b1cf7: the gate at 63b7f56 ran `just refresh-okfreq-examples` once and left no diff; `test_okfreq_showcase_runs_in_an_empty_project` (19 outcomes, `move_requirement` among them) PASSED; the second run is carried, the delta does not touch the example.
`just refresh-okfreq-examples` twice on a disposable copy of the head (`UV_PROJECT_ENVIRONMENT` = the worktree's `.venv`, no sync): `run 1 exit 0`, `run 2 exit 0`, showcase prints `"move_requirement": "previewed, then moved with its markers and a trace check; the old number is not reused"`, `git diff` empty after both (status `M` is line endings only). Log `verifier/evidence/c20-run1.log`.

C21 PASS, carried from c0b1cf7: `git diff --stat b40352d..63b7f56 -- tests` still leaves `test_okfreq.py` untouched; the delta touches neither allocation, `retired_ids` nor the log entry.
`git diff --name-only <merge-base>..HEAD -- tests`: `test_okfreq.py`, which holds the `new`/`retire` tests, is not touched. Changed: two counts, and the boundary fixture gains a second scope for `move` with the `new`/`retire` cases as before. GATE: `test_okfreq.py` 158 passed, `test_okfreq_boundary.py` 183 passed, none failed.

C23 PASS, carried from c0b1cf7: the interdiff adds only read-only handling to `move.py` (`_delete`, `_put_back`, `_discard`), its tests and two CHANGELOG lines; the rest is the rebase's context; CI ran the move tests at 63b7f56 with no failure.
TEST `test_an_id_without_the_token_of_its_scope_gets_a_number`, `test_text_fields_follow_but_external_ones`: passed.

C24 PASS, carried from c0b1cf7: the interdiff adds only read-only handling to `move.py` (`_delete`, `_put_back`, `_discard`), its tests and two CHANGELOG lines; the rest is the rebase's context; CI ran the move tests at 63b7f56 with no failure.
TEST `test_owner_is_named_only_when_it_changes_under_approval` (cases): passed. PROBE: `owner: alice@example.org -> bob@example.org` and both names in the log entry; none for the draft `SwRS-DEMO-CORE-003`.

C25 PASS, carried from c0b1cf7: the interdiff adds only read-only handling to `move.py` (`_delete`, `_put_back`, `_discard`), its tests and two CHANGELOG lines; the rest is the rebase's context; CI ran the move tests at 63b7f56 with no failure.
TEST `test_an_approved_citer_is_marked` (cases): passed. PROBE: `SwRS-DEMO-CORE-002.md (approved, approval kept)`, named in the log.

C26 PASS, carried from c0b1cf7: the interdiff adds only read-only handling to `move.py` (`_delete`, `_put_back`, `_discard`), its tests and two CHANGELOG lines; the rest is the rebase's context; CI ran the move tests at 63b7f56 with no failure.
PROBE, every unusable `--from` line in JSON and YAML, preview and `--yes`: each `exit 2, stdout '', 1 line: Error: ...` with the specified text, no traceback, `changed: []` (`probe.log`, "=== C26"). Also five usage errors, exit 2, empty stdout.

C27 PASS, carried from c0b1cf7: the delta touches no document of the layouts.
`git diff` shows `mappings/` in the three layouts and in the bundle root text of the two skill files (installed `operations.md:127`). PROBE and C17RUN: `validate` and `lint --check` exit 0 on a bundle with `mappings/`.

## Proof names used by the carried claims (files and logs of c0b1cf7)

These ran at c0b1cf7f06cb89f46b635af6285e1f1a2d08e6c1, on Windows, Python 3.12.

- GATE: `work/gates/20261227-002957.log`, first line `gate CR-128 branch chantier/batch-03/cr-128-okfreq-move-move-a-requirement-to-anothe head c0b1cf7f...`, last `result: pass at c0b1cf7f...`; `2746 passed, 17 skipped`. Also `chantier handoff CR-128`: long gate checked.
- TEST: one single case, the test file the CR adds, run here: `<worktree>/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -n 0 -q -rs tests/test_okfreq_move.py` gave `145 passed, 1 skipped` (skip: line 1327, no executable bit on Windows). The coverage threshold message is expected for one file.
- PROBE: `verifier/evidence/probe.py` -> `probe.log`, real `okfreq` CLI on disposable git projects.
- RO: `verifier/evidence/probe_ro.py` (helpers `probe_lib.py`) -> `probe_ro.log`, fresh disposable project.
- C17RUN: `verifier/evidence/c17.py` -> `c17.log`.
