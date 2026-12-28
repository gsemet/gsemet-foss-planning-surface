# CR-135 verification: VERIFIED

Head: 083969f99fc4fe3d604b6a9e99497f30cf5ade1c

Result: C1 to C12 met at this head. Full pass, run through the `okfreq` command line on scratch projects.
open: none

Base of the comparisons: `6b640df` (`origin/main`). Head of the runs: `083969f`. Python 3.12, Windows.
`<v>` is `work/scratch/v`. Scripts: `work/verifier/`. Before and after: `work/verifier/evidence/before-after.md`.
No image captured or carried by the PR, so no look to record. No background task started.

## Claims

C1 met, at 083969f. `c123.py`: `is_warning_finding` gives True for `W005 config.yml:`, `W17 a.yaml:`, `W5 ...`, `W18 ...`; False for `W:\bundle\tiers\a.md: missing title`, `Web/tests/test_x.py:3: ...`, `I1 ...`, `W a`, `W1: x`, `WIP1 x`.
`grep -rnE "startswith\(\(?[\"']W|\[0\] == [\"']W|\[:1\] == [\"']W|[\"']W[\"']" --include=*.py src/okf_schema/okfreq` finds one line, `cli.py:542 startswith(("W5 ", "W18 "))` (code and space, not the old test). No `startswith("W")` left. Every warning the sources build is `W<digits> ` followed by text, so none turned into an error.

C2 met, at 083969f. `c123.py` with `inject_drive.py` (no drive `W:` on this machine), finding `W:\bundle\tiers\a.md: missing title`:
- `validate`: exit 1, `3 requirements, 1 errors, 0 warnings`, stderr `Error: W:\bundle\tiers\a.md: missing title`
- `validate --json`: exit 1, `errors` holds that one finding, no `W:` in `warnings`
- `lint`: exit 1, same `Error:` line
- `status`: exit 0, `"errors": 1`
- `generate-report --output-json`: `legacy.errors` holds it, `schema_health.errors=1`
- Base: exit 0, `0 errors, 1 warnings`, `status` `"errors": 0`, report `errors=[]`.

C3 met, at 083969f. `c123.py`: mode `linked-swrs-and-acceptance-paths`, `test_dirs: [Web/tests]`, `# @accepts_req StRS-default-001` without fragment. `okfreq validate`: exit 1, `2 requirements, 1 errors, 1 warnings`, stderr `Error: Web/tests/test_x.py:3: @accepts_req StRS-default-001 has no scenario fragment; ... (this marker does not count)`. `status` counts 1 error, `lint --check` prints the same `Error:`. Base: `validate` exit 0, `0 errors, 2 warnings`.

C4 met, at 083969f. `c45.py`, folder without a bundle. Each of `validate`, `validate --json`, `lint`, `lint --check`, `trace`, `trace --json`, `status`, `scope`, `update-coverage` (and `--check`), `generate-report` (plain, JSON/Markdown, all HTML outputs), `move` (preview, `--yes`, `--from`), `purge` (preview, `--yes`, `--scope`), `new strs`, `new swrs`, `config-merge`, `import`:
`exit=1 stdout='' one-line-exact=True tree=[] out=[]` (nothing created in the folder nor at the output paths). Line:
`Error: no config.yml in <v>\c4, nor in its requirements, .agents/requirements or .github/requirements folder`
Same with no path argument (cwd), with an empty `requirements/` folder given, and with a file as path. Base: every one of the 23 command lines ends with a traceback.
`archive --yes`, `retire --yes`, `supersede --yes` on an existing requirement, `config.yml` deleted, `requirements/` and `.agents/requirements` layouts: exit 1, that line, stdout empty, project byte-identical. Base: `FileNotFoundError` traceback. Unknown ID: `Error: unknown requirement: SwRS-default-999`. `archive` without `--yes` keeps its base refusal `pass --yes`.

C5 met, at 083969f. `c45.py`: `index`, `search export`, `graph` on an empty folder and on a bundle whose `config.yml` is deleted: head and base both exit 0, stdout, stderr and code identical.

