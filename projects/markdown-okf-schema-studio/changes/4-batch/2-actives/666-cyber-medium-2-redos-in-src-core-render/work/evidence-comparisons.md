# Seeded comparison tests: inputs and matches

| comparison (test file) | inputs | matches |
| --- | --- | --- |
| line of a math span (scanEquivalence) | 600 blocks, 4 spans asked each | 804 spans found |
| HTML admonition | 3000 | 400 admonitions |
| object on one line | 300 | 231 written on several lines |
| number in a data cell | 2000 | 339 numbers |
| toctree explicit title | 3000 | 872 with a title |
| ATX heading | 3000 | 564 headings |
| heading id, links and marks | 4000 | 3087 changed |
| lone context tag | 3000 | 1115 made literal |
| body of a one-block `<details>` | 3000 | 856 with a body |
| pairing of opening and closing tag blocks | 3000 | 1823 wrap something |
| tag lines of HTML blocks (htmlTagLines) | 500 pairs of blocks | 1314 line pairs |
| toctree glob (documentGlob) | 34110 pattern and name pairs | 10781 names match |

All equal to the former expression or loop kept in the test.

# Rendered HTML of the Markdown of the repository, base against head

Script: `scratch/compare-html.cjs` (HTML and diagnostics of `renderMyst`, includes and toctree globs read from disk).

```text
documents compared: 1065 {"docs":136,"requirements":774,"skills":6,"test":149}
bytes of HTML and diagnostics compared: 9867208
renders that threw: 0
different: 0
```
