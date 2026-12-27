# C8: times before and after

One Windows 11 machine, Node 24.22.2, 2026-12-27. "Before" is the compiled code of commit 788afd91
(the base of this change, CR-693 included) with its patches; "after" is the change. Each figure is the
median of three runs, each in a fresh process (the renderer keeps what it has rendered).

- Line `[^` and `[`: the unit repeated up to 50 000 or 100 000 characters.
- Line "key": `[@`, a citation key of 50 000 or 100 000 letters, a line break, ` b]`.
- Whole render: `renderMyst` of a 260-line document holding the line, after a warm-up of other text.
- Scans alone: `expandWikiLinks` on the line as one text; `markdown-it` parse of the line with the
  citations rule of `markdown-it-myst`, and without it (the parser alone, for reference).

| Line | Size | Build | Whole render | Wiki link search | Parse with citations rule | Parse without it |
| --- | --- | --- | --- | --- | --- | --- |
| `[^` | 50 KB | before | 1.4 s | - | 1.4 s | 57 ms |
| `[^` | 50 KB | after | 164 ms | - | 89 ms | 59 ms |
| `[^` | 100 KB | before | 5.0 s | - | 5.0 s | 88 ms |
| `[^` | 100 KB | after | 227 ms | - | 175 ms | 93 ms |
| `[` | 50 KB | before | 2.9 s | 1.4 s | 1.4 s | 49 ms |
| `[` | 50 KB | after | 168 ms | 0.1 ms | 99 ms | 45 ms |
| `[` | 100 KB | before | 10.8 s | 5.6 s | 4.9 s | 86 ms |
| `[` | 100 KB | after | 216 ms | 0.1 ms | 193 ms | 103 ms |
| key | 50 KB | before | 5.6 s | - | 5.5 s | 2.6 ms |
| key | 50 KB | after | 121 ms | - | 5.2 ms | 1.4 ms |
| key | 100 KB | before | 24.5 s | - | 22.2 s | 5.5 ms |
| key | 100 KB | after | 124 ms | - | 6.9 ms | 2.1 ms |

No test depends on these figures. The script is `work/scratch/measure.mjs`.

## What stays slow

After the change, the time of a long line of brackets grows in proportion to the line and is mostly
the Markdown parser. Parse with the citations rule, then without it, best of three:

| Line | 50 KB | 100 KB | 200 KB | 400 KB |
| --- | --- | --- | --- | --- |
| `[^` | 119 / 65 ms | 270 / 136 ms | 519 / 282 ms | 1149 / 734 ms |
| `[` | 169 / 94 ms | 376 / 152 ms | 559 / 265 ms | 1152 / 601 ms |
| `[@a ` | 119 / 52 ms | 238 / 103 ms | 474 / 207 ms | 966 / 429 ms |
