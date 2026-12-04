import sys, pathlib
p = pathlib.Path(sys.argv[1])
t = p.read_text(encoding="utf-8")
old85 = "| A passage whose source offset is not found, or would fall in a code span, a link destination, a role, an HTML tag or math | That end widens to its whole top-level block |\n"
old86 = "| Such an end in a table cell, a list item or an admonition line (in a code span, a role, inline math, an image's alternative text or an autolink) | Known limit, pending the steering session's decision: that end widens to the whole table, list or admonition, and so does its highlight, against the rule that a selection there highlights exactly the selected text |\n"
new = ("| An end inside a code span, a role or inline math, in a paragraph, a heading, a table cell, a list item or an admonition line | Its marker goes just outside the whole construct, never inside it, and the highlight covers the whole construct |\n"
       "| A passage whose source offset is not found, or would fall in a link destination, an HTML tag, an image's alternative text or an autolink | That end widens to its whole top-level block (the whole table, list or admonition for such an end in a cell, an item or an admonition line), and so does its highlight (known limit) |\n")
assert old85 in t and old86 in t
t = t.replace(old85 + old86, new)
old84 = "| Words inside a directive fenced with backticks (`` ```{note} ``, `` ```{list-table} ``) | The markers stay inline, as for a colon fence; a reader without MyST shows that fence as a code block, markers included (known limit) |\n"
assert old84 in t
t = t.replace(old84, "")
t = t.replace("- AND rendered by a plain reader (markdown-it's default preset: CommonMark with GitHub tables, HTML on), the page without the marker comments is the same and no `COMMENT:` text shows, except inside a directive fenced with backticks, which such a reader shows as code\n",
 "- AND rendered by a plain reader (markdown-it's default preset: CommonMark with GitHub tables, HTML on), the page without the marker comments is the same and no `COMMENT:` text shows\n"
 "- AND words inside a directive fenced with backticks (`` ```{note} ``, `` ```{list-table} ``) take inline markers around exactly the selection, as in a colon fence: a plain reader shows that fence as a code block, markers included (known limit)\n")
t = t.replace("title: An end that takes no inline marker widens to its block", "title: An end in a construct, or that takes no inline marker")
t = t.replace("### Scenario S2 (boundary): An end that takes no inline marker widens to its block", "### Scenario S2 (boundary): An end in a construct, or that takes no inline marker")
t = t.replace("widening an end to its whole\n  top-level block where no inline marker fits,", "writing an end inside a code span,\n  a role or inline math just outside that construct, widening an end to its\n  whole top-level block where no inline marker fits,")
t = t.replace("hidden marker elements, widening an end to its whole top-level block where no inline marker fits,", "hidden marker elements, writing an end inside a code span, a role or inline math just outside that construct, widening an end to its whole top-level block where no inline marker fits,")
t = t.replace("at the first word of a note and of a list item, after a hard break, written and highlighted in Chromium)", "at the first word of a note and of a list item, after a hard break, inside a code span, a role or inline math, written and highlighted in Chromium)")
p.write_text(t, encoding="utf-8")
