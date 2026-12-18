## Summary

A reviewer who selected the wrong words for a comment on text had to delete the thread and write it again. They can now point at the highlight, take the grip at its start or its end, drag it to the right character and release. The thread, its messages and its state stay, and only the passage it covers changes. One undo puts the former passage back.

## Deliverables

- Two grips, one at each end of the highlight of a comment inside one paragraph, heading, table cell or list item. They show on hover, when the popover is open or when the highlight has the keyboard focus, and never in a read-only Studio.
- An edge stops one visible character short of the other and inside its block; edges never swap. Escape cancels the drag.
- One message is sent on release; the host moves only the two markers, in one undo step, and the page applies the move without a full render.
- A refusal ("The comment cannot be placed here.", or one of the standing reasons) puts the highlight back and shows the reason in the thread's popover.

```mermaid
sequenceDiagram
  participant P as Page
  participant H as Host
  P->>P: drag a grip (nothing sent)
  P->>H: previewCommentRetarget {kind: "text", selection}
  H->>H: remove both markers, place them again, check the page is unchanged
  H-->>P: ok, thread change (two removals, two additions)
```

## Changes

- New page module for the grips and the limits inside a block, sharing the drag code of the code-block grips.
- New host planner that re-places the two markers with the placement rules of a new comment, and a rule that applies the move without a full render.
- Protocol: `retarget: "text"` on posted threads and a text target on the retarget message, behind the same mode gate.
- Documentation (`docs/user/review-comments.md`, glossary), changelog, two new requirements, four reworded ones and several others corrected.

## Impacts

A thread on text now posts `retarget: "text"`; two rows of the existing retarget test change for that reason (a text thread inside one block has grips). Visual scenarios were added for the grips in a paragraph and in a cell, light and dark; the existing reference pictures do not change.

## Blast radius

Grade: 2. It touches the comment placement code and the thread-only update path shared with new comments. A `git revert` restores the previous behaviour.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: every step of `just check` but `unit` passed on the author machine; `unit` was run per directory without host-web and the CFM browser test (7199 passed, one Chromium test, "a drawing follows the page's theme", failed on a 64 s timeout under load and was not re-run alone). CI judges `unit` and the host-web tests, and it is green at 62b5e66.
- [x] Review: inspector approved at db4e180 (carried to 62b5e66, a blank line in a requirements log); verified at 62b5e66 with 223 targeted tests and light and dark screenshots of the grips
- [x] CI green at 62b5e66 (static, static-windows, security, embed, viewer-graph, visual x4, checks)

## Known gaps

- The unit step of `just check` could not finish on the author machine; CI judges it.
- The real-window scenario for the drag is compiled but not run locally; the integration job runs only on pushes to `main` or with `heavy=true`, so it is not proved on this pull request.

## Internal references

CR-629 `move-a-text-comment-edges`, batch-15.
