# CR-693 long-line-scans: proof

Head: the CR's changes over `98d52a9f` (the base), except the times (C8), measured again after the
rebase (head `c0d32648`, base `17f10de5`). One machine, Windows, Node 24.

## Cost tests, no clock (C1 to C5)

`test/core/render/longLineCost.test.ts`, two lengths or two numbers of labels per test.
All six fail on the base source and pass on the head.

| Input | Base, small to large | Head, small to large |
| --- | --- | --- |
| characters tried per character, `[^` line | 102.11 to 202.06 | 3.10 to 3.05 |
| characters tried per character, `:name:` and spaces | 103.50 to 203.50 | 3.00 to 3.00 |
| characters tried per character, `[` line | 301.61 to 601.55 | 5.10 to 5.05 |
| nodes read per label, before a paragraph | 322.58 to 622.54 | 18.13 to 18.07 |
| nodes read per label, before a heading | 1030.05 to 2030.02 | 28.10 to 28.05 |
| nodes read per label, before a list | 321.58 to 621.54 | 15.12 to 15.06 |

The heading of the test has as many text nodes as there are labels. With the heading text read once
per label again (`text ??=` dropped, everything else as at the head), that test alone fails: 428.09 to
828.04 (`work/coder/cost-tests-red-mutant-heading-text.log`). The `:name:` test also checks that the
label is read: a `{ref}` to it cuts the document only then. With the directive name changed in the
expression, that test fails (`work/coder/cost-tests-red-mutant-directive.log`).

## Same results as before (C6)

`test/core/render/scanEquivalence.test.ts`, seeded random inputs against the former code. All pass.

| Scan | Inputs | Matched or labelled | Documents: cuts and link definitions compared |
| --- | --- | --- | --- |
| footnote | 20,000 texts | 2,669 with a footnote | 300: 243 cut, 57 rendered whole |
| `:name:` and `:label:` | 20,000 texts | 4,589 lines with a label | 300: 267 cut, 33 with a label twice |
| bracket texts | 20,000 texts | 2,903 with a bracket text | 300: all cut, 173 definitions given to a chunk |
| anchor icons | 20,000 trees | 14,174 with labels, 13,517 with a row | not a cut |

## Shipped documents and fixtures (C7)

Every `.md` file of `docs/`, `test/`, `sphinx/`, `examples/` and `skills/`: 304 documents (4 cut into
chunks), rendered by the base and the head builds. Identical HTML, diagnostics and chunks; no render refused.

## Times (C8)

Head `c0d32648`, base `origin/main` `17f10de5`, two runs of each build
(`work/coder/measure-scans.js`, `measure-base-17f10de5*.log`, `measure-head-c0d32648*.log`). The
document has 514 lines (518 with the link definition, 8,514 with the labels) and holds the line or the
labels; one warm-up render comes first, so the other lines' chunks are cached. "Scan" is
`splitIntoRenderChunks` for the three lines and `normalizeAnchors` for the labels.

| Input | Scan, base | Scan, head | Whole render, base | Whole render, head |
| --- | --- | --- | --- | --- |
| `[^` 50 KB | 1.06 to 1.25 s | 1 ms | 2.6 to 3.4 s | 1.8 to 1.9 s |
| `[^` 100 KB | 4.1 to 4.3 s | 1 ms | 10.6 to 11.0 s | 6.7 to 7.4 s |
| `:name:` and spaces 50 KB | 1.7 to 2.0 s | 1 ms | 1.7 to 2.0 s | 10 ms or less |
| `:name:` and spaces 100 KB | 7.0 to 8.2 s | 2 ms or less | 7.0 to 8.2 s | 10 ms or less |
| `[` with a link definition 50 KB | 3.9 to 4.0 s | 1 ms | 7.3 to 7.6 s | 3.8 to 4.2 s |
| `[` with a link definition 100 KB | 16.4 to 17.4 s | 1 ms | 30.6 to 31.3 s | 13.4 to 14.4 s |
| 8,000 labels before a paragraph | 218 to 240 ms | 7 to 10 ms | 0.37 to 0.45 s | 0.16 to 0.17 s |
| 8,000 labels before a heading | 0.99 to 1.01 s | 8 to 13 ms | 1.15 to 1.23 s | 0.17 to 0.20 s |

The base times of the label pass are far lower here than in the specification (3.3 s and 7.1 s).
The input was checked: one run of 8,000 consecutive labels and 8,000 icons in the page.

## For the pull request (C9)

A long line of `[^` or of `[` still takes seconds to render. Scans this change leaves as they are:
`isUrlContext` in the markdown-it-myst citations rule, the `[[target]]` expression of `expandWikiLinks`,
`prepareDollarAmounts` and `closingFence`, and the `>` search of `protectedRegionEnd`.

## Requirements (C10)

SwRS-MDOKFSTUDIO-WORK-015 S20 and SwRS-MDOKFSTUDIO-MYST-010 S6 (boundary), tagged on the cost and
comparison tests; `just requirements-lint` passes.
