# CR-604 verification

Current judgment: section 11, at the `Head:` below. The `Base:` line and sections 1 to 10 are history at the SHAs they name.

Head: 39568d209de53500e5ce1b81d7e54c0fad81e0bf
Base: origin/main 912219faa1b1d3f202347547d788a0c6d45a7c0e. PR #617 `headRefOid` = Head.
All runs: Windows 11, from the worktree root. `T` = `skills/chantier/scripts/cli/tests/test_board_griller.py`,
`S` = `skills/chantier/scripts/cli/tests/griller_standin.py`.
`moved` = `uv run --locked --group dev pytest T -k moved -q`.

## 1. Evidence 1: with the temporary sleep, fails before, passes after (508a751) - PASS

Probe: `git diff S` showed one added line, `time.sleep(1.0)  # PROBE`, between `move_item(...)`
and `folder.mkdir()`.

Before (`git show origin/main:T > T`; status ` M S`, ` M T`), `moved` 5 times, each:

```
>       assert (w.tmp / "confirm").is_file()  # the old path was made again before the cleanup
E       AssertionError: assert False
1 failed, 24 deselected in 1.87s   (then 1.91s, 2.12s, 2.04s, 2.09s)
```

After (`git checkout -- T`; status ` M S` only): see claim 2.

## 2. Evidence 2: repeated with the sleep, and run time without it (508a751) - PASS

With the sleep, head's test file, `moved` 20 times in a row: `passed=20 failed=0`. Each run
`1 passed, 24 deselected`; wall times 2.57s to 45.31s (runs 8 to 16 were slow, 7 to 45 s; the
cause was not looked into, and the case passed in each).

Without the sleep, `moved --durations=0`, 7 runs each, `call` times:

- head test file: 2.41 (first run) 1.18 1.00 1.10 1.01 0.98 1.06 s, median 1.06, all passed
- origin/main test file: 0.99 1.00 1.13 0.98 1.01 0.99 1.04 s, median 1.00, all passed

Difference of medians 0.06 s (limit 0.5 s).

## 3. Worktree restored (508a751) - PASS

`git checkout -- S`, then `git status --porcelain --untracked-files=all`: empty; `git diff HEAD --stat`:
empty; `git rev-parse HEAD`: 508a751f17884492474d59189fb65dfeede16a33. Same after the gate of claim 5.

## 4. What changes: one test, no product code, assertions unchanged (508a751) - PASS

`git diff --stat origin/main...HEAD`: `T | 7 +++++--` (1 file, 5 insertions, 2 deletions).
`git diff origin/main...HEAD`: imports `griller_files`; the moved case takes `monkeypatch` and wraps
`has_moved` as `confirm.is_file() and real(*a)`; no assertion line changed; no sleep, retry or
`MOVE_CHECK_S` change. The engine calls it as `files.has_moved` (`board/griller.py:344`,
`griller_files as files`), so the patch reaches it, and the real function judges once `confirm`
exists. `S` unchanged; its `[move]` docstring is still true of `_move`.

Rebase: `git range-diff 511b6e37..055f2778 912219fa..508a751f` gives `055f2778 = 508a751f`.

## 5. Evidence 3: fast gate and CI (508a751)

`just check-changed origin/main`, exit 0 - PASS:

```
All checks passed!            (ruff; format: 897 files already formatted)
Success: no issues found in 636 source files
base origin/main: 21 of 222 test files selected
257 passed in 22.80s
release-notes: docs/release-notes/2026-12-10-v0.17.0/release-notes.md ok
```

The PR's `just check` jobs are CI's, judged by the Driver. `gh pr checks 617` at 2026-12-10T12:35:50Z:
`just eval-dry-run (ubuntu-latest)` pass; pending: `just check` ubuntu, macos 1/2 and 2/2, windows
1/2 and 2/2; `just eval-dry-run (windows-latest)`; `just scenario (ubuntu-latest)`. Not proved here.

## 6. PR #617 description (508a751) - PASS

