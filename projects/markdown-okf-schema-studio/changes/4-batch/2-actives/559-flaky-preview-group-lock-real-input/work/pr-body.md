## Summary

A real-window test turned CI red on `main` without any change to the code it checks: after the user
locks an editor group beside the preview and closes the preview, a file opened with Quick Open landed
in the locked group. The most likely cause is in the test: the preview webview reports its focus late,
which can re-activate the preview's group just before the test's lock command, so the user's group is
never locked. This change removes that window and makes a failure explain itself.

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

- [x] Changed test: the user-lock case (it failed once in CI on the previous order; no run makes
      it fail on demand, see Known gaps)
- [x] Requirements: No behaviour change
- [x] Changelog: No user-facing change
- [x] Local gates before the last rebase: `just check`, `just requirements-update` and
      `just preflight` (static and security stages on Windows) pass
- [x] Review: approved; the change is carried unchanged by a rebase without conflict
- [x] CI green at 0c005ee: pull request checks
- [x] Real-window runs before the last rebase: a heavy run with both integration jobs, and 60 of 60
      repetitions of the scenario, all green; not run again since

## Autonomous decisions

- The scenario is in the on-demand stress list, so the default stress plan and its time margin do not
  change.
- The new order was repeated 60 times in CI and passed 60 of 60.
- The case now locks the user's group before the preview opens, not after. At the moment the preview
  closes, the layout and the locks are the same as before; the preview, not the user's group, is then
  the active group, and the case checks that the source group becomes active, not the user's.

## Known gaps

- The cause is inferred from the failing run's focus trace and the editor's source; the failure was
  not reproduced (160 repetitions of the earlier order passed).
- The late focus report cannot be triggered from a test, so no run fails on the old order on demand.
