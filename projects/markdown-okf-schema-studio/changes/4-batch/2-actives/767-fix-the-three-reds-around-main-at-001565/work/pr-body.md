## Summary

Pressing a link in the preview while a block or table cell editor was open could save the text and then ignore the click. Separately, a timing test of the comment readings could fail on a busy CI machine although the reading was linear. Both made CI runs on the default branch or on pull requests red.

## Deliverables

A link pressed with an editor open now keeps the focus in the editor, so the click arrives, then saves and navigates in that order.

```mermaid
sequenceDiagram
    participant U as User
    participant P as Preview page
    participant H as Extension host
    U->>P: press on a link (editor open)
    P->>P: mousedown prevented, editor keeps focus
    U->>P: release
    P->>H: save the edited block
    P->>H: open the link
```

No screenshot: the change is about whether a click is delivered, not about what is drawn.

## Changes

- `src/page/modules/linkNavigation.ts`: the press on a navigating link keeps the focus while an editor is open. A press whose click opens a field instead of navigating is unchanged; that rule is shared with `pageInput.ts` from `linkEditing.ts`.
- `test/shared/readingGrowth.ts`: the linear-time check now times the quarter-size input four times in one timing, so both timings last as long and take the same machine load. The limit, the threshold under which no ratio is checked and the repeat count are unchanged.

## Impacts

Following a link right after editing now works at the first click. While an editor is open, a press on a link that navigates no longer starts a text selection or a link drag, and following an anchor of the same page leaves the editor open instead of saving it. No visual change.

## Blast radius

- **1**: local and isolated; a plain `git revert` restores the previous behaviour.

Grade: 1

## Test plan

- [x] New or changed tests (they fail on the previous code): unit and held-press walk tests for the link press; simulated shared-core tests of the linear-time check (at 2b53579)
- [x] Requirements: SwRS-MDOKFSTUDIO-EDIT-033 updated, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` passed at 2b53579
- [x] Review: approved, then committed as 2b53579
- [ ] CI green

## Known gaps

- **UNVERIFIED:** a third red, in the reduced-motion theme-zoom acceptance step, is not fixed here. A way for VS Code 1.151.0 to keep a second preview page hidden was reproduced, but that the CI run took that path is not shown, and the candidate fix does not pass the existing host tests as they are set up.
- **UNVERIFIED:** for the link click, the CI run does not tell which of two paths lost it (the link moved under the pointer, or the request carried an outdated page state).
- The link press rule covers the block and cell editors; the frontmatter field editor and keyboard activation were not examined.

## Internal references

Change request CR-767, batch-16.
