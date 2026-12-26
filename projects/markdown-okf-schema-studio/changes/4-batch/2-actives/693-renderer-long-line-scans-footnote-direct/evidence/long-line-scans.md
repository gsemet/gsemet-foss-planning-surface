# CR-693 long-line-scans: proof

Head: the CR's changes over `98d52a9f` (the base). One machine, Windows, Node 24.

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

A 260-line document holding the line or the labels, two runs of each build. "Scan" is
`splitIntoRenderChunks` for the three lines and `normalizeAnchors` for the labels.

| Input | Scan, base | Scan, head | Whole render, base | Whole render, head |
| --- | --- | --- | --- | --- |
| `[^` 50 KB | 0.84 to 1.45 s | 1 ms | 2.2 to 4.6 s | 1.9 to 3.0 s |
| `[^` 100 KB | 3.5 to 4.3 s | 1 ms | 9.2 to 9.4 s | 5.1 to 5.6 s |
| `:name:` and spaces 50 KB | 1.4 to 1.6 s | 1 ms | 1.4 to 1.6 s | 10 ms or less |
| `:name:` and spaces 100 KB | 5.7 to 6.7 s | 1 ms or less | 5.7 to 6.7 s | 10 ms or less |
| `[` with a link definition 50 KB | 2.9 to 3.6 s | 1 ms | 5.5 to 6.4 s | 2.7 to 2.8 s |
| `[` with a link definition 100 KB | 12.3 to 13.1 s | 1 ms | 24.4 to 25.2 s | 10.6 to 12.3 s |
| 8,000 labels before a paragraph | 164 to 166 ms | 6 ms | 3.0 s | 2.8 s |
| 8,000 labels before a heading | 749 to 897 ms | 7 ms | 3.6 to 3.8 s | 2.9 s |

The base times of the label pass are far lower here than in the specification (3.3 s and 7.1 s).
The input was checked: one run of 8,000 consecutive labels and 8,000 icons in the page.

## For the pull request (C9)

A long line of `[^` or of `[` still takes seconds to render. Scans this change leaves as they are:
`isUrlContext` in the markdown-it-myst citations rule, the `[[target]]` expression of `expandWikiLinks`,
`prepareDollarAmounts` and `closingFence`, and the `>` search of `protectedRegionEnd`.

## Requirements (C10)

SwRS-MDOKFSTUDIO-WORK-015 S20 and SwRS-MDOKFSTUDIO-MYST-010 S6 (boundary), tagged on the cost and
comparison tests; `just requirements-lint` passes.
