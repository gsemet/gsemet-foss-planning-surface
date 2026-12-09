## Summary

Turning on the toolbar's Side-by-side button (changes since the last commit) and then moving to another Markdown document in the same preview panel used to switch the mode back off: the page reloads for the new document, starts off, and tells the host to turn the mode off. The reader had to press the button again on every document.

The preview panel now keeps the reader's latest choice, on or off, across every move between documents (link, Back, Next, a document of another root), going back to a document seen before included. While the mode is on, each document is compared with its own last commit only. When no comparison can be made for a document, the mode stays on, no card is shown and a short message says so.

## Deliverables

```mermaid
sequenceDiagram
    participant H as Host (preview panel)
    participant P as Page
    P->>H: previewSideBySideChanged { on: true }
    Note over H: choice kept per panel
    H->>P: load document B (boot context: initialSideBySide: true)
    Note over P: starts pressed, no "on: false" posted
    H->>P: previewBaselineDiff { available: true | false, ... }
    P-->>P: cards of B's own last commit, or the "no comparison" message
```

New message when no comparison is available (file unknown to Git, last commit not renderable, untrusted workspace, non-`file:` document):

> No comparison with the last commit is available for this document.

## Changes

- The side-by-side choice is kept per preview panel on the host (it outlives a session recreated by a switch to a document of another root) and handed to the page in its boot context (`initialSideBySide`); the page starts in that state. It is not stored across a restart and not shared between panels.
- The host's rendered-baseline cache is keyed by document as well as by last-commit text, so two documents with identical text at their last commit never share a rendering.
- `previewBaselineDiff` carries an `available` flag; a baseline without it is dropped. The host posts an unavailable baseline (nothing read from Git) for an untrusted workspace or a non-`file:` document while the mode is on.
- The page shows one status message at the top of the content while the mode is on, in read mode, and the baseline is unavailable; it is removed when the mode goes off, in edit mode, when an available baseline arrives and when the content is replaced; it is never copied or exported.
- Requirements and tests updated (new requirement for the message).

## Impacts

The Side-by-side button stays as the reader left it when following a link or using Back/Next. A document with no comparison shows the message instead of silently showing nothing. 
Screenshots of the real page script in a browser, with a stand-in for VS Code (before: 3c7d21c, after: 5e18bc1).

After following a link, light theme:

| Before | After |
|---|---|
| ![Before: the mode is off after the link](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/aed5fbdbdfd2a52a866c68cd01163d20d4d4b927/2-second-after-link-light-before.png) | ![After: the mode stays on, with the second document's own card](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/aed5fbdbdfd2a52a866c68cd01163d20d4d4b927/2-second-after-link-light-after.png) |

A document unknown to Git, light and dark:

| Before | After |
|---|---|
| ![Before, light: nothing said](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/aed5fbdbdfd2a52a866c68cd01163d20d4d4b927/5-untracked-light-before.png) | ![After, light: the message](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/aed5fbdbdfd2a52a866c68cd01163d20d4d4b927/5-untracked-light-after.png) |
| ![Before, dark: nothing said](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/aed5fbdbdfd2a52a866c68cd01163d20d4d4b927/5-untracked-dark-before.png) | ![After, dark: the message](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/aed5fbdbdfd2a52a866c68cd01163d20d4d4b927/5-untracked-dark-after.png) |

## Blast radius

Grade: 1. Local to the side-by-side feature (one boot-context field, one protocol field, one page module, one host controller); a plain `git revert` restores the previous behaviour.

## Test plan

- [x] New or changed tests (they fail on the previous code: 24 of 137 on 3c7d21c, 142 of 142 pass at 5e18bc1)
- [x] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update` (lint and id check pass at 5e18bc1)
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md` (at 5e18bc1)
- [x] Local gates: `just check` (within `just preflight` at 5e18bc1)
- [x] Review (approved at e39bd77 and, for the later fixes, at 2947170; carried to 5e18bc1 by a clean rebase)
- [x] CI green (at 5e18bc1, after one rerun of static-windows)

## Known gaps

- The real-window navigation scenario could not run locally; it passed in the on-demand CI run 48377165374 at e39bd77, before the last rebase, and was not run again at 5e18bc1.

## Autonomous decisions

- The side-by-side user story gains a case (keeping the comparison while moving between documents); the story is still `proposed`, for the owner's review.
- The message's wording ('No comparison with the last commit is available for this document.'), its place at the top of the content and its card-label style were decided without the owner.
- A full reload of the same document keeps the mode on; with `preview.showIncomingChanges` off the choice is kept silently.

## Internal references

CR-579 keep-side-by-side-mode-across-navigation.