- CI failure: `gh api repos/gsemet/chantier/actions/jobs/147812904285` gives run 48160927054,
  attempt 1, `just check (windows-latest)`, failure. Its log: `assert (w.tmp / "confirm").is_file()`,
  `AssertionError: assert False`, `FAILED ...::test_a_folder_moved_by_another_session_...`,
  `1 failed, 3864 passed, 39 skipped`.
- Passed on re-run: `.../runs/48160927054/attempts/2/jobs` gives `just check (windows-latest) success 2`.
- Cause (engine stops the stand-in before `confirm`): reproduced by claim 1 with the added delay;
  the description says no local run reproduced it without one.
- Deliverables, Blast radius, Changes: claim 4. Nothing delivered is unmentioned.
- Human decisions: flaky-griller-Q1 in the specification's grill table. No `issue:` line in the CR.
- Known gaps, local scenario: `work/gates/20261210-123131.log` (head 055f277): `FAIL surface-board
  400/401`, `FAIL parallel 324/325`; Driver's note: not completed, 30 min limit.
  "does not run the unit tests": no pytest call in `scenario/run_scenario.py` (grep: comments only);
  the gate runs `uv run --locked python scenario/run_scenario.py`.
- Test plan: new/changed tests: claims 1 and 2. Local gates: claim 5 and `work/coder/r1.md`. Evidence:
  `evidence/race-before-after.txt`. Review: `log CR-604`, "r1 approved at 511b6e3..., committed as
  055f277", then the rebase note 055f277 -> 508a751. Verified and CI green: unchecked.
- No image, nothing visible changed (a unit test): no screenshot owed.

Wording: Test plan: "Local gates at `508a751` (carried from `055f277`)" -> "Local gates at `508a751` (carried from `055f277`: rebased onto main, same patch)"
Wording: Test plan: "after at `508a751` (carried from `055f277`)" -> "after at `508a751` (carried from `055f277`: rebased onto main, same patch)"
Wording: Test plan: "approved at `508a751` (carried from `055f277`)" -> "approved at `508a751` (carried from `055f277`: rebased onto main, same patch)"

## Notes, outside the verdict

- The long gate is not proved here (not run, as ordered): CI's `just scenario` was pending, and the
  local Windows run at 055f277 did not complete and had two failed checks, names not captured. If
  CR-604 owes the local Windows run as the top of the stack, no pass at this head exists.

VERIFIED

## 7. Description pass on the posted PR #617 body (508a751) - PASS

Short pass on the posted description alone, no test run. Supersedes section 6 and the notes above
where they differ. `gh pr view 617`: `headRefOid` 508a751f17884492474d59189fb65dfeede16a33,
updated 2026-12-10T12:55:51Z; `git rev-parse HEAD` in the worktree is the same, `git status --short`
empty.

- Renders: `gh api repos/gsemet/chantier/pulls/617` (html): sections, the fold, six checked boxes;
  no image.
- Diff: `git diff --stat origin/main...HEAD` is `test_board_griller.py | 7 +++++--` (1 file), as
  Deliverables, Blast radius and Changes say. Grade 1 fits (`pr-template.md`).
- Summary, Human decisions, Known gaps: carried from 508a751 section 6: same head, same text and
  sources (CI run log, `02-answers.md`, gate log). No `STALE` mark.
- Local gates box: section 5 above ran `just check-changed origin/main` at 508a751 (257 passed);
  `git range-diff 511b6e37..055f2778 912219fa..508a751f` gives `055f2778 = 508a751f`. The local
  scenario is stated as not ended, not as passed.
- Test plan and Evidence boxes: sections 1 and 2; `evidence/race-before-after.txt`.
- Review box: `log CR-604`: "r1 approved at 511b6e3..., committed as 055f2778...", then "rebased
  clean onto origin/main, 055f277 -> 508a751".
