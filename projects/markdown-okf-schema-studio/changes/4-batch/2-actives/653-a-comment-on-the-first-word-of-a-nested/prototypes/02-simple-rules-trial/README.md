# Simple rules trial, 2026-12-21 (Griller)

30 short documents, 63 marked variants, first word of a block, LF only. Each page is compared as HTML, classes included,
with the page of the document without markers.

Readers (11): `markdown-it`, `marked`, `markdown-it-myst`, mystmd's `myst-parser` 1.8.1, `remark-gfm`, `markdown-it-py`, cmark-gfm
(`cmarkgfm`), mistune, Python-Markdown, MyST-Parser 5.2.0 (docutils HTML) and Sphinx 9.1.1 with the real `sphinx-design`.
The GitHub service was asked for 12 of the 30 documents (`results-github.txt`, issue mode, where a line end shows as `<br>`).
Not run: Studio, a published Sphinx theme, CRLF, pandoc.

## What it adds to the first trial

- **Marker alone after the dash, text on the next line:** GitHub and every plain reader unchanged. MyST-Parser and Sphinx drop the list's class
  `simple` (Sphinx's basic CSS uses it to remove the space between items). mystmd adds an empty paragraph in a loose list. The first trial
  said "no reader" because it compared pseudo-XML.
- **Inline after the dash:** 10 of 11 readers change; GitHub shows `**bold**` with its asterisks.
- **Task item:** inline after `[x] ` changes no reader and not GitHub. The marker alone after the box adds a `<br>` on GitHub in issue mode.
- **Item that starts with bold text:** inside the bold, `- **[marker]Inner...`, changes no reader.
- **Marker alone inside a container** (`:::`), just above the text: no change in mystmd (cards and tabs excepted), MyST-Parser and Sphinx, no
  Sphinx warning for the second card. The readers that do not know `:::`, GitHub included, show one more paragraph break in the raw `:::` text.
- The same after a blank line in the container: no change anywhere.
- **GitHub alert, marker alone under `> [!NOTE]`:** GitHub itself is unchanged; the readers that do not know alerts split the paragraph.
- **Table without outer pipes, pipes added to the whole table:** no change anywhere, header row included.
- The first trial's "glued" row for a table put the marker at the end of the header row for the first body row, not on the `---` row. On the
  `---` row it breaks every reader (`results.txt`).

## Run

`gen.py <docs>`; `js.mjs <docs> <out> <repository package.json> <package.json with remark and myst-parser>`;
`py.py <docs> <out> <work folder> parsers|sphinx` (Python 3.12, both halves can run at once); `cmp.py <docs> <results...>`; `github.py <docs> <out>`.

## Second pass: a place with no effect at all

`gen-zero.py`, `results-zero.txt` (same 11 readers); `results-list-themes.txt` (list height in Chromium, six Sphinx themes);
`results-github-container.txt` and `results-github-numbered-list.txt` (GitHub, file and issue modes).

- Second untitled card, or a block touching the text before: only the end of the text before (glued) changes nothing. On the opening line, Sphinx (card) or
  mystmd (note) changes. Above the card, after a blank line, no page changes but the real `sphinx-design` warns.
- Second titled card: the end of its own title line changes nothing beyond the end marker. For a titled admonition it changes MyST-Parser and Sphinx.
- Table without pipes: Python-Markdown in a `:::` body and mistune in a list or a quote show no table, and their raw text gets the pipes.
