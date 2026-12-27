# Verification of CR-128

Result: NOT VERIFIED
Head: c0b1cf7f06cb89f46b635af6285e1f1a2d08e6c1
Failed: C13 (a write refused by a read-only file leaves temporary copies; a read-only moved requirement also leaves the project changed). See "C13".
UNVERIFIED: C15, the Linux half (Windows machine only). See "C15".

## Proof used below

All claims are judged at c0b1cf7f06cb89f46b635af6285e1f1a2d08e6c1, on Windows, Python 3.12.

- GATE: `work/gates/20261227-002957.log`, first line `gate CR-128 branch chantier/batch-03/cr-128-okfreq-move-move-a-requirement-to-anothe head c0b1cf7f...`, last `result: pass at c0b1cf7f...`; `2746 passed, 17 skipped`. Also `chantier handoff CR-128`: long gate checked.
- TEST: one single case, the test file the CR adds, run here: `<worktree>/.venv/Scripts/python.exe -m pytest -p no:cacheprovider -n 0 -q -rs tests/test_okfreq_move.py` gave `145 passed, 1 skipped` (skip: line 1327, no executable bit on Windows). The coverage threshold message is expected for one file.
- PROBE: `verifier/evidence/probe.py` -> `probe.log`, real `okfreq` CLI on disposable git projects.
- RO: `verifier/evidence/probe_ro.py` (helpers `probe_lib.py`) -> `probe_ro.log`, fresh disposable project.
- C17RUN: `verifier/evidence/c17.py` -> `c17.log`.

## C13

C13 FAILED (c0b1cf7). Claim: a write that fails at each step leaves the project unchanged, says so, and leaves no temporary file.

RO, `attrib +R` on one file, then `okfreq move SwRS-DEMO-CORE-001 --scope export --path requirements --yes` (first run of the same in `probe.log`, same result):

```
read-only src/export.py           exit 1  "Permission denied ... Nothing was changed."   changed: []
  left in the temporary folder: okfreq-move-ag_ar96a: [('2-export.py', 'read-only')]
read-only requirements/config.yml exit 1  "Permission denied ... Nothing was changed."   changed: []
  left in the temporary folder: okfreq-move-92mykub3: [('4-config.yml', 'read-only')]
read-only the moved requirement   exit 1
  Error: [WinError 5] ... 'SwRS-DEMO-CORE-001.md'
  Delete requirements/tiers/swrs/export/SwRS-DEMO-EXPORT-002.md          (no "Nothing was changed.")
  changed: ['requirements/tiers/swrs/export/SwRS-DEMO-EXPORT-002.md']    (read-only: True)
  left in the temporary folder: 7 files, '6-SwRS-DEMO-CORE-001.md' read-only
```

So on Windows a real failing write (source, settings) keeps copies of project files in the system temporary folder, against specification section 5 ("removed at the end when the project is whole"), and a failing removal leaves two files for one requirement.

Cause, read in `src/okf_schema/okfreq/move.py`: `shutil.copy2` (backup) and `shutil.copymode` (new requirement file) carry the read-only attribute; `shutil.rmtree(backup, ignore_errors=True)` and the unlink of the created file then fail on Windows. The tests inject the failure after a successful write, so they never meet it.

The other injections pass: TEST `test_a_failed_write_leaves_the_project_unchanged` (8 steps), failed trace check, old ID still a requirement, Ctrl-C; PROBE, removal refused because the file is held open (exit 1, `Nothing was changed.`, `changed: []`, `temp folders left: []`); PROBE, real SIGINT after five steps (each `Nothing was changed.`, `changed []`, `temp []`).

## Other claims

C1 PASS (c0b1cf7). PROBE `okfreq move SwRS-DEMO-CORE-001 --scope export --path requirements`: exit 0, report ending `Nothing was written. Pass --yes to apply.`, then `project changed by the preview: []; git status: ''; temp: []`. TEST pins the exact text.
Note, no claim failed for it: the preview lists a citation that stays in the moved file under its new path, which does not exist yet.

C2 PASS (c0b1cf7). PROBE with `--yes`: exit 0, `old file exists: False; new file exists: True`; the diff of the moved file holds only `id`, `scope`, the relative links and the old ID in the body; `uuid`, `x-team: blue # the team`, `-0010` and the web address unchanged.