- Verified box: `log CR-604`: `verdict result=VERIFIED head=508a751f...`.
- CI box: `gh pr checks 617`: 8 of 8 pass (`just check` ubuntu, macos 1/2 and 2/2, windows 1/2 and
  2/2; `eval-dry-run` ubuntu and windows; `scenario` ubuntu), run 48545421909.
- The three `Wording:` lines of section 6 are applied in the posted body.

VERIFIED

## 8. Description pass after the Known gaps edit (508a751) - PASS

Short pass on the posted description alone, no test or probe run.

- Head: `gh pr view 617 --json headRefOid,state,baseRefName`: 508a751f17884492474d59189fb65dfeede16a33,
  OPEN, main; `git rev-parse HEAD` in the worktree the same, `git status --porcelain` empty.
- Only change since section 7: `userContentEdits` of PR 617, edit 2026-12-10T12:55:51Z diffed with
  13:09:39Z: one line, the Known gaps bullet, "not diagnosed" -> "both read as timing races under load
  that this change cannot cause". The rest is carried from 508a751 section 7: same head, same text.
- "timing races under load": `work/debugger/diagnosis.md` and `evidence/long-gate-flakes.txt`.
  `parallel`: lease held 3 s, `next` read it as expired; `surface-board`: watcher's forge check told
  two merges before the record held them. Worded as a reading ("read as"): the diagnosis reproduces
  the mechanisms (its probe), not the load; its output was not re-run here.
- "that this change cannot cause": `git diff --stat origin/main...HEAD`:
  `test_board_griller.py | 7 +++++--` (1 file); `git grep -nE "test_board_griller|pytest" HEAD --
  scenario/run_scenario.py`: comment lines only, so the scenario neither runs nor imports the file.
- Check names and counts: `work/gates/20261210-123131.log` (head 055f277): `FAIL surface-board
  (github): 400/401`, `FAIL parallel (github): 324/325`.
- CI box: `gh pr checks 617`: 8 of 8 pass, run 48545421909.

VERIFIED

## 9. Description pass at 811bcb6, after the rebase onto CR-601's branch - PASS

Head: 811bcb69beb5e28c31ff913efde428cd100e7f6a (the `Head:` line at the top). Short pass on the posted
description alone, no test or probe run. Claims 1 to 5 above are carried from 508a751: clean rebase,
same patch; claims 6 to 8 are superseded where they differ.

- Head: `gh pr view 617`: `headRefOid` 811bcb69beb5e28c31ff913efde428cd100e7f6a, OPEN, draft, base
  `chantier/batch-35/cr-601-listen-to-the-owner-s-chantier-comments-`; `git rev-parse HEAD` the same,
  `git status --porcelain --untracked-files=all` empty. `HEAD^` = 6f71e7550a9b582cfd7acaa0f0773e4e8969d0f8.
- Same patch: `git range-diff 912219fa..508a751f 6f71e755..811bcb69` gives `508a751f = 811bcb69`;
  `git patch-id --stable` is c33de6b6 for `511b6e37..055f2778`, 508a751f and 811bcb69. `log CR-604`:
  `carry head=811bcb6... base=6f71e75... verdict_from=508a751...`.
- Base move: `git diff --name-only 912219fa 6f71e755` over the test, the stand-in, `board/` and
  `scenario/run_scenario.py`: empty. It does change `hub/journal.py` and `hub/schemas.py`, which the
  test's `board@1` line goes through; the PR's `just check` jobs pass at 811bcb6 (below).
- Diff: `git show 811bcb69` is the one test file, as Deliverables, Blast radius and Changes say.
- Body: `userContentEdits` of PR 617, the 13:27:18Z version against the one claim 8 judged
  (13:09:39Z): only the Test plan's SHAs and carry reasons changed. Other sections carried from
  508a751: same text, same sources.
- Local gates, Evidence and Review boxes at `811bcb6` carried from `055f277`: same patch-id (above);
  `work/coder/r1.md` (257 passed, 21 of 222), `evidence/race-before-after.txt`; `log CR-604`: "r1
  approved at 511b6e3..., committed as 055f2778...".
