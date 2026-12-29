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
    P->>H: previewDropFiles, dropId
    H-->>P: previewBlocksResult, op "drop", dropId, refused, reason
    P->>P: announce the reason (as before)
    P->>W: show the notice for 6 seconds (new)
```

## Changes

- A drop is now answered with its own result kind, `drop`, instead of `paste`, so the page can tell a refused drop from a refused paste.
- The drop message and its answer carry a drop number (`dropId`, optional), so each answer finds the bar of its own drop, also among the bars of included blocks, and the notice survives a re-render during its 6 seconds.
- The page shows the notice by the insertion bar, or at the window edge nearest to it when the bar is out of view or under the toolbar. The page does not scroll. The notice goes away after 6 seconds, takes no focus, and a new refusal replaces it; an accepted drop removes it.
- The notice is hidden from screen readers, which keep the single existing announcement, so the reason is not read twice.
- One existing assertion changes: the test of an accepted drop now expects `drop` where it expected `paste`, and also checks the drop number.

## Impacts

A refused drop becomes visible, in VS Code and in the embedded Studio alike. Which files are accepted and the wording of the reasons are unchanged, and a refusal still writes nothing.

| Theme | Before (27cd6f6) | After (6dc4eba) |
| --- | --- | --- |
| Cream | ![Before: a refused drop shows nothing](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/5327fd7bbf3326f7706a7ef43b9f8ffa997e4517/before-cream.png) | ![After: the notice says why](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/5327fd7bbf3326f7706a7ef43b9f8ffa997e4517/after-cream.png) |
| Dark | ![Before, dark theme](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/5327fd7bbf3326f7706a7ef43b9f8ffa997e4517/before-dark.png) | ![After, dark theme](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/5327fd7bbf3326f7706a7ef43b9f8ffa997e4517/after-dark.png) |

In a real VS Code window, at 6dc4eba:

![The notice by the insertion bar in VS Code](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/5327fd7bbf3326f7706a7ef43b9f8ffa997e4517/after-cream-real-window-ci.png)

The pairs are taken with the embedded Studio in Chromium, with the preview's own themes.

## Blast radius

- **1**: local to file drops on the preview; a plain `git revert` restores the previous behaviour.

Grade: 1

## Autonomous decisions

- Each answer is matched to its drop by a drop number, not by the line of the insertion bar alone, because the bars among included blocks share one line.
- The notice shows inside the preview, with the wording "Drop refused: " followed by the existing reason.
- A drop where some files are written and others skipped stays silent, as before.

## Human decisions

- A short visible notice says that the file is refused and why.

## Test plan

- [x] New or changed tests (they fail on the previous code): page, session and Chromium tests of the notice; the real-window drop test (runs in the integration jobs)
- [x] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` passed at 6dc4eba
- [x] Review: approved at 6dc4eba
- [x] CI green: the pull request checks pass at 6dc4eba. In the extra run of the real VS Code window tests, the integration tests (the drop test among them) pass; one acceptance test about a stale preview fails there, as it already does on `main`

## Known gaps

- A drop where some files are written and others are skipped still says nothing about the skipped ones.
- On a long page, if the preview is re-rendered after the writer scrolled away from the drop, the notice can move to another block's insertion bar for the rest of its 6 seconds.
- While it shows, the notice covers part of the block under the bar.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
