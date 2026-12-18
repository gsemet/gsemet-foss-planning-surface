# CR-640 investigation

Paths: CLI = `skills/chantier/scripts/cli/src/chantier/`, cards = `skills/chantier/references/`.

## Entry points (what exists, where)

- Carry test: `commands/crs.py` `carry_check` -> `_changed` -> `_patch_pairs`/`_patch_ids` (exact `git patch-id --verbatim`). `what` is "pass" (long gate) or "verdict". The ONE switch point for section 1: branch on `what == "verdict"` in `carry_check`/`_changed` (verdict: `-U0` patch-id + place test; gate: unchanged). Callers all go through `commands/carry.py:carry_reason`: `ship_carry` (ship), `commands/driver_checks.py:_carry_why` (handback ready, `_gate_missing`, `_verdict_missing`), `status/advice.py` and `judge`/`next` read `carry_at` events, so they follow with no second test.
- `ship` = `commands/delivery.py:ship`; records `ship` event (pr, base NAME, head) then a `carry` event via `ship_carry` (`commands/carry.py`). `ship_carry` only carries a pass that already has a verdict/gate (`j is None -> continue`): the "no verdict yet" case (inspector owed or not) has NO code today; add it there (new line "no new inspector is owed" / `off:` naming first commit, from the recorded move state).
- Recorded state: `phase` command `commands/driver_notes.py:phase` -> `_record_phase` logs `phase` event (no head/base). Add `head`+`base` SHAs there when `args.phase == "rebase"` and worktree clean (`git status --porcelain` via `crs.dirty_files`); base from `carry.head_base(repo, d, c, wt, head)`. `ship` event must also log the base SHA (today `base` key = PR base NAME, `found["base"]`; do not reuse the key: add `base_sha`, since `carry`/`verdict` events use `base` as SHA and `judged_*` read `e.base`). Careful: `_record_phase` is shared by `record_own_phase`; add keys only in `phase()` rebase path (extend `_record_phase` with optional kwargs).
- Event schema is open (`core/records.py:EventRecord` extra keys); `tests/test_event_types.py` may pin kinds/keys: check.
- Brief: `commands/brief.py:brief` -> `_facts` -> `_cr_roles` (worker branch: `unit_facts` + `role_contract_lines` + `writes`). Delta block, the pass option, the description-copy and inspector-copy saves go in the worker branch (roles inspector, verifier). New args: parser in `commands/registry.py` (near `--offered`, line ~218): add `--pass normal|matrix|description|image` (name free) and, for the images pass, image paths. `brief()` is documented as "records nothing": it now writes the saved diff copy and description copy under `<work>/scratch/` (never published) -> update docstring + AGENTS.md bullet on `brief` (spec asks). `Repo.find(readonly=True)` in `brief`: files written are in the work folder, not the store/git; check `readonly` does not block writing `work/scratch` (the CLI already writes briefs under git dir via `write_file`).
- Inspector's saved diff: worktree vs base incl. untracked, NO git write: use `git diff <base>` plus untracked via `git ls-files -o --exclude-standard` and `git diff --no-index /dev/null <f>` (read-only), or `git diff` against a temporary index (`GIT_INDEX_FILE` copy + `git add -N`/`add -A` in the temp index: writes blobs to the object store, spec says "no add" so prefer `--no-index`). Compare command for the brief: `diff -u old new` is not portable on Windows: prefer `git diff --no-index <old> <new>`.
- Verifier deltas: last `verify.md` / `matrix-r<n>.md` in the work folder (find by name+mtime), heads/bases from `verdict` events (`head`,`base` kept there) and `cr_events`. Rebase interdiff: `git range-diff <oldbase>..<oldhead> <newbase>..<newhead>`.
- Description copy: `brief verifier --pass description` copies `work/pr-body.md` to `work/scratch/pr-body.checked.md`; `ship` (`_stale_body_shas` neighbour in `delivery.py`) and `handback` (`commands/handback*.py`) compare, ignoring SHA marks (regex `carried from`, `at <sha7>`: reuse `_CARRIED_FROM`); log a `body-drift` event / note, no refusal. Count-line detector (commits/files/lines): new function next to `_stale_body_shas`, advice only.
- `verdict` (`delivery.py:verdict`): nothing to add (spec: no matching, no message). Brief states the checks that are not the verifier's own in the verifier's facts (`brief.py` worker branch or `own_contract`).

