# CR-559 investigation (read only, at the worktree head)

## Verdict on where the race is

Not decidable from run 45853781390: its log (saved in `work/scratch/failed.log`, lines 1860-1934) holds only the page's
focus trace and the bare assertion `2 !== 1`. The failure message is the bare (f) assertion (the Quick Open file in column 2),
so no host-side data exists: no tab groups, no `previewGroupFocusMovesForTests`, no lock state. What the log does prove:
- the failing assertion is the last one of case (f) (line 608), not the 600 ms "focus did not move" loop (different message),
  so the active group was stable after the preview closed and the user's group was reached by `focusSecondEditorGroup`;
- the file went to the group Quick Open started from, so that group was NOT locked at that moment;
- the page trace (-2738 ms: `editor-group-container.active.locked.empty "Editor Group 1 (empty)"`) shows a locked empty
  group focused earlier: it matches the unlock of the "last-group" case, which the test does wait for; it does not show (f).
It does NOT show whether the user's lock was removed (product) or never set (test).

## What the code says (leads kept or dropped)

- Lead 4 dropped: `closeAllEditors` waits for `previewGroupUnlocksSettledForTests()` (harness.ts:821), so no earlier unlock runs at (f).
- Lead 1, the missing `settled()` wait, is real but weak as the cause: the preview's group is locked and empty, so it only
  closes when the product's own `unlockEditorGroup` runs; the test's `waitFor groupCount()===2` therefore already waits
  for that command. Left unwaited are only `waitForGroupsToClose` and the optional focus restore, and a restore would move
  the active group inside the 600 ms loop (a different message). So adding `settled()` alone does not explain `2 !== 1`.
- Lead 2 (product), the only way the product removes the user's lock: `unlockPreviewGroup` runs `focusXEditorGroup(group.viewColumn)`
  then `unlockEditorGroup` as two awaited commands, and `unlockEditorGroup` acts on whichever group is active when it runs.
  The selection (`groupsToUnlock`) is a state check (empty, no live panel, same TabGroup object), but the
  extension host's TabGroup view lags the workbench: the column read there may not be the group the focus command reaches.
  No sequence found by reading makes it land on the user's group in case (f) (group 3 is not empty, so it is never selected),
  so this stays a hypothesis; a cheap hardening is possible (re-read `activeTabGroup === group && tabs.length === 0` just before
  the unlock command, no timer), but only if the loop reproduces it.
- A test-side cause that fits the evidence better: `workbench.action.lockEditorGroup` locks the ACTIVE group, and (f) sends
  `focusThirdEditorGroup` then `lockEditorGroup` with no check that group 3 became active/locked. The preview webview
  takes focus on render (page trace: `window-blur iframe.webview.ready` at -1423 ms, editor focus at -1340 ms). If the lock
  command lands while the focus is still on the preview's group 2, it locks group 2 (already locked, no-op), group 3 is never locked,
  the product unlock then closes group 2, group 3 shifts to column 2, and Quick Open puts the file in column 2: exactly the failure.
  This is a test race (no readiness signal for "group 3 is active"); the wait for it must be a state, not a sleep.
