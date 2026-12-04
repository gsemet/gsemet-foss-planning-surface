import sys
from pathlib import Path

root = Path(sys.argv[1])
path = root / "requirements/tiers/swrs/review-annotations/SwRS-MDOKFSTUDIO-REVIEW-226.md"
raw = path.read_bytes()
eol = "\r\n" if b"\r\n" in raw else "\n"
lines = raw.decode("utf-8").split(eol)


def at(prefix: str) -> int:
    found = [i for i, line in enumerate(lines) if line.startswith(prefix)]
    assert len(found) == 1, (prefix, found)
    return found[0]


def replace(prefix: str, *new: str) -> None:
    i = at(prefix)
    lines[i:i + 1] = list(new)


replace(
    "| Words of a footnote definition, or of a line after the first",
    "| Words of a footnote definition, or of a line after the first of a list item, a tight one included | The markers surround those words |",
    "| Plain words of a later paragraph of a footnote or definition list indented four spaces or more, such as `    Second plain words here` after `[^1]: The first.` or `: First.` and a blank line, with text before the start marker | The markers surround exactly those words wherever the page is unchanged. A plain reader shows that paragraph as code, markers included (known limit) |",
    "| A passage that starts at the first character of such a later paragraph | The start marker is at the end of the line of text before it. Where that line is a footnote definition whose whole text is one token (`[^1]: First.`), the start widens to the top-level block, and the highlight also takes what the page shows above the definition's later words, the footnotes heading included (known limit) |",
)
replace(
    "| Such a passage after a line that ends in a literal backslash",
    "| Such a passage after a line that ends in a literal backslash, which the page shows: a list item (`- one\\` then `- two words`) or a row or cell of a `list-table` (`  - y\\` then `* - two`) | The start marker is before that backslash, and the highlight also takes it (known limit) |",
)
replace(
    "| An image or a URL in a later paragraph of a footnote or definition list",
    "| An end on an image, a URL or an `<img>` tag in a later paragraph of a footnote or definition list indented four spaces or more, such as `    See ![alt](a.png) now`, `    See https://example.com/x now` or `    <img src=\"a.png\">` after `[^1]: First.` or `: First.` and a blank line | Block markers surround the whole top-level block (known limit): in a footnote a passage inside it shows a badge, a definition list is highlighted whole. A passage that only runs over the image or URL, with both ends in words, takes inline markers |",
)
i = at("| Plain words in such a later paragraph")
del lines[i]
replace(
    "| An end in words under a tag line",
    "| An end in words under a tag line that opens a block of raw HTML, where the page would drop an inline marker, such as `caption words` on the line under `<img src=\"a.png\">` or under `- <span>`, or an end on the image of such a tag line that has words under it | Block markers surround the whole top-level block, never inline markers inside the block of raw HTML (known limit) |",
)
replace(
    "| An end in a footnote definition whose whole text is one token",
    "| An end in a footnote definition whose whole text is one token with no space, such as `[^1]: ![alt](a.png)`, `[^1]: <https://example.com/x>`, `[^1]: https://example.com/x`, `[^1]: <img src=\"a.png\" alt=\"alt\">` or `[^1]: Word.`, or one such token followed only by a title in parentheses or quotes (on its line, the next line or over two lines), such as `[^1]: See (accessed today)`, `[^1]: See \"accessed today\"` or `[^1]: https://e.org/x (accessed today)`, which a plain reader reads as a link reference definition: a marker beside either would change what that reader shows | Block markers surround the whole top-level block (known limit): a quote, a list or a note around the definition is taken in whole; at top level the definition, with the definition lines under it with no blank line. The definition's own text is not highlighted: with both ends in it the thread shows a badge, or in a quote, a list or a note the highlight is on that block's other content |",
)
replace(
    "| An end in an `<img>` tag that makes an HTML block of its own",
    "| An end on an `<img>` tag that makes an HTML block of its own, such as `<img src=\"a.png\" alt=\"alt\">` alone on its line at top level, in a quote (`> <img src=\"a.png\" alt=\"alt\">`), a note, an alert or a loose list, two such tags that the page shows in one paragraph included | Its marker goes just outside the tag, on its line or on a line of its own after it, and the highlight covers the selected content only; the page shows the same elements. The two rows above hold the exceptions |",
)
replace(
    "| Any end |",
    "| Any end | No marker is written in the front matter, nor before the content of a line that starts a block, except the line of an `<img>` tag that makes an HTML block of its own, which stays one |",
)
replace(
    "| A thread block | Nothing;",
    "| A thread block | Nothing; neither it nor a marker is offered as a block in edit mode |",
    "| A block or a table cell that holds markers, opened in its editor | The editor shows the source, markers included, such as `<!-- COMMENT:t_1a2b3c4d:start -->week 3<!-- COMMENT:t_1a2b3c4d:end -->` in a cell (known limit) |",
)
replace(
    "- Method: test/core/comments/inFilePlacement.test.ts",
    "- Method: test/core/comments/inFilePlacement.test.ts, test/core/render/commentMarkers.test.ts, test/page/modules/commentCompose.test.ts, test/page/modules/markdownTable.test.ts (markers kept by the table editor) and test/page/commentInContainerInChromium.test.ts (a selection in a pipe cell, over two cells, at the first word of a note and of a list item, after a hard break, inside a code span, a role or inline math, around an image in a cell, alone in a list item, linked or centred, around an autolink and a bare URL, after other markup, in a wrapped tight item, a table without outer pipes, a quoted table, a footnote definition, a later indented paragraph of a footnote and of a definition list, an `<img>` tag that is a block of its own and words under a tag line that opens a block of raw HTML, written and highlighted in Chromium), test/page/modules/commentDocumentThreads.test.ts (the highlight of an image).",
)
path.write_bytes(eol.join(lines).encode("utf-8"))
print("ok")
