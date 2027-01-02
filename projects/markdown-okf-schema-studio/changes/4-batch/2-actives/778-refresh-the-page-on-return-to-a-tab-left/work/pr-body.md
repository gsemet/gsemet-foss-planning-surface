## Summary

When a block editor or a table cell editor was open in the preview and you turned to another editor tab and back, the page showed the text from before your typing. The file was unsaved, and a click on the block answered "The preview is stale". Your text was in the document all along, but it looked lost.

## Deliverables

The page now shows your typed text when you come back, and the block opens again on a click.

```mermaid
sequenceDiagram
    participant W as Page
    participant H as Extension
    participant D as Document
    W->>H: autosave of the open editor
    H->>D: write the text (no render asked)
    Note over W: tab hidden, page destroyed
    Note over W: tab shown, page rebuilt from older HTML
    W->>H: ready, no editor open
    H->>W: new: render the current document
```

The render runs only when the ready page has no editor open, no edit is still held, no render is pending or failed, and the page is behind the document.

## Changes

- `src/session/features/rendering.ts`: when a ready page is behind the document and no editor is open on it, render at once.
- Requirement `SwRS-MDOKFSTUDIO-EDIT-031` gains a scenario for this case.
- Tests: unit tests for the ready-report paths and an end-to-end walk that leaves the tab and comes back.

## Impacts

No layout or style change. Behaviour change: on return to the tab, the page shows the typed text.

## Blast radius

- **2**: several features or shared code; revert is possible but needs checks or follow-ups.

Grade: 2. The change sits in the handling of every page's ready report; its guards limit it to a page that is behind its document. A plain revert restores the previous behaviour.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [ ] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [ ] Local gates:
- [ ] Review
- [ ] CI green