C6 met, at 083969f. `c6.py`, `scopes:` emptied:
- `move ID --scope export` (preview, `--yes`): exit 1, `Error: unknown scope: export; config.yml has: none`; `--from` two lines, one per unknown scope; project byte-identical. Base: `TypeError`.
- `scope`: `{}` (base `null`).
- `generate-report --output-json`: `source_and_test_directories: {}`, valid against `r.schema.json` written beside it (base `None is not of type 'object'`); `config.yml` not rewritten.
- Purge test `test_okfreq_purge.py::test_an_empty_scopes_key_is_refused_without_a_traceback` PASSED in the gate log; `purge --scope export` output as on the base.
- With `scopes:` and `scopes: null`, `validate`, `lint`, `trace`, `status`, `index`, `search`, `graph`, `update-coverage`, `generate-report` (all HTML outputs), `new swrs`, `archive`, `supersede`: no traceback, same exit code as the base.

C7 met, at 083969f. `c7.py` with `hold_copies.py` (log `work/verifier/c7.log`): removal fails each time, two ways: a file kept open in the copies folder (real Windows refusal), and `_discard` raising `PermissionError`. For `move` and `purge`, both ways:
- success: exit 0, report identical to a run without hold, stderr is exactly `Warning: the folder of copies could not be removed: <v>\c7t\okfreq-<move|purge>-...`
- rolled back (injected `disk is full` at a write step): exit 1, stderr that warning then `Error: disk is full` / `Nothing was changed.`, project byte-identical, no traceback.
Base, held file: same results, folder left, nothing said.
Linux: CI run 52201838011, job `preflight (3.12)` (merge of 083969f into 6b640df), log `work/ci-52201838011-preflight312.log`: `PASSED tests/test_okfreq_move.py::test_a_closed_folder_of_copies_is_removed_without_a_warning`, `PASSED tests/test_okfreq_purge.py::test_a_closed_folder_of_copies_is_removed`; `3103 passed, 90 skipped`.

C8 met, at 083969f. `c89.py`, `config-merge` and `import`: wrong `wording` rule, wrong `wording` level (destination without the key), wrong `missing_markers`: exit 1, one line `Error: <v>\src.yml: <loader message>`, stdout empty, `config.yml` byte-identical. Base: exit 0, file written, next `validate` refuses it.
With the destination's own `wording` block, the wrong level is not copied: `conflict: wording.one_shall.level`, exit 0, as section 5 asks.

C9 met, at 083969f. `c89.py`, both commands, head against base: wording block naming a destination tier only, wrong value conflicting with a destination value (`wording` level, `missing_markers`), unknown keys, valid `missing_markers` and `wording` values: same exit code 0, stdout, stderr and `config.yml` bytes.

C10 met, at 083969f. Read in `git diff origin/main...HEAD -- docs skills`, each line also seen in the runs above:
- `okfreq-cli.md`: section "A folder without `config.yml`" (line, commands, exit 1), warning by code, `config.yml has: none`, `scope` prints `{}`, the copies warning under "When a move fails" and "When a purge fails".
- `okfreq-configuration.md`: "Merging configuration": checks before the write, example `Error:` line, conflict case.
- `skills/okfreq/references/operations.md`: the same facts for an agent.

C11 met, at 083969f. Gate `work/gates/20261228-025837.log`, first line `gate CR-135 branch chantier/batch-04/cr-135-okfreq-no-traceback-and-no-error-counted head 083969f99fc4fe3d604b6a9e99497f30cf5ade1c`: `3173 passed, 20 skipped`, `result: pass`. `git diff origin/main...HEAD -- tests` removes two lines only, the patch target of one purge test (`purge_module` to `move_module`): no expected text changes. The PR says so.

C12 met, at 083969f. Linux: `gh pr checks 120`: `preflight (3.12)` pass, `preflight (3.13)` pass (each runs `just preflight`), `cross-platform (windows-latest)` pass; `macos` fail, job cancelled, no runner (not the CR, non-blocking). Windows: the gate above (`just preflight`, `lint requirements --check`: `0 indexes would change`, `0 requirement OKF projections would change`); worktree clean after it.
Links: `okfreq trace . --json` finds `@tests_req` for 005#S8, 006#S3, 022#S4, 022#S5, 025#S4; `@implements_req` for 005, 006, 022, 025 is in `core.py`, `cli.py`, `move.py`. The diffs of the generated fields match (`cli.py` on 005, `move.py` on 025, `test_okfreq_cli.py` on 006 and 022). `requirements/tiers/log.md` has its entry.

## Notes, no effect on the verdict

- `docs/source/explanation/project-feature-coverage.md`, row "Requirements moved to another scope": the change dropped a word: "the bytes of sources each failure point" was "the bytes of sources and each failure point".
- PR description (not judged by a full pass): the body posted on PR 120 equals `work/pr-body.md`; its claims match the diff and the proofs above; no wording change proposed.
