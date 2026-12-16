## Summary

In the properties table, Ctrl+Z (Cmd+Z on macOS) did nothing in the raw YAML field of a front matter value, and in several other typed-text fields. On macOS the key went to VS Code's own undo, which in the custom editor reverts the document instead of the field's typing. The field now undoes and redoes its own typing and the document is left alone.

## Deliverables

```mermaid
flowchart LR
  K[Ctrl/Cmd+Z, Ctrl+Shift+Z, Ctrl+Y in a field] --> H[keepUndoInControl]
  H -->|preventDefault + stopPropagation| E[document.execCommand undo or redo]
  E --> F[field text changes, focus stays]
```

Other Z/Y chords (for example Cmd+Y on macOS) and keys pressed during an IME composition are stopped and run no command.

## Changes

- New shared `src/page/modules/fieldUndoKey.ts`; `keepUndoInControl` uses it, so the raw YAML box, value, key, list item and custom key inputs get the fix.
- Same handler on the "New field name" input, the file picker search, label rename, new comment and reply boxes, inline threads and the find bar.
- Block and table-cell boxes keep their VS Code path (their handler runs first).
- Tests: page tests for each field, a real-window scenario (custom editor and side preview), and a Chromium test of the embedded Studio (the document's own undo does not run).
- Requirements, user docs and changelog updated.

## Impacts

Undo and redo keys now act on the field's text in the fields above. No visual change.

## Blast radius

Grade: 1. Page-only change to key handling in text fields; a `git revert` restores the previous behaviour.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` passed at c2cb57f (17 steps; 215d894f only changes a test); heavy CI passed at 215d894f (run 49872435908), including the real-window scenario; `just preflight` and the macOS checks not run
- [x] Review (inspector approved at c2cb57f; the test-only fix committed as 215d894f was approved before its commit)
- [x] CI green

## Known gaps

- The two manual macOS checks (custom editor and side preview) wait for the owner.
