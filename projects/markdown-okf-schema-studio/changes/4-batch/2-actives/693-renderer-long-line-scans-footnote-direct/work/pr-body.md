## Summary

One very long line, or thousands of `(label)=` lines in a row, delayed the preview by seconds: four steps of the renderer took a time that grows with the square of the length. They now take a time proportional to the text. The rendered HTML, and the places where a large document is cut into chunks, are unchanged.

The gain differs by input. A line of spaces after `:name:` becomes instant. Long lines of `[^` or `[` render about 1.5 to 2 times as fast, but still take seconds, because other steps read the same line (see Known gaps).

## Deliverables

| Step | Before | After |
| --- | --- | --- |
| Look for a footnote (`[^name]`) in the whole document | each `[^` read the rest of the line | one pass |
| Read `:name:` / `:label:` of a line | each space of a long run read the rest of the run again | one pass |
| Find bracket texts for link definitions | each `[` read up to the next `]` | one pass |
| Place anchor icons before the block after a run of labels | the run was walked once per label | once per run |

The times of each step and of the whole render, measured on one machine (Windows, Node 24) on a 514-line document (8,514 lines with the labels) that holds the line or the labels, two runs of each build:

| Input | Step, before | Step, after | Whole render, before | Whole render, after |
| --- | --- | --- | --- | --- |
| `[^` 50 KB | 1.06 to 1.25 s | 1 ms | 2.6 to 3.4 s | 1.8 to 1.9 s |
| `[^` 100 KB | 4.1 to 4.3 s | 1 ms | 10.6 to 11.0 s | 6.7 to 7.4 s |
| `:name:` and spaces 50 KB | 1.7 to 2.0 s | 1 ms | 1.7 to 2.0 s | 10 ms or less |
| `:name:` and spaces 100 KB | 7.0 to 8.2 s | 2 ms or less | 7.0 to 8.2 s | 10 ms or less |
| `[` with a link definition 50 KB | 3.9 to 4.0 s | 1 ms | 7.3 to 7.6 s | 3.8 to 4.2 s |
| `[` with a link definition 100 KB | 16.4 to 17.4 s | 1 ms | 30.6 to 31.3 s | 13.4 to 14.4 s |
| 8,000 labels before a paragraph | 218 to 240 ms | 7 to 10 ms | 0.37 to 0.45 s | 0.16 to 0.17 s |
| 8,000 labels before a heading | 0.99 to 1.01 s | 8 to 13 ms | 1.15 to 1.23 s | 0.17 to 0.20 s |

## Changes

- `incrementalRender.ts`: the footnote and bracket expressions no longer end with `\]`; the next character is tested in code, and a start that cannot match is not retried inside the text already read. The `:name:` / `:label:` expression captures to the end of the line.
- `mystInlineTransforms.ts`: each run of consecutive labels is handled once. Icon order, placement, refused labels and heading text are unchanged.
- New cost tests that count what is read, with no clock, and seeded random comparisons with the former code.
- Two requirements gain one scenario each.

## Impacts

No visual change: the same HTML, byte for byte. Every Markdown file of `docs/`, `test/`, `sphinx/`, `examples/` and `skills/` (304 documents, 4 of them cut into chunks) was rendered by the former and the new code, with identical HTML, diagnostics and chunks. Large documents with such lines or label runs show their preview sooner.

## Blast radius

Grade: 2

Shared rendering code that every preview goes through; a plain `git revert` restores the former behaviour, with no data or format change.

## Known gaps

- A long line of `[^` or of `[` still takes seconds to render: the citations rule of the `markdown-it-myst` package (`isUrlContext`) and the `[[target]]` expression of `expandWikiLinks` read it too.
- Two smaller steps of the same shape are left as they are: the search for a closing fence and for `>` in `prepareDollarAmounts`, for documents that hold a `$`.
- On the former code, the label step took 0.2 s and 1 s in these measures, much less than first estimated; the figures above are the measured ones.

## Test plan

- [x] New or changed tests: cost tests with no clock fail on the previous code and pass at f9f3f08; seeded comparisons with the former code pass at f9f3f08
- [x] Requirements: SwRS updated, markers in tests, `just requirements-update` (at f9f3f08)
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md` (at f9f3f08)
- [x] Local gates: `just check` passed at f9f3f08
- [x] Review: approved, committed as f9f3f08
- [x] CI green at f9f3f08

## Internal references

CR-693 `long-line-scans`.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