- Verified box, "carried from `508a751`": `verdict result=VERIFIED head=508a751f...` and the `carry`
  event above.
- CI box: `gh pr checks 617` at 811bcb6: 8 of 8 pass (`just check` ubuntu, macos 1/2 and 2/2, windows
  1/2 and 2/2; `eval-dry-run` ubuntu and windows; `scenario` ubuntu), run 48553465909.
- Known gaps: no later local scenario run ended: `work/gates/20261210-135754.log` (508a751) holds
  only "waiting for the long gate of CR-601".

## Note at 811bcb6, outside the description

- The base branch moved after this head was pushed: `git ls-remote` gives CR-601's branch at
  ba5a57abdfea2586d1b964a36643a00b62a3e5cf, not 6f71e75. The forge therefore shows PR 617 with 2
  commits and 50 files (`gh pr view 617 --json changedFiles`: 50), CR-601's old commit 6f71e75
  included. `git range-diff 912219fa..6f71e755 912219fa..origin/<base>` gives `6f71e755 = ba5a57ab`
  (plus two commits of main), so CR-601's patch is unchanged; the description states CR-604's own
  diff, which is right. PR 617 needs the restack onto ba5a57a before it leaves draft.

VERIFIED

## 10. Judgment at 062c88f, after the second restack onto CR-601's branch - PASS

Head: 062c88f307605fcd90a74f2e615b10ab54d45aef (`git rev-parse HEAD`; `gh pr view 617` `headRefOid` the
same; `git status --porcelain --untracked-files=all` empty before and after the runs). `HEAD^` =
ba5a57abdfea2586d1b964a36643a00b62a3e5cf. `T` as above.

- Same patch (claims 1 to 5, carried from 508a751: clean rebases, same patch): `git range-diff
  6f71e755..811bcb69 ba5a57ab..062c88f3` gives `811bcb69 = 062c88f3`; `git patch-id --stable` is
  c33de6b6 for both; `git diff --stat ba5a57ab..HEAD`: `T | 7 +++++--`, 1 file.
- Test file at this head: `uv run --locked --group dev pytest T -q`. First run: `1 failed, 24 passed
  in 99.04s`, the failure being `test_a_stop_and_the_time_limit_end_the_tree_and_keep_what_was_written
  [limit]`: `FileNotFoundError: ... test_a_stop_and_the_time_limit1\\pids`. Then `-k time_limit` 5
  times: `2 passed, 23 deselected` each; whole file again: `25 passed in 22.70s`. Not the CR's: `git
  diff HEAD^ HEAD -- T` touches the import line and the moved case only. That case sets
  `TURN_LIMIT_S` to 1.5 s, so on a slow first run the limit can end the stand-in before it writes
  `pids`: another timing flake, out of this CR's scope by the specification.
- Moved-folder case: passed in both whole-file runs; `-k moved --durations=0` 6 more times: `1 passed`
  each, `call` 4.37 s (right after the 99 s run) then 2.10 2.02 2.06 2.05 2.15 s. The before and
  after timing is claim 2's, carried; these are not a comparison with the old file.
- PR diff against its base: `git diff --stat origin/<CR-601's branch> HEAD`: `T | 7 +++++--`, 1 file.
  The base tip is now 01684639160245711f54512665cb659becc26dfd (`git ls-remote`), a rewrite of
  ba5a57a with the same tree (`git rev-parse ba5a57ab^{tree} <base>^{tree}`: both 12353546). The
  forge compares from the merge base 912219fa, so PR 617 shows 4 commits and 62 files (`gh pr view
  617 --json changedFiles`: 62; draft, MERGEABLE). It shows the one file only once restacked onto
  0168463. The content under the CR's commit is the same; this is the stack's state, not the patch.
