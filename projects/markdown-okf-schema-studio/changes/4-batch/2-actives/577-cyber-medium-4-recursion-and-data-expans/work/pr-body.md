## Summary

A crafted Markdown document, or a chart data file next to it, could hang or crash the preview: an `svg` block nested about 2,000 `<g>` deep threw a `RangeError` and the whole document failed to render; a chart spec whose YAML alias points into its own anchor (`a: &a {b: *a, c: *a}`) was accepted as a chart and hung the extension host; a JSON data file that names itself re-inlined itself at every level; and nested context tags in one blank-line-free block were re-parsed once per level until the stack overflowed. This change bounds each of these, so such an input renders, or shows a message in place of the one chart at fault, instead of hanging or crashing.

## Deliverables

What the reader gets: every document that renders today renders to the same page after the change, and each input that hung or crashed now returns.

| Input | Before | After |
| --- | --- | --- |
| `svg` block of 20,000 nested `<g>` | `RangeError`, the document fails | renders; cut at the page's existing 256-level nesting marker |
| Chart YAML with an alias inside its own anchor | accepted, then the host hangs (or, for a single loop, whatever the walk reached at depth 64) | the figure shows "A chart specification cannot contain itself: a YAML alias points back into its own anchor." with its Chart source section; no data file is read |
| Chart data file whose rows name a `data` `url`, itself included | re-inlined at every level, the page hangs | the rows are given to the chart as written |
| 4,000 nested context-tag pairs in one block | quadratic time, then `RangeError` | renders; at most 256 levels are split into panels, the rest is cut by the page's nesting marker |

```mermaid
flowchart LR
  A[parseChartSource] -->|refuses a self-referencing spec| B[chartDataUrls]
  B -->|on-path guard| C[inlineChartFiles]
  C -->|file rows stay data| D[chart]
  E[sanitizeSvg] -->|iterative walk, bound 256| F[page sanitizer]
  G[splitGroupedContextTagHtml] -->|depth bound 256| F
```

## Changes

- `src/core/render/chartData.ts`: `parseChartSource` refuses a spec that contains itself (one linear walk with an explicit stack; a shared, non-looping alias stays accepted); `chartDataUrls` skips a container already on its current path.
- `src/core/render/chartInline.ts`: the rows an inlined data file brings are not walked again (the author's own inline `values` still are), and the walk has the same on-path guard.
- `src/core/security/svgSanitizer.ts`: `collectIds`, `textOf` and `sanitizeNode` walk with an explicit stack in the same order, so warnings are unchanged; output deeper than the shared nesting bound (256) is not attached, where the page already cuts and marks it. The bound is one exported constant, imported by `html-sanitizer.ts`.
- `src/core/render/mystContextTags.ts`: a depth is threaded through the split and stops at 256 levels (`MAX_CONTEXT_TAG_SPLIT_DEPTH`); the part below stays one raw HTML node.
- Requirements: one new scenario each on DIAG-121, DIAG-122, DIAG-125 and MYST-013.

## Impacts

Same page before and after for every document that renders today, with three changes accepted by the owner:

1. A chart spec with a single alias into its own anchor now shows the "cannot contain itself" message.
2. Data-file rows holding a `data: {url}` field stay as written instead of being followed.
3. Context tags nested deeper than 256 levels in one block are no longer parsed as Markdown below that level, so a heading, label, include or warning there no longer appears. The page itself is the same, since it already cuts content that deep.

No screenshot: no visual change for a document that renders today.

## Blast radius

Grade: 2. The SVG and page sanitizers and the chart pipeline are shared code. Revert is a plain `git revert`.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [ ] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md` (the PR number is added right after this PR opens)
- [x] Local gates: `just check` passes at 3d45b56
- [x] Review: approved at a08da944 (round 1) and for round 2's changes, committed as 3d45b56
- [ ] CI green

🤖 Generated with [Claude Code](https://claude.com/claude-code)