C3 PASS (c0b1cf7). PROBE: approval fields absent from every diff; `validate` exit 0, 0 errors; log: `Moved SwRS-DEMO-CORE-001 (Export rows) from scope core to export; it is now SwRS-DEMO-EXPORT-002, approval kept. ... Also edited, approval kept: SwRS-DEMO-CORE-002.`

C4 PASS (c0b1cf7). TEST `test_relation_field_follows` (each field), `test_superseded_by_path_follows`, `test_relative_superseded_by_of_a_moved_file_gets_the_slash_form`: passed. C17RUN: `Requirements that name it: 3`, trace check OK.

C5 PASS (c0b1cf7). TEST `test_bodies_and_links_follow`, `test_relative_links_of_a_moved_file_still_reach_their_target`: passed. PROBE diff: `[count](SwRS-DEMO-CORE-002.md)` -> `[count](../core/SwRS-DEMO-CORE-002.md)`, `/swrs/core/...` -> `/swrs/export/...`.

C6 PASS (c0b1cf7). PROBE `okfreq trace-compare trace-before.json trace-after.json --mapping requirements/mappings/move-2026-12-27-1.yml`: exit 0, `OK: 5 requirements before, 5 after, 1 mapped; files, marker counts and scenario fragments are the same.` TEST `test_markers_follow`, default and custom keywords.

C7 PASS (c0b1cf7). PROBE bulk with two bad entries: exit 1, `unknown requirement: SwRS-NONE-001` and `unknown scope: nowhere; ...`, `changed by the refused bulk: []`. Good bulk, both directions, two citing each other: exit 0, `Moved 2 requirements. Trace check: OK: 6 ... 2 mapped`, citations rewritten both ways. TEST `test_bulk_moves_requirements_that_cite_each_other`.

C8 PASS (c0b1cf7). PROBE: moved the highest core number (004) away, then `okfreq new swrs ... --scope core` created `SwRS-DEMO-CORE-005`; `retired_ids` lists the old IDs, the config comment kept. TEST `test_number_follows_the_used_ones_and_the_old_one_is_retired`.

C9 PASS (c0b1cf7). PROBE: `move-2026-12-27-1.yml` (`SwRS-DEMO-CORE-001: SwRS-DEMO-EXPORT-002`), then `-2.yml`; `--mapping <scratch>/elsewhere/map.json` wrote JSON and added nothing in `mappings/`; an existing file: exit 1, `already exists; choose another name.`, nothing changed. `trace-compare` read the first one (C6).

C10 PASS (c0b1cf7). PROBE: `every former log line kept in order, byte for byte: True`, new `## 2026-12-27` entry above. TEST `test_log_gains_an_entry_and_keeps_its_lines` (heading present, absent, no log).

C11 PASS (c0b1cf7). PROBE: `Cited elsewhere, not changed: 5` with file:line (doc, docstring, second marker place, script, web address), ignored `ignored/note.md` not listed, files unchanged. TEST `test_citations_are_listed_and_left_with_git`, `..._without_git` (three cases), `..._stop_at_the_project_folder`: passed.