- Description (posted, `gh pr view 617 --json body`): `userContentEdits`, 13:27:18Z against
  13:29:22Z: only the Test plan's SHAs (811bcb6 -> 062c88f) and the CI box, now unchecked. Local
  gates, Evidence, Review and Verified boxes: carried by the same patch (above); `work/coder/r1.md`
  (257 passed, 21 of 222), `evidence/race-before-after.txt`, `log CR-604` ("r1 approved at
  511b6e3..."). Deliverables, Blast radius, Changes: the one test file. Known gaps: no local scenario
  run ended since (`work/gates/` holds the same two logs); `git grep -nE "test_board_griller|pytest"
  HEAD -- scenario/run_scenario.py`: comment lines only.
- CI, not mine to judge, cited at 062c88f (`gh pr checks 617`, run 48556836226, still running): pass:
  `just check (ubuntu-latest)`, `eval-dry-run` ubuntu and windows, `scenario (ubuntu-latest)`;
  pending: `just check` macos 1/2 and 2/2, windows 2/2; fail: `just check (windows-latest, 1/2)`, job
  149188258579. That red is not the CR's: it failed in `Run extractions/setup-just@v3` with
  `Unexpected HTTP response: 504` (three tries), `Run just check` and the test step skipped (`gh api
  .../jobs/149188258579` and its log). It needs a re-run: the specification's evidence 3 (the PR's
  `just check` jobs on the three systems) is not yet shown at this head.

VERIFIED

## 11. Description pass at 39568d2, after the rebase onto CR-601's head 0168463 - PASS

Head: 39568d209de53500e5ce1b81d7e54c0fad81e0bf (the `Head:` line at the top). Short pass on the posted
description alone, no test or probe run.

- Head: `git rev-parse HEAD` in the worktree, `git ls-remote` of the CR's branch and `ship`'s record
  agree; `git status --porcelain --untracked-files=all` empty. `HEAD^` =
  01684639160245711f54512665cb659becc26dfd, the tip of CR-601's branch (`git ls-remote`).
- Same patch (claims 1 to 5, carried from 508a751: clean rebases, same patch): `git range-diff
  ba5a57ab..062c88f3 01684639..39568d20` gives `062c88f3 = 39568d20`; `git patch-id --stable` is
  c33de6b6 for 062c88f's, 39568d2's and `511b6e37..055f2778`'s diff.
- Base move: `git rev-parse "ba5a57ab^{tree}" "01684639^{tree}"` are equal (12353546), and so are
  062c88f's and 39568d2's trees (04c496f2): the head's content is the one section 10 judged and ran.
- Diff: `git diff --stat 01684639 HEAD`: `test_board_griller.py | 7 +++++--` (1 file), as Deliverables,
  Blast radius and Changes say. `gh pr view 617`: 1 commit, 1 changed file, MERGEABLE (section 10's
  62-file state is gone).
- Body: `userContentEdits` of PR 617, 13:29:22Z (the version section 10 judged) against 14:18:05Z: only
  the Test plan's SHAs (062c88f -> 39568d2), the Verified box's carry ("from `062c88f`") and the CI box,
  now checked. The other sections are carried from 062c88f: same text, same sources.
- Renders: `body_html`: nine headings, one fold, 6 of 6 boxes checked, no image, no `STALE`.
- Local gates, Evidence and Review boxes: carried by the same patch (above); `work/coder/r1.md`,
  `evidence/race-before-after.txt`, `log CR-604` ("r1 approved at 511b6e3...").
- Verified box, "carried from `062c88f`": `log CR-604`: `verdict result=VERIFIED head=062c88f...` and
  `carry head=39568d2... verdict_from=062c88f...`.
- CI box: `gh pr checks 617`: 8 of 8 pass (`just check` ubuntu, macos 1/2 and 2/2, windows 1/2 and 2/2;
  `eval-dry-run` ubuntu and windows; `scenario` ubuntu), run 48561672051, whose `head_sha` is 39568d2
  and conclusion success. The specification's evidence 3 (`just check` jobs on the three systems) is
  shown at this head; section 10's red windows 1/2 job (a 504 installing `just`) is superseded.
- Known gaps: no later local scenario run ended (`work/gates/` holds the same two logs).

VERIFIED
