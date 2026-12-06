## Summary

A real-window test turned CI red on `main` without any change to the code it checks: after the user
locks an editor group beside the preview and closes the preview, a file opened with Quick Open landed
in the locked group. The failure message did not say whether the product lost the lock or the test
locked the wrong group. This change makes that case report what the window held and lets it be
repeated on its own in the stress run.

## Deliverables

On failure, the user-lock case now reports the tab groups, the active group, the focus commands the
preview unlock ran, and each group's lock state read from the workbench page.

```text
<failed assertion> Groups: [{column, active, tabs}] Active group: <n>
  Focus moves: [{at, command}] Page groups: ["locked|open[+active] <label>"]
```

## Changes

- `test/integration/realInput/previewWindow.ts`: the diagnostic message, plus two checks right after
  the lock command (the user's group is active; two groups are locked).
- `test/shared/stressPlan.ts` and `test/integration/realInput/run.ts`: the scenario is available on
  demand in the stress run as `preview-group-lock`.

## Impacts

No visual change. Test code only.

## Blast radius

- **1**: local and isolated; a plain `git revert` restores the previous behaviour.

Grade: 1

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Requirements: No behaviour change
- [ ] Changelog: No user-facing change
- [ ] Local gates: `just check` and `just requirements-update` pass
- [ ] Review
- [ ] CI green

## Autonomous decisions

- The scenario is in the on-demand stress list, so the default stress plan and its time margin do not
  change.
- The fix will be proved with 60 repetitions of the scenario.

## Known gaps

- The cause of the failure is not established yet: no fix is in this change so far.
- The changed scenario was not run in a real window locally; only CI can run it.
