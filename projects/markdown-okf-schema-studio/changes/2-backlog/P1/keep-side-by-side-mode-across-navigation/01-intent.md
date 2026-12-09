# Keep the side-by-side comparison mode when navigating between documents

## Problem

The reader can enable the toolbar's side-by-side comparison of changes since the last commit.
When navigating to another Markdown document, the mode returns to off and must be enabled again.

## Desired outcome

- During navigation between Markdown documents, keep the reader's latest side-by-side mode choice,
  whether enabled or disabled, including when returning to a previously visited document.
- When enabled, compare each document with its own last-commit baseline; never show a baseline or
  changes belonging to another document. Handle unavailable baselines without leaving stale cards.
- Preserve the existing interaction with edit mode and cover navigation in both directions, mode
  changes and a document with no available comparison in tests.

This request concerns continuity during navigation. Persistence across VS Code restarts and
sharing the choice between separate preview panels are not specified.
