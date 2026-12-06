# Fix the flaky user-lock case of the preview group lock real-input test

## Goal

A real-window test turned `main` CI red without any change to the code it tests: in
`scenarioPreviewGroupLock` (RI-T39, `test/integration/realInput/previewWindow.ts`), the case
"a user lock on a group to the right of the preview survives the preview closing" found the file
opened by Quick Open in view column 2 (the user's locked group) instead of column 1
(`AssertionError [ERR_ASSERTION]: the user's lock survived: Quick Open from the locked group opened
elsewhere`, `2 !== 1`, run 45853781390, commit 5f0746d, job `integration`, step `real-input`).

The user's goal: the test is green every time, because the race behind it is found and fixed where
it lives (the product or the test), and repetition proves it. If the product loses the user's group
lock, that is a user-visible bug (SwRS-MDOKFSTUDIO-LIFE-151, scenario S5 "User lock") and the
product is fixed in this CR (rule 12: "When the product itself misbehaves ..., fix the product").

## Grill status

This CR has no `01-intent.md` and no `02-answers.md`: it went to ready with its intake
(`intake/request.md`) only. This specification takes its decisions from the intake and from the
project's rules; it invents none. What they leave open is in "Questions for the Chief of Staff".

## Rules that drive the change

- `.agents/guidelines/ci.guidelines.md` rule 12 ("A flake is a bug, fixed at its cause and proved by
  repetition"), named by the intake: no retry, no longer timeout, no sleep or "poll until it works";
  root cause with evidence; a deterministic readiness signal the product reports; failure messages
  that carry diagnostics; proof with the stress mode.
- `.agents/guidelines/ci.guidelines.md` rule 9: no retry to hide flakiness.
- Requirements: `requirements/guidelines/requirements.guidelines.md` and
  `requirements/guidelines/project.guidelines.md` ("During a change"), since the scenario carries
  `@tests_req SwRS-MDOKFSTUDIO-LIFE-151#S1` / `#S2` and the product code carries
  `@implements_req SwRS-MDOKFSTUDIO-LIFE-151`.

## What is known (from the intake)

- Failed run: https://github.com/gsemet/markdown-okf-schema-studio/actions/runs/45853781390 (5f0746d,
  merge of PR 535), job `integration`, step `real-input` (380458 ms); `report` and `checks` failed
  after it; not re-run.
- The same tree passed the heavy run of the PR head 223a8c4 (run 45840378393); the previous `main`
  run passed (45838037906, e2b2235). `git diff --stat e2b2235 5f0746d`: 19 files, preview styles,
  unit and visual tests and fixtures, no extension-host or editor-group code.
- Two earlier failed `main` runs (45580228461, 45243684146) do not show this assertion.
- Not examined: whether the race is in the product (the lock lost or set late) or in the test.

## Code paths in play (read at 8d44f0bf, read-only)

These are leads for the root-cause step, not conclusions. Each one is kept or dropped on evidence.

1. The test case, `scenarioPreviewGroupLock`, block "(f)" (lines 584 to 618): opens `smoke.md` in
   column 1, a side preview in column 2 (its group is locked by the product), `fourth-t39.md` in
   column 3; runs `workbench.action.focusThirdEditorGroup` then `workbench.action.lockEditorGroup`
   (the user's lock); closes the preview tab; waits for no live preview, then for two groups; checks
   for 600 ms that the active group does not move; runs `workbench.action.focusSecondEditorGroup`
   and Quick Open (`quickOpen`), and expects `other-t39.md` in column 1. Unlike the earlier cases
   of the same scenario (lines 557 to 558 and 578 to 579), this case does not wait for
   `previewGroupUnlocksSettledForTests()` after the preview closes, so the product's unlock of the
   closed preview's group may still be running when the test focuses column 2 and opens Quick Open.
2. The product unlock, `unlockPreviewGroup` in `src/host-vscode/groupLock.ts` (started one tick
   after the panel goes away by `release`, called from `releaseGroupLock` in
   `src/session/previewManager.ts`): it waits for the preview tab to leave (up to 10 x 50 ms), then
   a fixed 150 ms ("keeps the focus command below from landing on a group that shifted into place",
   a time-based guard), selects the empty groups with `groupsToUnlock`
   (`src/host-vscode/groupFocus.ts`), then for each runs `focusGroupCommand(group.viewColumn, ...)`
   and `workbench.action.unlockEditorGroup` as two separate commands, then restores the focus. If
   the empty preview group closes, or the column shifts, between the selection and the focus
   command, the focus command lands on the user's group (which moved into column 2) and the unlock
   removes the user's lock. That would give exactly the observed state (file in column 2) and would
   be a product bug against LIFE-151 S5.
3. The lock of a new side preview, `lockNewPanelGroup` in `src/host-vscode/groupLock.ts`, awaited
   by `manager.lockNewGroup` in `src/host-vscode/activation.ts` before the first render: to check
   that the preview's lock cannot land on another group than the preview's.
4. `closeAllEditors` in `test/integration/realInput/harness.ts` waits for
   `previewGroupUnlocksSettledForTests()`, so no unlock of the earlier "last-group" case should be
   running when case (f) starts; to confirm from the logs.

## What changes

### Root cause, with evidence (first, before any fix)

- Collect the failing run's logs (`gh run view 45853781390 --repo gsemet/markdown-okf-schema-studio
  --log-failed`) and any other failing run of this assertion found on `main`; write down what they
  prove and what they do not.
- Trace each code path above that can produce "file in column 2 after the user locked it"; reproduce
  the race locally or with the CI stress loop (below) before fixing it.
- The CR's notes record the cause, the run ids and the trace; a theory a later failure contradicts
  is dropped, not patched.

### The fix, where the cause is

- Cause in the product (the user's lock removed, or a lock set on the wrong group): fix
  `src/host-vscode/groupLock.ts` (and `src/host-vscode/groupFocus.ts` if the selection is at fault)
  so the unlock can only act on the closed preview's own empty group, never on a group the user
  locked, without a time-based guard taking the place of a state check. Update
  SwRS-MDOKFSTUDIO-LIFE-151 (verification notes, and a scenario if the behaviour boundary changes),
  its markers, and add a unit test in `test/host-vscode/groupFocus.test.ts` or
  `test/host/lifeReq.requirements.test.ts` for the case that lost the lock when it can be reached
  without a real window.
- Cause in the test (it acts before a state the product reports): case (f) waits for that state,
  for example `previewGroupUnlocksSettledForTests()` after the preview group closed, before it
  focuses column 2 and opens Quick Open. Such a wait is only the fix when the root-cause step shows
  the product behaved right (the user's lock intact once the unlock settled); it must not hide a
  product bug of lead 2.
- Both, when the evidence shows both.
- Never: a retry of the case, a longer timeout, a sleep, or a loop around Quick Open.

### Diagnostics on failure

- The assertion at the Quick Open of case (f) (and the waits before it) say, on failure, what the
  host held: the tab groups with their view column, tabs and active flag, the active group, and the
  focus commands the unlock ran (`previewGroupFocusMovesForTests(since)` from
  `src/host-vscode/testHooks.ts`, since the case started), so the next failure explains itself.

### Proof by repetition

- Add RI-T39 to the stress plan: a key in `STRESS_SCENARIOS_BY_HOST.trusted` (or
  `STRESS_ON_DEMAND_SCENARIOS`, see the questions) in `test/shared/stressPlan.ts`, and the same key
  in the `STRESS_SCENARIOS` table of `test/integration/realInput/run.ts` mapped to
  `scenarioPreviewGroupLock`, in the same order (the table's start check asserts it), with a comment
  naming this CR and run 45853781390.
- The scenario must be repeatable in one window: each round starts from no open editor and no
  leftover lock (its canary (a) already fails a leaked lock), and leaves none behind.

### Requirements and records

- `just requirements-update` after the change; a dated entry in `requirements/tiers/log.md` if the
  SwRS changes.

## Out of scope

- Other flaky tests and the two earlier failed `main` runs (45580228461, 45243684146), which show
  other failures.
- Any change to the stress job's sharding, deadlines or the CI workflow, unless the questions
  below decide otherwise.
- New group-lock behaviour beyond what LIFE-151 already states.

## Evidence that proves it

- The CR's notes: the root cause with the run ids, the log lines and the code path, and why the
  other leads were dropped.
- A stress dispatch on the CR's branch narrowed to the new key, for example
  `gh workflow run ci.yml --repo gsemet/markdown-okf-schema-studio --ref <branch> -f heavy=true
  -f gallery=false -f stress_repeat=<N> -f stress_scenarios=<key>`, green, its run id in the notes
  (N: see the questions).
- When the cause is in the product: a run that reproduces the failure before the fix (the stress
  loop or a local loop on the base), red, and the same loop green with the fix; and the unit test
  for the lost-lock case, red on the base and green with the fix.
- A heavy run of the branch (`-f heavy=true`) with `integration` green, reading the test file at the
  head under test.
- `just requirements-update` clean, and `just preflight` green (on Windows, its static and security
  stages; CI runs the rest).

## Questions for the Chief of Staff

1. The CR has no `01-intent.md` and no `02-answers.md`. Is the intake enough as its grill, or should
   it be grilled before a batch takes it?
2. Stress plan placement: the default trusted plan (21 scenarios, at its deadline margin per the
   comments of `test/shared/stressPlan.ts` on CR 464 and CR 512) or `STRESS_ON_DEMAND_SCENARIOS`,
   proved by its own dispatch? A 22nd default scenario may need the deadline margin of
   `test/build/hangWatchdog.test.ts` revisited, which this specification puts out of scope.
3. How many rounds prove the fix (`stress_repeat`), for example 60 as in the guideline's example?
