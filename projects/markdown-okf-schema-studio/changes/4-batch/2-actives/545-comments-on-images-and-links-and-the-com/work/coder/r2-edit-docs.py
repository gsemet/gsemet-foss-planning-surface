import sys
def edit(path, pairs):
    with open(path, encoding="utf-8", newline="") as f:
        s = f.read()
    eol = "\r\n" if "\r\n" in s else "\n"
    for a, b in pairs:
        a, b = a.replace("\n", eol), b.replace("\n", eol)
        assert s.count(a) == 1, (path, a, s.count(a))
        s = s.replace(a, b)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(s)

edit("docs/user/review-comments.md", [
("""`<div>hello world</div>`: it can have no highlight, and its thread then shows a badge. A passage
  that runs from the text before such a block to the text after it highlights the block.
""", """`<div>hello world</div>`: it can have no highlight, and its thread then shows a badge. A passage
  that runs from the text before such a block to the text after it highlights the block.
- A passage that ends on a literal backslash the preview shows at the end of a line, such as `y\`
  at the end of a `list-table` row (`  - y\`).
- A passage that starts or ends in a `list-table` written inside a note, another admonition, a quote
  or an alert (`:::{list-table}` under `::::{note}`, `> :::{list-table}`).
"""),
("""  backslash: `- one\` followed by `- two words`, or `  - y\` followed by `* - two`.
""", """  backslash: `- one\` followed by `- two words`, or `  - y\` followed by `* - two`.
- A web address that touches the text before it, which the preview therefore shows as text and not
  as a link, such as `https://example.com/x` in `See ab_https://example.com/x now`: the highlight
  also takes the underscores before it (`_https://example.com/x`), or the whole word where there is
  none (`abhttps://example.com/x`).
"""),
])

edit("skills/writing-for-markdown-okf-schema-studio/references/examples.md", [
("""- words, or the image, of a tag line that opens a block of raw HTML with words under it
  (`<img src="a.png">` then `caption words` on the next line).
""", """- words, or the image, of a tag line that opens a block of raw HTML with words under it
  (`<img src="a.png">` then `caption words` on the next line);
- a passage that ends on a literal backslash at the end of a line (`  - y\` in a list table);
- a list table written inside a note, another admonition, a quote or an alert.

A web address that touches the text before it (`ab_https://example.com/x`) is not a link: put the
start marker before its underscores, or before the whole word, never between them and the address.
"""),
("""Plain words of such an indented later paragraph take markers right around them, like any words; a
reader""", """Plain words of such an indented later paragraph or heading take markers right around them, like any
words; a reader"""),
])

edit("requirements/tiers/swrs/review-annotations/SwRS-MDOKFSTUDIO-REVIEW-226.md", [
("""| Plain words of a later paragraph of a footnote or definition list indented four spaces or more, such as `    Second plain words here` after `[^1]: The first.` or `: First.` and a blank line, with text before the start marker |""",
 """| Plain words of a later paragraph or heading of a footnote or definition list indented four spaces or more, such as `    Second plain words here` or `    ## Head title` after `[^1]: The first.` or `: First.` and a blank line, with text before the start marker |"""),
("""| A passage that starts at the first character of a footnote definition |""",
 """| A web address that touches the text before it, which the page shows as text and not as a link, such as `https://example.com/x` in `See ab_https://example.com/x now` | A marker beside the address would turn it into a link, so the start marker is before its underscores (the highlight takes `_https://example.com/x`), or before the whole word where there is none (`abhttps://example.com/x`) (known limit) |
| A passage that starts at the first character of a footnote definition |"""),
("""| An end on an `<img>` tag that makes an HTML block of its own, such as `<img src="a.png" alt="alt">` alone on its line at top level, in a quote (`> <img src="a.png" alt="alt">`), a note, an alert or a loose list,""",
 """| An end on an `<img>` tag that makes an HTML block of its own, such as `<img src="a.png" alt="alt">` alone on its line at top level, in a quote (`> <img src="a.png" alt="alt">`), a note, an alert, a loose list or a `list-table` cell (`  - <img src="a.png" alt="alt">`),"""),
("""| Any end | No marker is written""", """| An end on a literal backslash the page shows at the end of a line, such as `y\` at the end of a `list-table` row (`  - y\`) | Block markers surround the whole top-level block: a marker after the backslash would be escaped by it (known limit). Other words of that block take inline markers |
| An end in a `list-table` written inside a note, another admonition, a quote or an alert (`:::{list-table}` under `::::{note}`, `> :::{list-table}`) | Block markers surround the whole top-level block: the page cannot tell which source characters such a selection holds (known limit) |
| Any end | No marker is written"""),
("""a later indented paragraph of a footnote and of a definition list, an `<img>` tag that is a block of its own and words under""",
 """a later indented paragraph and heading of a footnote and of a definition list, an `<img>` tag that is a block of its own, in a `list-table` cell too, a web address glued to the text before it, a `list-table` with a row that ends in a literal backslash and words under"""),
])