## Cards and docs (old rule leaves in the same edit; sizes now)

verifier.md 6136 B, inspector.md 3271 B, cr-path.md 10358 B, pr-audit.md 1170, review-step.md 1613 (record these as "before" in the PR; the PR must print them after).
- inspector.md line 14 (pr-body audit), line 27 (`pr-body.md:` item prefix) go; cr-path.md lines 19, 21, 22 (`body re-inspection`), 23, 49, 55-60 (closing bullet "any later edit" goes).
- Also listed by grep for `pr-body|re-inspection|patch.id`: references/cr-driver.md, pr-template.md, pruning-driver.md, topics/{ci-beside-gate*,ci-wait*,conflicts,handback-refused,lost-context,pr-extras,restart,retake-notes,retake,study-pr,verifier-before-after,verifier-delta-matrix}.md, topics.json (reading sizes/lines may be pinned), docs/gates.md, evals/SCORECARD.md (C7, J8), evals/quiz/cr-driver/J8-cr-driver-fix-required-body.json, scenario/README.md + run_scenario.py, evals/kit/dry_run.py, CONTRIBUTING.md, docs/use-cases.md. Not in the spec's list but hit: lost-context.md, restart.md, ci-wait*.md, ci-beside-gate*.md, cr-driver.md, pruning-driver.md, dry_run.py: read each, edit only where the old rule is stated.
- Tests pinning phrases: tests/test_cr_path.py, test_help_topics.py, test_handback_text.py, test_gate_carry.py (the exact-patch-id tests stay valid for the gate; add verdict cases there or in test_carry_ship.py/test_carry_restack.py), test_brief.py/test_brief_bytes.py (brief byte budget: new verifier facts may trip it: check).

## Smallest change

1. `carry_check`: verdict uses `-U0` id (`git log --reverse -p -U0 --no-merges` into `git patch-id --verbatim`) AND place check; gate untouched. Place test: per commit, hunks of `-U0` diff (old-start of each hunk) vs the shift from `git diff -U0 <oldbase> <newbase>` for that file; not clean if the file is renamed/rewritten at the spot (hunk ranges overlap) or position != old + shift.
2. record head+base at `phase rebase` and `ship`; `ship_carry` handles the no-verdict case using the latest record before the move.
3. brief: delta block + `--pass`; saved copies.
4. description once: card edits; copy + drift record; count-line advice.
5. verifier discipline text in `brief verifier` facts and verifier.md.
6. cards/docs/evals edits; byte count in PR.

## Risks

- `base` key collision: ship's event `base` is a branch name; `judged_*`/carry read `e.base` as SHA. Use a new key.
- Hunk-position shift calc is the hard part (renames, overlapping hunks, multiple files, commits stacked in order: later commits' positions depend on earlier ones). Fail closed (not clean) when unsure.
- `-U0` patch-id of a commit whose only change is context-sensitive is equal but wrong place: place test required (Q15), cases in spec table are the acceptance tests.
- Old git (<2.38 range-diff n/a; patch-id --verbatim needs 2.39): `_unproved` already covers it.
- `brief` writing files under `work/`: worker briefs are used by read-only sessions? `Repo.find(readonly=True)`; and a Verifier `--pass description` must not clobber the last `verify.md` (use separate names).
- Card text must go down (spec 5): count bytes; topics.json may record sizes (search for `"bytes"`).
- AGENTS.md edit: `brief` bullet. Docs-only PR rule irrelevant (CLI changes: long gate on Windows owed).
- Windows: `diff`, `/dev/null` not portable; use git plumbing.

## Questions for the user

None blocking. (Name of the brief option is mine to pick.)

## Evidence plan

Kind: CLI behaviour + card text, nothing visual (no screenshot). Before/after: the spec's test table as parametrized tests on real git repos (output of `pytest` of the new cases), `ship` output lines before/after for a context-only move on a throwaway repo (pasted command output), `brief inspector`/`brief verifier` output excerpts (delta block, checks-not-yours list), `wc -c` of verifier.md, inspector.md, cr-path.md before/after. Technique: tests in-process like test_carry_ship.py; scenario (`just scenario`, Windows local `chantier gate CR-640 scenario`). Not shown: the cost saving (needs the batch-end `real-foreman` eval, after merge) and the quality hold (next real batch's retro).