C12 PASS (c0b1cf7). PROBE, preview and `--yes`, each exit 1, empty stdout, `changed []`, exact messages: unknown ID, unknown scope, already in scope, not lockable, id pattern, markers name the new ID, mapping exists, names no requirement, leaves the project. RO: `Error: requirement ID collision: SwRS-DEMO-EXPORT-002`, preview and `--yes`, `changed []` (the PROBE's own case of that name built a duplicate ID and is not the proof).

C14 PASS (c0b1cf7). TEST `test_a_file_that_cannot_be_put_back_is_named_with_its_copy`, `test_a_created_file_that_cannot_be_deleted_is_named`: passed. RO shows the second message for real (`Delete ...`).

C15 UNVERIFIED (c0b1cf7). Windows proven by TEST `test_a_source_file_keeps_its_bytes`, `test_requirement_files_keep_their_line_endings`, `test_a_linked_source_file_stays_a_link`: passed. Linux cases (line endings, executable bit, link) not run: no Linux here, and `chantier handoff` and the PR show no CI check at the head (base is not main).

C16 PASS (c0b1cf7). PROBE and C17RUN, after the move: `update-coverage`, `lint`, then `validate` exit 0 with 0 errors, `update-coverage --check` `0 files would change` exit 0, `lint --check` `0 indexes would change` exit 0. The only new findings left are W2 on links of `tiers/log.md`.

C17 PASS (c0b1cf7). C17RUN on a copy made with `git archive` and `git init`, leaving out `skills-evals/results` and `.github/changes` (tracked paths too long under the scratch folder; `git grep` finds no marker of the old ID in them). Before: `old-ID markers before: 28` (2 `@implements_req` in 2 files, 26 `@tests_req` in 4). `okfreq move SwRS-OKFSCHEMA-CORE-010 --scope okfreq --path requirements --yes`: `-> SwRS-OKFSCHEMA-OKFREQ-023`, `Trace check: OK: 43 requirements before, 43 after, 1 mapped`, `old-ID markers after: 0; new-ID ... 28`, `same files, verbs, fragments and numbers: True`, `docs/source/explanation/project-feature-coverage.md:47` listed. Preview on the worktree itself gives the same single citation; `worktree status after: b''`.

C18 PASS (c0b1cf7). `git grep` for "never change/renumber/rename ... ID" over `skills`, `src/okf_schema/data`, `docs`, `README.md`, the guideline copies: each hit about requirement IDs names `okfreq move`. One line does not, `skills/okfreq/references/operations.md:195` "Never change existing IDs or UUIDs when changing allocation settings.": read as limited to a settings change, not a ban on a move. The scenario rule `An id is never reused and is not renumbered when a path is reordered or removed:` is identical at base and head. GATE: `test_public_specs.py` 215 passed, `test_skill_resources.py` 23, `test_shipped_files.py` 24, none failed or skipped.

C19 PASS (c0b1cf7). `okfreq install-skills <scratch>/skills`: installed `okfreq`, `okfreq-gardening`, `okfreq-setup`. Installed `okfreq/references/operations.md` "Move a requirement": both modes, bulk file, refusal table, exit codes, **Recovery**. Search of the installed files for links to `docs/` or `src/`: `none`.

C20 PASS (c0b1cf7). `just refresh-okfreq-examples` twice on a disposable copy of the head (`UV_PROJECT_ENVIRONMENT` = the worktree's `.venv`, no sync): `run 1 exit 0`, `run 2 exit 0`, showcase prints `"move_requirement": "previewed, then moved with its markers and a trace check; the old number is not reused"`, `git diff` empty after both (status `M` is line endings only). Log `verifier/evidence/c20-run1.log`.

C21 PASS (c0b1cf7). `git diff --name-only <merge-base>..HEAD -- tests`: `test_okfreq.py`, which holds the `new`/`retire` tests, is not touched. Changed: two counts, and the boundary fixture gains a second scope for `move` with the `new`/`retire` cases as before. GATE: `test_okfreq.py` 158 passed, `test_okfreq_boundary.py` 183 passed, none failed.

C22 PASS (c0b1cf7). GATE `$ just preflight`, `result: pass`. `SwRS-OKFSCHEMA-OKFREQ-022` has `implemented_in_files` `cli.py`, `move.py` and `tested_in_files` `tests/test_okfreq_move.py`; the gate reports `0 files would change`, `0 indexes would change`. `CHANGELOG.md` is not edited by the CR's commits (the one line of difference with the base tip is its later commit 10f3141).

C23 PASS (c0b1cf7). TEST `test_an_id_without_the_token_of_its_scope_gets_a_number`, `test_text_fields_follow_but_external_ones`: passed.

C24 PASS (c0b1cf7). TEST `test_owner_is_named_only_when_it_changes_under_approval` (cases): passed. PROBE: `owner: alice@example.org -> bob@example.org` and both names in the log entry; none for the draft `SwRS-DEMO-CORE-003`.

C25 PASS (c0b1cf7). TEST `test_an_approved_citer_is_marked` (cases): passed. PROBE: `SwRS-DEMO-CORE-002.md (approved, approval kept)`, named in the log.

C26 PASS (c0b1cf7). PROBE, every unusable `--from` line in JSON and YAML, preview and `--yes`: each `exit 2, stdout '', 1 line: Error: ...` with the specified text, no traceback, `changed: []` (`probe.log`, "=== C26"). Also five usage errors, exit 2, empty stdout.

C27 PASS (c0b1cf7). `git diff` shows `mappings/` in the three layouts and in the bundle root text of the two skill files (installed `operations.md:127`). PROBE and C17RUN: `validate` and `lint --check` exit 0 on a bundle with `mappings/`.
