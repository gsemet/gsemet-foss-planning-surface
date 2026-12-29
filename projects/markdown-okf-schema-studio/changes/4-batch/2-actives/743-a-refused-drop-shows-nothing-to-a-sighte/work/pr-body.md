## Summary

In edit mode, a file dragged from the VS Code Explorer onto the preview can be refused (for example a file outside the workspace). Nothing was written and nothing showed: the reason was only announced to screen readers, so a sighted writer could not tell a refusal from a failure. A short notice on screen now says that the file is refused and why.

## Deliverables

A refused drop now reads, next to the insertion bar where the files landed: `Drop refused: ` followed by the reason the host already gives, for example "Drop refused: Only files inside a workspace folder can be dropped."

```mermaid
sequenceDiagram
    participant W as Writer
    participant P as Preview page
    participant H as Extension host
    W->>P: drop a file on an insertion bar
    P->>H: previewDropFiles
    H-->>P: previewBlocksResult, op "drop", refused, reason
    P->>P: announce the reason (as before)
    P->>W: show the notice for 6 seconds (new)
```

## Changes

- A drop is now answered with its own result kind, `drop`, instead of `paste`, so the page can tell a refused drop from a refused paste.
- The page shows the notice by the insertion bar, or at the window edge nearest to it when the bar is out of view or under the toolbar. The page does not scroll. The notice goes away after 6 seconds, takes no focus, and a new refusal replaces it; an accepted drop removes it.
- The notice is hidden from screen readers, which keep the single existing announcement, so the reason is not read twice.
- One existing assertion changes: the test of an accepted drop now expects `drop` where it expected `paste`, for the new name only.

## Impacts

A refused drop becomes visible, in VS Code and in the embedded Studio alike. Which files are accepted and the wording of the reasons are unchanged, and a refusal still writes nothing.

## Blast radius

- **1**: local to file drops on the preview; a plain `git revert` restores the previous behaviour.

Grade: 1

## Human decisions

- A short visible notice says that the file is refused and why.
- The notice shows inside the preview, with the wording "Drop refused: " followed by the existing reason.
- A drop where some files are written and others skipped stays silent, as before.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [ ] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [ ] Local gates:
- [ ] Review
- [ ] CI green

## Known gaps

- A drop where some files are written and others are skipped still says nothing about the skipped ones.
