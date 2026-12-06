## Summary

A real-window test turned CI red on `main` without any change to the code it checks: after the user
locks an editor group beside the preview and closes the preview, a file opened with Quick Open landed
in the locked group. The cause is in the test: the preview webview reports its focus late, which can
re-activate the preview's group just before the test's lock command, so the user's group is never
locked. This change removes that window and makes a failure explain itself.

## Deliverables

The user-lock case now sets the lock before any preview exists, then opens the preview between the
two groups.

```mermaid
flowchart LR
  subgraph Before
    A[open preview] --> B[focus user's group] --> C[lock] --> D[close preview]
  end
  subgraph After
    E[focus user's group] --> F[lock] --> G[open preview] --> H[close preview]
  end
```

On failure the case reports:

```text
<failed assertion> Groups: [{column, active, tabs}] Active group: <n>
  Focus moves: [{at, command}] Page groups: [{left, locked, active}]
```

## Changes

- `test/integration/realInput/previewWindow.ts`: new setup order, waits on the locked state the
  workbench page shows, the failure report, and a cleanup that unlocks the user's group.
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
- The fix is proved with 60 repetitions of the scenario.
- The case now locks the user's group before the preview opens, not after. At the moment the preview
  closes, the layout and the locks are the same as before; the preview, not the user's group, is then
  the active group.

## Known gaps

- The cause is inferred from the failing run's focus trace and the editor's source; the failure was
  not reproduced (60 repetitions of the earlier order passed).
- The late focus report cannot be triggered from a test, so no run fails on the old order on demand.
