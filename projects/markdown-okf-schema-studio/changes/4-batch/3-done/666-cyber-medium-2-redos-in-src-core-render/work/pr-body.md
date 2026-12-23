## Summary

Some Markdown text made the preview take seconds, because a few text scans took quadratic or exponential time: long runs of spaces, digits or brackets, many unclosed tags, or a toctree glob pattern with many wildcards. The scans listed below now take time proportional to their input (for a glob, pattern length x name length). Pages render the same, with one exception: a toctree glob pattern with a class that starts with `]` now matches nothing.

This does not mean that no crafted document can slow the preview down: see "Known gaps".

## Deliverables

One run of each scan on the same machine (Node 24, Windows), on the base and on this branch. The `<div ` shape of the raw HTML reader was already fast and only gets a test.

| Scan and input (repetitions) | Base | This change | State |
| --- | --- | --- | --- |
| raw HTML reader, `<div ` (100,000) | 13 ms | 15 ms | already fixed, test added |
| line of a `$...$` span, distinct spans (12,000) | 4,987 ms | 5 ms | fixed |
| object value on one line, spaces (100,000) | 5,171 ms | 6 ms | fixed |
| number in a data cell, digits then a letter (100,000) | 7,142 ms | 1 ms | fixed |
| toctree entry title, spaces (100,000) | 6,133 ms | under 1 ms | fixed |
| first heading, spaces (60,000) | 5,844 ms | under 1 ms | fixed |
| first heading, `[` (100,000) | 4,922 ms | under 1 ms | fixed |
| lone context tag, spaces (100,000) | 5,249 ms | under 1 ms | fixed |
| tag lines of an HTML block, `<a ` (60,000) | 4,595 ms | 8 ms | fixed |
| `<details>` head, spaces (100,000) | 7,019 ms | 1 ms | fixed |
| `<details>` body, spaces (450,000) | 5,299 ms | 2 ms | fixed |
| glob `*a` x 14, one name | 4,852 ms | 1 ms | fixed |
| glob with a class, one name | 4,059 ms | under 1 ms | fixed |
| `<details>` never closed (20,000) | 4,738 ms | 8 ms | fixed (neighbour) |
| same, in a document with a comment thread (20,000) | 4,767 ms | 120 ms | fixed (neighbour) |
| `<kbd>` never closed (20,000) | 4,006 ms | 6 ms | fixed (neighbour) |
| colour `<span>` never closed (20,000) | 5,340 ms | 6 ms | fixed (neighbour) |
| `<div ` in the admonition test (40,000) | 4,411 ms | under 1 ms | fixed (neighbour) |

"Neighbour" means a scan of the same kind found next to the reported ones.

The new glob interface, used by the toctree listing and by the web application host:

```ts
// src/core/render/documentGlob.ts, in place of globToRegExp
export function globMatcher(pattern: string): (name: string) => boolean;
```

## Changes

- Regular expressions that backtracked are rewritten or replaced by single passes; the replacements for the toctree title and headings are in the new `src/core/render/toctreeText.ts`.
- Closing tags of `<details>`, `<kbd>` and colour `<span>` are paired in one pass over the sibling blocks, shared by the renderer and the comment source reader.
- Glob patterns are matched by a matcher that never runs the regular expression on a name; the expression is still built once, so an invalid class reports the same error as before.
- The end-of-tag search of the raw HTML reader is now shared with the tag line reader.
- Eight software requirements gain a boundary scenario for these inputs: `SwRS-MDOKFSTUDIO-MYST-005`, `MYST-014` (also a refusal scenario for the glob exception), `MYST-017`, `PREVIEW-012`, `PREVIEW-014`, `DIAG-021`, `EDIT-005` and `REVIEW-064`. `MYST-017`, `PREVIEW-012` and `REVIEW-064` also gain "Known issue" lines.

## Impacts

No visual change: the HTML and diagnostics of 1,071 Markdown documents of the repository are identical on the base and at `b39fc26`; the later restack changed no product code.

A toctree glob pattern with a class starting with `]` (such as `[]a]*`) now lists no document. Before, it could make the whole page fail to render, list nothing, or list some documents.

## Blast radius

The changes are in shared rendering code used by both preview and editing. Seeded comparisons with the former code in the tests limit the risk; a revert is a plain `git revert`.

Grade: 2

## Human decisions

- Fix these only if users see no difference.
- A glob class starting with `]` is fixed here, and such a pattern matches nothing.
- The neighbouring slow scans are part of this change, with identical output.

## Autonomous decisions

- The timing test of the comment-thread case uses 25,000 blocks and a 3-second limit, where the others use 1 second: it then still fails on the former code and leaves room for a loaded machine.

## Known gaps

- Finding the line of a strikethrough, a display math, a substitution or an inline attribute still reads its block again for each of them; a paragraph of 8,000 plain lines followed by 8,000 lines with `~~a~~` takes about 1 second. It is recorded as a known issue in the requirement.
- Many inline HTML tags inside one paragraph (`<span>`, `<kbd>`, `<details>`, `<b>`) are still slow in the Markdown parsing library (quadratic) when they are closed, with or without attributes, or never closed and with attributes: 2,000 colour spans take about 1 to 2 seconds.
- A few thousand `<details>`, `<kbd>`, `<span>`, `<b>` or `<a href>` never closed (from about 2,300 `<details>` blocks in a fresh process) still fail with a stack overflow error, as before.
- No length or count limit is added on documents, cells, headings or patterns.
- The local checks ran on Windows only; CI covers Linux and Windows. Nothing ran on macOS.

## Test plan

- [x] New or changed tests (they fail on the previous code): at `b39fc26` (no product or test code changed by the later restack), the 18 new timing tests fail on the base and pass on this branch.
- [x] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [ ] Local gates: before the branch was rebased onto the `es-toolkit` update, on Windows: `just ci-security`, `just check` (with the web host bundle built), `just sphinx-check` and `just requirements-report` passed; `just ci-static` stopped at the dependency audit, fixed since on the main branch. `just preflight` as a whole has not passed: its clean step removes the web host bundle, and the example page tests then fail and hang; one page test also timed out in that run and passes alone. At `171635f`, after the restack onto the stack, `just check` passed.
- [x] Review: approved at `171635f` (restack with a changelog conflict)
- [x] Verified at `171635f` (behaviour claims carried from `b39fc26`)
- [x] CI green at `171635f`: every job that runs on a pull request passes.

## Internal references

CR-666 cyber-medium-2.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
