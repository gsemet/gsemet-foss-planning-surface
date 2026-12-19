## Summary

With the source editor beside the preview and scroll sync on, replying to, resolving, reopening or deleting a comment (or the first action on a thread read from a comments file, which moves it into the document) made the preview jump: the editor gained lines, reported a new visible range, and the preview followed it, so the highlight and its popover left the viewport together with the popover's buttons. The preview now stays where the reader is. The performance probe's thread journey failed on exactly this ("Resolve button outside the viewport") and also measured the wrong thing for its first action; the probe is fixed too.

## Deliverables

The comment action sets the same own-edit guard the block editor already uses, so the page ignores the editor's echo of the write.

```mermaid
sequenceDiagram
    participant U as Reader
    participant C as Comment action (editDocument)
    participant E as Text editor
    participant S as Scroll sync
    participant P as Preview page
    U->>C: Resolve / Reply / Reopen / Delete
    C->>S: ownEditUntil = Infinity
    C->>E: apply the edit (one undo step)
    E-->>S: new visible range
    S--xP: no sourceScroll (guarded)
    C->>S: ownEditUntil = now + 750 ms (when the write settles)
    Note over S,P: after the window, an editor scroll reaches the page again
```

The thread journey of the performance campaign now sends a first reply (reported as "first action (move)", the move of a comments-file thread into the document) and a second one (reported as "Reply"), and follows one thread by its id through each round.

## Changes

- The comment edit in the session sets the own-edit guard around the write: open until the write has settled, then 750 ms. Early returns (refusals, changed document, empty plan) leave it untouched.
- The thread journey picks its thread by id, reports "first action (move)" apart from "Reply", and the open report says which first-content samples are a paint and which a probe read (JSON report only; the figure itself is computed as before).
- The requirement for "a comment action edits the open document as one undo step" gets a scenario for the guard; a new session test drives a reply, a resolve and the first action on a comments-file thread with a paired editor visible.

## Impacts

The preview no longer moves after a comment action. A scroll of the editor by the reader in the 750 ms after a comment action is not followed by the preview, as after a block edit. No visual change otherwise.

## Blast radius

Grade: **1**. The guard only suppresses the editor-to-preview scroll echo during and just after a comment write; a plain `git revert` restores the previous behaviour. The probe changes touch test code only.

## Test plan

- [x] New or changed tests (they fail on the previous code): the guard test fails on the base and passes at a4b55b7
- [x] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update` (checked at a4b55b7)
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [ ] Local gates: `just check` passed on the same tree before the commit
- [ ] Review
- [x] CI green at a4b55b7

## Known gaps

- **UNVERIFIED:** the thread journey was not run on a real VS Code window for this PR yet; its figures are reported separately.
- The move of a thread and Delete on a 2 MB document stay far over the 500 ms limit; this PR does not change their cost.

## Internal references

- CR-648, batch-15
