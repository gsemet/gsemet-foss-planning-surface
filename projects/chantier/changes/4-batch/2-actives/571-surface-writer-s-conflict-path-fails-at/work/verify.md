# CR-571 verification

Head: 6aad16b9ce100fb58b15258f9cf1dd3020a4200b

Base (before): 96d1a29478ff488ab9c7098c277f5a8caa1e9621. Windows 11, git 2.56.0.windows.4, 2026-12-03. All git writes of the checks were in throwaway repositories and surfaces; the real surface was not a target; the CR worktree ends clean at the head. Evidence files are under `verifier/evidence/` (index: `before-after.md`).

## 1. The new and changed writer tests pass at the head and fail on the base: PROVED (6aad16b)

- Head: `uv run --locked --group dev pytest -q -p no:cacheprovider .../test_writer_unmerged.py .../test_writer_cycle.py` gives `24 passed in 42.50s`.
- Base source with the head's two test files (`chantier.__file__` checked inside the base worktree): `8 failed, 16 passed`.
  - `_before_merge`, `_before_rebase`, `_stash_pop`: each fails at `assert "<<<<<<<" not in r.git("show", f"main:{MARKED}", cwd=r.origin)`, so the markers reach the origin.
  - Also failing: the push-refused case (markers in the origin's history), the two journal-line cases, the failed-read case (`rebase-merge` left in place), the stash test in `test_writer_cycle.py`.
  - `base-writer-tests.txt`.
- Each later fix removed at the head, one at a time (`mutate.py`, `fix-taken-out.txt`): join widened, resumed told at the precondition's end, no `_commit` guard, unmerged counted as staged, no precondition. Each makes its test fail (exit 1).

## 2. Scenario case with a 6 s sleep forced in: PROVED (6aad16b)

Copies built by `work/scratch/one_case.py` from the file at the commit under test; the base copy ran with the base's CLI. `uv run --locked python <copy> --unit surface-board`.

- Base, sleep between the clone's push and the surface's write: `FAIL surface-board (github): 6/8 checks`; `writer: synced ... ['arrived@1']`; `CalledProcessError: ... 'rebase', '--continue'] returned non-zero exit status 128`.
- Head, sleeps after the surface's commit and after the clone's push: `ok surface-board (github): 9/9 checks`; 3 more runs 3 of 3 ok.
- `scenario-forced-sleep.txt`.

## 3. `surface_writer` alone, repeated at the head: PROVED (6aad16b)

Command: `uv run --locked python repeat.py head_plain.py <runs> <jobs> <label>` (each run: `<copy> --unit surface-board`; a failure is a non-zero exit or not 9/9).

- `seq: 20 runs, 1 at a time, 0 failed`
- `par6: 48 runs, 6 at a time, 0 failed`
- `scenario-repeats.txt`. Before, per the specification's study: 0 of 60 at 4e5c55ff (not re-run here). This count alone does not prove the fix; claims 1 and 2 do.

## 4. Scenario case failure branches and resumption check: PROVED (6aad16b)

`branches.py`, `scenario-failure-branches.txt`.

- `git rebase origin/main` made not to stop: failed check `the scripted git rebase origin/main stops on the conflict — exit 0: Current branch main is up to date.`, no `CalledProcessError`.
- `git add` left out: failed check `the scripted git rebase --continue completes — exit 1:` with an empty detail after the code, no `CalledProcessError`.
- Read in the diff: `pushurl` set and unset around the two sides; the resumption check asks `after == "conflict"`.
- Remark, not a failure: the `--continue` detail holds stderr only, as the specification says; in this forced case git wrote its reason to stdout, so the detail is empty.

## 5. Real flow, real board and writer, hand `git stash pop`: PROVED (6aad16b)

`hand.py <worktree> a|b setup|serve|seat|publish|unpublished`; `flow-publish.txt`, `flow-unpublished.txt`.

- Both: `writer state=blocked reason='unmerged'`; journal `['sync-blocked@1 reason=unmerged']`; after 8 s of cycles with a publishable file waiting and a new commit on the origin: `HEAD unmoved: True | origin/main ref unmoved (no fetch): True | origin main is the second clone's only: True`; `markers in the origin's whole history: False`.
- `seat`: `writer: blocked (unmerged): <path>; for the Chief of Staff: resolve each file, then git add it (a file the writer does not publish: then git restore --staged it); edits git set aside are in git stash list: tell the user where they are`.
- Published file, resolve then `git add`: `state=synced`; journal one blocked, one `sync-resumed@1 after=blocked`; `origin holds: 'resolved' | markers in history: False | pending file pushed | stash untouched: True`.
- Unpublished file, resolve, `git add`, `git restore --staged`: `state=synced` 6 s later (not `staged`); ` M outside.md`; `HEAD holds: 'by hand' | origin holds: 'by hand' | stash untouched: True`; journal one blocked, one resumed.
- Both boards stopped with `server.stop` (key not recorded): `200`, PID gone, `server` entry gone, port no longer answers (`flow-stop.txt`). The host's two background tasks completed with exit 0. Surfaces removed.

## 6. Other specified behaviour: PROVED (6aad16b)

`test_probe_edges.py`, `probe-edges.txt` (`5 passed`, then `3 passed`).

- Four unmerged files: the text names three, a non-ASCII name unquoted (`a \xe9 accent.md` in the ascii dump).
- Merge in progress with an unmerged file: `blocked git-busy`. Rebase in progress: `blocked not-a-branch` (detached HEAD, an earlier check unchanged by the diff). Neither becomes `unmerged`.
- Failed read in the preconditions: cycle 1 `pending`, cycle 2 `blocked git-error`, HEAD unmoved; the `git-error` way out now says to resolve and add.
- Stash conflict made by the writer itself (cycle by cycle, `probe-cycles.txt`): cycle 1 `blocked (git-error)`, then `blocked (unmerged)` with no second line.
- No new git command: `Git.unmerged` runs the same `diff --name-only --diff-filter=U`, now `-z` and raising on failure (diff). `docs/planning-modes.md` holds the specified sentence (diff).

## 7. PR #563 description, first pass: consistent (6aad16b)

Judged on the description as posted before the edit; its last two lines are superseded by claim 8.

`gh pr view 563 --json headRefOid` gives the head; `gh api ... pulls/563` body_html renders 9 headings, the table, the mermaid block, the fold and the task list. No image, no role name.

- Summary and the Before/After table: `probe-cycles.txt`. Base: cycle 1 `blocked git-error`; cycle 2 `pending` with `sync-resumed`; cycle 3 `synced`, `markers_on_origin=True`. Head: cycles 2 to 4 `blocked unmerged`, no markers, one line.
- How to leave: claim 5. Changes list and Deliverables: match `git diff origin/main...HEAD` (9 files); nothing delivered is unmentioned.
- New test file "because of the line limit": `wc -l` 330 + 224; CONTRIBUTING.md line 378, at most 400 lines.
- Test plan, tests fail on previous code: claim 1 (also on 96d1a294).
- Test plan, local gates at 6aad16b: `handoff CR-571` notes `just check: pass (3711 passed, 39 skipped)` and `just eval-dry-run: pass (34 of 34 cases)`. Cited, not re-run here.
- Test plan, review carried from 5b0b942: `git range-diff 4e5c55ff..5b0b9423 96d1a294..6aad16b9` shows both commits `=`.
- Known gaps: the restart bullet reproduced (`RESTART-A`: a second `sync-blocked`; `RESTART-B`: `synced` with no `sync-resumed`). The second bullet says itself it is not reproduced; not reproduced here either.
- The Evidence, Verified and CI boxes were unchecked.
- Remark, not a failure: the diagram's "rebase or merge in progress? -> git-busy" is true of a merge; a rebase in progress is reported `not-a-branch`, as on the base.

## 8. PR #563 description as edited and posted: consistent (6aad16b)

- `gh pr view 563 --json headRefOid,body,isDraft`: head `6aad16b9ce100fb58b15258f9cf1dd3020a4200b`, draft; the body equals `work/pr-body.md` (`diff` with CR stripped: one trailing blank line only). `git diff --stat origin/main...HEAD`: the same 9 files, 2 commits, `origin/main` still `96d1a29`.
- `gh api repos/gsemet/chantier/pulls/563` (full media type), body_html: 9 headings, both tables, the mermaid block, the fold, 6 checked task items. No image. A case-insensitive search of the body for role names, `STALE`, `UNVERIFIED` and user paths finds nothing (`grep exit 1`).
- New evidence table, row 1 (markers reach the remote / blocked, nothing published): claim 1, `base-writer-tests.txt` (the three cases fail with markers on the origin at 96d1a29) and `24 passed` at the head.
- Row 2 (`fatal: no rebase in progress` / passes): claim 2, `scenario-forced-sleep.txt`: base `rebase --continue` exit 128, head 9/9. That file does not hold git's text; the specification's study does, and in a throwaway repository on git 2.56.0.windows.4 `git rebase --continue` with no rebase printed `fatal: no rebase in progress`, `exit 128` (folder removed, worktree clean).
- Row 3 (0 of 60 / 0 of 68): after, claim 3, `scenario-repeats.txt` (20 + 48, 0 failed); before, the specification's study at 4e5c55ff, which the Test plan names as that SHA (not re-run).
- Remark, not a failure: row 3's label gives the mix of the after runs; the 60 runs before were 12 one at a time and 48 six at a time (specification). Both cells' counts are right.
- Diagram "blocked, as before": true of a merge (`git-busy`) and of a rebase in progress (`not-a-branch`), claim 6. This settles claim 7's remark.
- Test plan, tests and local gates: as claim 7. Evidence box: `verifier/evidence/before-after.md` names 96d1a29 and 6aad16b.
- Review box `approved at 6aad16b (carried from 5b0b942)`: `log CR-571` holds `r2 approved at 4e5c55ff..., committed as 5b0b9423...`; `git range-diff 4e5c55ff..5b0b9423 96d1a294..6aad16b9` gives `1: b6cbb71a = 1: 2c90b8ad` and `2: 5b0b9423 = 2: 6aad16b9`.
- Verified box: `log CR-571` holds `verdict result=VERIFIED head=6aad16b9...` (13:48:25Z).
- CI box: `gh pr checks 563` at this head: `just check` (ubuntu, macos, windows), `just eval-dry-run`, `just scenario (ubuntu-latest)` all `pass`.
- Known gaps: unchanged bullets (claim 7); `before-after.md` lists no pair left uncaptured, and no claim failed.

## Not judged here

- No `gate` run: this pass judges the description only. CI is cited in claim 8 for the description's box.

VERIFIED
