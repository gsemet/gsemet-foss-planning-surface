# Placement trial, 2026-12-21 (Chief of Staff)

Compares each document without markers to the same document with them, in 8 readers: `markdown-it`, `marked`,
`markdown-it-myst`, `markdown-it-py`, cmark-gfm (`cmarkgfm`), mistune, Python-Markdown and MyST-Parser (docutils
pseudo-XML). Not run: Sphinx, mystmd, the GitHub service, Studio.

Limit: the MyST-Parser output is pseudo-XML, which does not show the `simple` class of a list. The HTML must be checked.

- `gen.py`, `js.mjs`, `py.py`, `cmp.py`, `chk.py`: 450 documents, tables without outer pipes; `results-unpiped-table.txt`.
- `gen2.py`, `cmp2.py`: lists, heading, cards, admonitions; `results-forms.txt`.
- `js.mjs <docs> <out> <the repository's package.json>`; `py.py <docs> <out>`.

## Table row without outer pipes, first cell

| Form | Result |
| --- | --- |
| Marker at the start of the line, no pipe added | body row: breaks nearly every reader; header row: breaks cmark-gfm, marked, mistune |
| `\| ` added at the start of that row only | safe in 6 readers; changes mistune and Python-Markdown |
| `\| ` and ` \|` added to that row only | the same |
| Outer pipes added to the whole table | changes no reader that showed a table before (Python-Markdown in a `:::` body and mistune in a list or a quote showed none, and their raw text changes) |
| Marker alone above the row | body row: ends the table in every reader; header row: safe but for Python-Markdown in a quote |
| Marker glued to the row before (the `---` row for the first body row) | changes no reader; the owner refuses this form |

## List item

`- [marker]Inner **bold**` is not like a heading or a cell with pipes: a comment right after `- ` opens an HTML block. The bold text shows as
`**bold**`, and a loose item loses its paragraph. The marker alone after the dash with the text indented on the next line changed no
reader here.
