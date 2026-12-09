## Summary

One step of the integration run, which saves commented documents in a real VS Code window, failed now and then on CI with "Timed out waiting for the save to finish." The cause is in the test: a preview left open by earlier checks of the same step can take the focus back, so the test's save command reaches the preview instead of the document and nothing is saved. This blocks pull requests and releases at random.

## Deliverables

One of the two traced local failures, then the order the test follows now:

```mermaid
sequenceDiagram
  participant T as Test
  participant E as Text editor
  participant P as Open preview
  Note over T,P: Before
  T->>E: show old.md, then edit it
  P-->>P: reports focus late, becomes the active group
  T->>P: files.save (nothing is saved)
  T->>T: waits, then times out
  Note over T,P: After
  T->>P: close the preview, wait for its group to unlock
  T->>E: show old.md, edit, files.save
  E-->>T: saved
```

## Changes

- `test/integration/commentWrite.test.ts`: close the preview and wait for its editor group to unlock before the save checks. Those checks need no preview. Assertions, timeouts and commands are unchanged.
- `CHANGELOG.md`: one "Test-only" line.

## Impacts

No visual change and no product change: only a test and the changelog are touched.

## Blast radius

One integration test step; a plain `git revert` restores it.

Grade: 1

## Test plan

- [ ] New or changed tests (they fail on the previous code): the previous code fails only now and then (4 save timeouts in 168 local loops of the step, none in 127 completed loops with the fix), so no test fails on demand
- [x] Requirements: no behaviour change
- [x] Changelog: one "Test-only" line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just preflight` at af6fb0c on Windows (static checks and security scan; CI runs the real-window stages)
- [x] Review: approved
- [x] CI green: pull request checks pass at 50bdf82; two full runs with the real-window jobs, where the integration job that holds this step passed in both (one run fully green after re-running its failed jobs)

## Known gaps

- The failure is a timing race that cannot be forced on demand. The local loops make the fix likely, not certain.
- Which of VS Code's late focus reports moves the focus is inferred from its code; the move itself was observed.
- Another check of the same step runs Undo right after switching to the source with the preview open. It has the same exposure and was never seen failing; it is not changed here.
- The save checks of that step now always run with the preview closed, so no real-window check saves a repaired document while a preview is open. The repair on save is registered when the extension starts and does not depend on a preview.
- Two other intermittent failures showed up in those full runs and are not changed here: an earlier step of the same job (the check that stock Markdown preview and this one coexist) failed once and passed when re-run, and one Windows static job timed out on a very deeply nested page-build test, which also fails on the main branch.
