## Summary

Six operations of the preview cost far more than they should: a long line with `$` or thousands of footnotes held a page for seconds, the Auto width mode was slow on pages with many tables, the first edit after a pause was slow, every render started Git to read your name when `comments.authorName` was not set, and a document with thousands of unclosed tags showed an error. This change removes these costs. Pages, widths and diagnostics stay the same.

## Deliverables

| What you did | Before | After |
| --- | --- | --- |
| 200 KB line of `` ` $ `` | 1.8 s to read | 6 ms |
| 100 KB line holding a long run of backticks | 19 to 40 s | 5 ms |
| First Auto width measure, 2,000 tables | 6.7 s | 0.47 s |
| 16,000 footnotes | 12.9 s | 3.6 s |
| Edit after a 5 minute pause, preview visible, 0.6 MB document | 0.90 s | 0.04 s |
| 16,000 unclosed `<div>`, `<span>`, `<p>` or `<details>` lines | error | page renders |

Figures were measured in Node or Chromium on one busy machine, not in a VS Code window.

```mermaid
flowchart LR
  V[Visible previews] -->|setAnyPreviewVisible| W[Render thread stays]
  W -->|none visible for 5 minutes| S[Thread stops]
```

## Changes

- Dollar amounts: both scans of a line are now linear.
- Auto width mode: the width probes of all tables are added, read and removed together; each element is serialised once per pass.
- Author name: read once per repository, and again when the Git state or a setting changes or a preview opens. The repository's `user.name` comes first, then the global one (new: it was ignored before).
- Render thread: it no longer stops while a preview is visible; the 5 minute delay starts when the last one is hidden or closed.
- Footnotes: a reviewed patch of `markdown-it-footnote` 4.0.0 appends tokens instead of copying the list.
- Deep nesting: the tree is capped before the recursive passes, and the passes over the written HTML no longer recurse. Content nested too deep is cut with the usual marker.

## Impacts

No visual change: pages and widths stay the same. New comments of users who set their Git name only globally now carry that name; existing comments do not change. A name changed with `git config` alone shows at the next Git state change, settings change or preview open. A preview left visible keeps the render thread and its memory (40 to 65 MB for a 0.6 MB document).

## Autonomous decisions

- Unclosed `<p>` and `<li>` lines never nest in a page, so they get no cut marker and no `truncated-depth` diagnostic: a marker would change pages that are correct today.

## Known gaps

- A heading after hundreds of unclosed `:::{note}` lines is very slow (about 100 s at 800) and fails at 2,000. This comes from the handling of unclosed blocks, which this change does not touch.
- About 16,000 nested emphasis markers on one line still overflow inside the Markdown parser.
- The VS Code window suites (integration, acceptance, performance, stress) were not run: neither locally nor by CI on this pull request. CI runs them on every push to `main`.

## Blast radius

Grade: **2**. It touches the renderer, the width mode and the host; a plain `git revert` restores the previous behaviour.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Requirements: SwRS updated, markers in code and tests, `just requirements-update`
- [x] Changelog: lines under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` at b00798b
- [x] Review: approved at b00798b (carried over a clean rebase, commit unchanged)
- [x] CI green at b00798b (the real VS Code jobs are skipped on pull requests)

🤖 Generated with [Claude Code](https://claude.com/claude-code)
