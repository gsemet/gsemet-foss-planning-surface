# CR-559 diagnosis (head d872373)

## Verdict

(a), a test race. The user's lock never landed on group 3. (b), the product unlock removing it, is excluded.
The late webview focus is inferred (elimination plus VS Code source); no run observed it directly.

## Reproduction

Not reproduced: 60/60 stress rounds green at d872373 (VS Code 1.149.0; the red run 45853781390 used 1.148.0).
Further runs were still queued when read (`gh run list`). The interleaving can be forced (see "Forced proof", not run).

## Cause

1. VS Code reports a webview's focus by polling every 250 ms (`contrib/webview/browser/pre/index.html`, `trackFocus`)
   and posting `did-focus` as an async message. The workbench turns it into "activate this webview's group"
   (`did-focus` -> `handleFocusChange` -> `WebviewEditor.onDidFocus` -> group `onDidFocus` -> `doSetGroupActive`),
   with no DOM focus change in the main window.
2. In the failing run the preview webview held focus from -1423 to -1341 ms, just before the test showed the user's
   file (-1340 ms) and sent `focusThirdEditorGroup`, then `lockEditorGroup`.
3. `focusXEditorGroup` activates its group synchronously (`focus(){...,this._onDidFocus.fire()}`), and
   `lockEditorGroup` with no argument locks `activeGroup` at the time it runs.
4. A `did-focus` arriving between the two re-activates group 2: the lock lands on the preview's group (already
   locked, no-op). Group 3 is never locked.
5. Closing the preview then removes group 2 and activates the next most recent group (the user's, now column 2),
   with no main-window focus event. Quick Open from that unlocked group opens in column 2: `2 !== 1`.

This needs a poll tick near the 82 ms window and a delivery after `focusThirdEditorGroup`: rare, as observed.

## Why the product unlock is excluded

- VS Code removes a group when its last editor closes, locked or not, unless it is the only group
  (`doCloseActiveEditor` -> `removeGroup`; the only guard is `count!==1`). So in case (f) no empty group is left,
  `groupsToUnlock` (known, open, empty, no panel) selects nothing, and no focus or unlock command runs.
  This corrects the investigation: the preview group does not wait for the product unlock in order to close.
- Timing: from the last editor focus (-1340 ms) to Quick Open (-607 ms) is 733 ms, of which the test's 12 x 50 ms
  loop takes at least 600. The extension host therefore saw two groups within about 130 ms of everything before the
  loop, less than the unlock's fixed 150 ms wait. It could not have read a stale three-group view.
- The unlock of the earlier case had settled (`closeAllEditors` waits for it).

No passing-run focus trace exists to compare with (passing runs print none); the comparison above is against the
test's own minimum timings. The product's `lockNewPanelGroup` is not the cause: whether the preview group was
locked does not change the outcome, and no path from it leaves the user's group unlocked after a lock on group 3.

## Place to fix: the test only

`test/integration/realInput/previewWindow.ts`, case (f). No product change, no SwRS change (LIFE-151 S5 does not
order the user's lock after the preview's opening).

Recommended: set the user's lock while no webview exists, so nothing can re-activate another group.

1. `closeAllEditors()`; show `smoke.md` in column 1 and `fourth-t39.md` in column 2.
2. `focusSecondEditorGroup`, `lockEditorGroup`. Readiness state: wait until the page shows exactly one
   `.editor-group-container.locked`, and it is group 2 (its `aria-label`).
3. Show `smoke.md` in column 1, `openSidePreview`, `waitForRender`. VS Code's side-group rule creates a NEW group
   when the right neighbour is locked (`(!h||isLocked(h)||...)&&(h=p.addGroup(u,c))`), so the layout is the same as
   today: source 1, preview 2, user's group 3. Assert it (3 groups, panel column 2, fourth in column 3, 2 locked).
4. Close the preview and keep the rest as is. The preview is then active at close, so activation goes to another
   group; the "did not move into the locked group" loop and the Quick Open from column 2 still apply.

Keep the CR 559 dump. `previewGroupUnlocksSettledForTests()` after the close is harmless consistency, not the fix.

Not recommended: waiting for `activeTabGroup === 3` between focus and lock. It is already true when the focus command
returns, and a `did-focus` still in flight can arrive after the check. No extension or page state says that the
webview has no pending `did-focus` (its poll state is private), so this order cannot be made safe by waiting.

## Forced proof (red before, green after)

- Red, deterministic: temporarily insert `await vscode.commands.executeCommand("workbench.action.focusSecondEditorGroup")`
  between the two commands (the same effect as the late `did-focus`: group 2 active). At d872373 expect the post-lock
  assertion "the user's group is the active group when the lock command ran"; with the old test, the exact `2 !== 1`.
- Green: the injection simulates the interleaving, and the recommended order removes the window it needs, so there is
  no like-for-like green run with the injection. Green is the reordered case passing, plus 60 stress rounds.
- A real late `did-focus` cannot be triggered from the test. Neither run was made here (needs a push and CI).

## Side note (not this CR)

Comments saying VS Code keeps an empty locked group hold only for the last group.

## Checks

`just check` at d872373: passed (all 15 steps), worktree clean afterwards. `just preflight` not run.
Excerpts: `evidence/root-cause-excerpts.md`. Commands: `work/debugger/probes.md`.