- Lead 3 (`lockNewPanelGroup` lock landing on another group) is awaited before first render by `activation.ts:424`; it
  checks `panel.active && tabs.length === 1` then locks the active group (a gap between check and command exists, but (f)
  opens the user's group only after render). Keep as a low-probability lead; the diagnostics below test it.

## Smallest change (decided by the reproduction, in this order)

1. Diagnostics first (needed whatever the cause): at the case (f) assertion and its waits, build one message from
   `vscode.window.tabGroups.all` (viewColumn, isActive, tab labels), the active group, `previewGroupFocusMovesForTests(caseStart)`,
   and the locked state of each group read over CDP from the page (`.editor-group-container.locked`, `aria-label`): the lock state
   has no extension API, the page class is the only readout. Also assert right after `lockEditorGroup` that the active group is
   column 3 and that the page shows exactly two locked groups (preview and user's), so a lock that landed on the wrong group fails at
   the moment it is set, not three steps later.
2. Reproduce (stress loop, below) with the diagnostics, then fix where it points:
   - test: wait for `activeTabGroup.viewColumn === 3` (and for the locked class on that group) between the focus command and the lock; add
     `await previewGroupUnlocksSettledForTests()` after the middle preview closes (consistent with (d) and the last-group case, and it
     makes the 600 ms check run on a quiet host);
   - product (only if the moves/lock readout show the unlock acting on the user's group): `groupLock.ts` re-check before the unlock
     command, SwRS LIFE-151 verification notes, a unit test in `test/host-vscode/groupFocus.test.ts`.
   Never a retry, sleep or longer timeout.
3. Stress registration: key `preview-group-lock` (RI-T39) in `test/shared/stressPlan.ts` and the same key in `STRESS_SCENARIOS` of
   `test/integration/realInput/run.ts` mapped to `scenarioPreviewGroupLock` (the scenario takes `(page, evidence)`, as `table-grid-paste-header`
   does; run.ts:369 shows how the suite calls it), order identical (start check at run.ts:122), comment naming CR-559 and run 45853781390.
   Check the scenario is repeatable in one window: (a) is the canary against a leaked lock; its finally (focusSecond + unlock) is best effort.

## Risks

- Adding a key to `STRESS_SCENARIOS_BY_HOST.trusted` changes the default plan (21 -> 22) and the deadline margin test
  (`test/build/hangWatchdog.test.ts:324`, "a third of margin"); the on-demand list avoids it. Search the old count/names in
  `stressPlan` tests (`test/shared`, `test/build`) when adding a key.
- The page-class readout (`locked`) depends on VS Code's DOM; the trace of this very log shows it today (`active.locked.empty`).
- Local Windows cannot run the real window under `just preflight` (static stages only); the real-window proof is CI.

## Questions only the user can answer

None. Question 1 of the spec (grill): the intake is enough; the cause is evidence-driven.

## Recommendations on the spec's open questions

- Q2 stress placement: `STRESS_ON_DEMAND_SCENARIOS` (CR 453, 464, 512 precedent; the default plan sits at its margin; no change to
  `hangWatchdog` needed). The comment in `stressPlan.ts` gets a "CR 559: preview-group-lock (RI-T39) ..." line, proved by
  `-f stress_scenarios=preview-group-lock`.
- Q3 `stress_repeat`: 60 (guideline example). One scenario x 60 rounds is far under the 220 scenario-run guidance and the 24 min cap. Use
  a first dispatch of 60 on the BASE plus diagnostics (expect red at least once; if 60 is green on the base, raise to 100, the maximum,
  before concluding it is not reproducible by load), then 60 (or 100 if the base needed it) green on the fix.

## Evidence plan

Kind: fix of a flaky real-window test (possibly the product), no UI change: nothing to screenshot.
- Before: a CI stress dispatch on the branch with only the diagnostics commit (and the stress key), `gh workflow run ci.yml --repo
  gsemet/markdown-okf-schema-studio --ref <branch> -f heavy=true -f gallery=false -f stress_repeat=60 -f stress_scenarios=preview-group-lock`;
  its failing round's log (group dump, focus moves, locked classes) is the root-cause evidence; run id in the notes.
- After: the same dispatch on the fix, green, run id in the notes (log line `stress: 60 round(s) of preview-group-lock`).
- Product case only: the unit test for the lost-lock case, red on the base, green with the fix.
- Also: a heavy run of the branch (`-f heavy=true`), `integration` green; `just requirements-update` clean; `just preflight` (Windows: static
  and security stages).
- Cannot be shown: a local reproduction on Windows (no real-window gate here); a flake's absence, only 60 green rounds as probability evidence.
