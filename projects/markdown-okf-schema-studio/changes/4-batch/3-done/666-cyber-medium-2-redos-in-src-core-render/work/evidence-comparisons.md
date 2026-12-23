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

# Large pseudo-random comparison, base build against head build

Script: `scratch/differential.cjs` (not a test of the repository). Each section stops at its input count or its 18 s budget. Helpers the base does not export are compared with the former expressions.

```text
dollar spans	inputs 1000000	matching 688969	different 0
div admonition	inputs 1000000	matching 78666	different 0
object on one line	inputs 134306	matching 134306	different 0
data cell	inputs 1000000	matching 118184	different 0
explicit title	inputs 1000000	matching 276226	different 0
ATX heading	inputs 1000000	matching 203510	different 0
heading id, links, marks	inputs 1000000	matching 813590	different 0
lone context tag	inputs 1000000	matching 243117	different 0
tag lines	inputs 1000000	matching 438040	different 0
one-block <details> body	inputs 2000000	matching 527534	different 0
<details> head	inputs 2000000	matching 66938	different 0
sibling lists of <details>, <kbd>, <span>	inputs 300000	matching 222213	different 0
documents with a comment thread	inputs 20000	matching 20000	different 0
glob patterns, 6 names each	inputs 400000	matching 250230	different 0
no difference
```
