## Summary

A few crafted documents could hold the preview for a long time or make it fail with an error instead of showing a page. They now render. The cases are named here without their content, because users of the published version are still exposed to them: case 1 (fences), case 2 (emphasis), and two further crashes, cases 3 and 4.

## Deliverables

| Case | Before | After |
| --- | --- | --- |
| Case 1 (fences) | the preview is held, then fails | the page renders, with the usual `unclosed-fence` warnings |
| Case 2 (emphasis) | the preview fails | the page renders; content deeper than 256 levels is replaced by the existing marker, with `truncated-depth` |
| Case 3 | the preview fails | same as case 2 |
| Case 4 | the preview fails | the page renders |

```mermaid
flowchart LR
  A[parser: tokens to tree] -->|new: depth bound| B[parser's recursive walks]
  B --> C[unclosed-fence pass]
  C --> D[page]
```

## Changes

- Changes to the unclosed-fence pass for case 1 (`mystUnclosedFences.ts`, new `mystOpenRegion.ts`).
- A new in-memory source patch of `myst-parser` 1.8.1 bounds the depth of the parsed tree at the depth the renderer keeps, before the parser walks it (`scripts/myst-patches.mjs`). Another version or content of the package fails the build.
- Case 4 is a small fix in the inline transforms.
- Requirements, `CONTRIBUTING.md` and `CHANGELOG.md` updated.

## Impacts

No visual change for documents that already rendered: the HTML and the diagnostics equal those of the base on every Markdown file of the repository, except for the difference listed under Autonomous decisions.

## Autonomous decisions

- When a block break already stands before the open fences, a block break written after several of them is now shown as text, as after a single one; the previous code turned some into breaks.
- What stands before an open directive is read as in the whole document up to a fixed amount of lines read whole; past it, a reference to a definition written inside a later open directive may stay as written, and a later directive with options may be read differently. The reading of open fences also has fixed limits; past them, a fence stays as the parser reads it.
- Case 4 and case 3 were fixed here because their fixes are small.

## Blast radius

Grade: 2. Every parsed document goes through the patched parser and the unclosed-fence pass; a plain `git revert` restores the previous behaviour.

## Human decisions

- Both original cases are fixed before the 1.19.0 release, and public text names the cases only.
- A third case was added to this change.
- The full-size documents become committed tests in a later change, once 1.19.0 is published.
- No GitHub security advisory: the changelog line is enough.

## Known gaps

- The full-size documents are not committed tests yet.
- The parser's own first pass, which this change does not touch, is not proven for documents far larger than the cases.

## Test plan

- [x] New or changed tests (they fail on the previous code), at 976f69f, carried over a rebase that conflicted in the changelog only
- [x] Requirements: SwRS updated, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` passed before the rebase; at 976f69f CI is the gate
- [x] Review: passed at 976f69f, carried over a rebase that conflicted in the changelog only
- [ ] CI green

🤖 Generated with [Claude Code](https://claude.com/claude-code)
