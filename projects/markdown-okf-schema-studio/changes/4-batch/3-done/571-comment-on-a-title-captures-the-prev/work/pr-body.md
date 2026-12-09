## Summary

Commenting a heading in the preview wrote the thread's start marker at the end of the previous text line, outside the heading, so the paragraph above was altered. The start marker now goes inside the heading, right after its `#` marks, and documents written with the old placement are repaired when they are saved.

Fixes #636

## Deliverables

Before and after for a comment on the whole heading:

```markdown
...scanner output.<!-- COMMENT:t_x:start -->      <- before: the line above the heading is changed

## References<!-- COMMENT:t_x:end -->

...scanner output.                                <- after: the line above is untouched

## <!-- COMMENT:t_x:start -->References<!-- COMMENT:t_x:end -->
```

## Changes

- Placement: a selection that starts at the first character of an ATX heading's text keeps its start after the `#` marks (top level, quote, list item, admonition, first line of the document). A selection that starts earlier or in the middle of the heading is unchanged.
- Repair: a new pure module finds a start marker that ends a text line just before an ATX heading whose passage begins there, and moves only that marker to the heading text. Nothing else in the file changes and the thread stays attached.
- The repair runs on save only (will-save hook, applied before the file is written, one undo step). It writes nothing with `preview.showComments` off and runs in Restricted Mode like other comment writes.
- Requirements: SwRS REVIEW-226 updated, a new SwRS for the repair.

## Impacts

Comments on a heading no longer touch the line above it. Old documents are fixed at their next save. The rendered preview looks the same before and after (the highlight covers exactly the heading text); what changes is the written Markdown, shown above each preview below (comment markers shortened).

Before (start marker ends the paragraph above the heading, light and dark):

![before, light](https://github.com/user-attachments/assets/28cc7611-6390-4250-af54-29cdce3cf6ce)
![before, dark](https://github.com/user-attachments/assets/f270f3d9-13b6-439e-9e88-53093970a936)

After (start marker after the `#` marks, paragraph above untouched, light and dark):

![after, light](https://github.com/user-attachments/assets/046d9cc9-df51-4ea1-a066-c8bb9d648f82)
![after, dark](https://github.com/user-attachments/assets/74c9ec33-09bf-4820-ae99-0ec82f3063ed)

## Blast radius

Grade: 2. The save path of every Markdown document now asks for the repair edits; it returns at once when the source has no comment marker. Revert restores the previous behaviour; already repaired files stay valid.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check`, the placement, repair and session unit tests, the page test in Chromium
- [x] Review (approved by review at d18e141, after the rebase on origin/main that resolved one CHANGELOG conflict)
- [x] CI green (`gh pr checks 652` at d18e141: static, static-windows, security, viewer-graph, visual x4 pass; heavy jobs not run)

## Known gaps

- The real VS Code integration step for the save (`commentWrite`) passed in a real window at f8cb664 (CR code unchanged since); CI's heavy jobs (integration, acceptance, perf, stress) have not run on this head.
- The new tests were not run against a base build, so "they fail on the previous code" is not proven by a run.
- `just preflight` was not run in full (Windows runs its static and security stages only); `just check` passed locally and CI static, static-windows and security pass at the head.

