## Summary

One very long line, or thousands of `(label)=` lines in a row, delayed the preview by seconds: four steps of the renderer took a time that grows with the square of the length. They now take a time proportional to the text. The rendered HTML, and the places where a large document is cut into chunks, are unchanged.

The gain differs by input. A line of spaces after `:name:` becomes instant. Long lines of `[^` or `[` render about twice as fast, but still take seconds, because other steps read the same line (see Known gaps).

## Deliverables

| Step | Before | After |
| --- | --- | --- |
| Look for a footnote (`[^name]`) in the whole document | each `[^` read the rest of the line | one pass |
| Read `:name:` / `:label:` of a line | each space of a long run read the rest of the run again | one pass |
| Find bracket texts for link definitions | each `[` read up to the next `]` | one pass |
| Place anchor icons before the block after a run of labels | the run was walked once per label | once per run |

The times of each step and of the whole render, measured on one machine (Windows, Node 24) on a 260-line document that holds the line or the labels, two runs of each build:

| Input | Step, before | Step, after | Whole render, before | Whole render, after |
| --- | --- | --- | --- | --- |
| `[^` 50 KB | 0.84 to 1.45 s | 1 ms | 2.2 to 4.6 s | 1.9 to 3.0 s |
| `[^` 100 KB | 3.5 to 4.3 s | 1 ms | 9.2 to 9.4 s | 5.1 to 5.6 s |
| `:name:` and spaces 50 KB | 1.4 to 1.6 s | 1 ms | 1.4 to 1.6 s | 10 ms or less |
| `:name:` and spaces 100 KB | 5.7 to 6.7 s | 1 ms or less | 5.7 to 6.7 s | 10 ms or less |
| `[` with a link definition 50 KB | 2.9 to 3.6 s | 1 ms | 5.5 to 6.4 s | 2.7 to 2.8 s |
| `[` with a link definition 100 KB | 12.3 to 13.1 s | 1 ms | 24.4 to 25.2 s | 10.6 to 12.3 s |
| 8,000 labels before a paragraph | 164 to 166 ms | 6 ms | 3.0 s | 2.8 s |
| 8,000 labels before a heading | 749 to 897 ms | 7 ms | 3.6 to 3.8 s | 2.9 s |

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
- On the former code, the label step took 0.2 s and 0.8 s in these measures, much less than first estimated; the figures above are the measured ones.

## Test plan

- [x] New or changed tests: cost tests with no clock fail on the previous code and pass at bfe1290; seeded comparisons with the former code pass at bfe1290
- [x] Requirements: SwRS updated, markers in tests, `just requirements-update` (at bfe1290)
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md` (at bfe1290)
- [x] Local gates: `just check` passed at bfe1290
- [x] Review: approved, committed as bfe1290
- [ ] CI green

## Internal references

CR-693 `long-line-scans`.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
