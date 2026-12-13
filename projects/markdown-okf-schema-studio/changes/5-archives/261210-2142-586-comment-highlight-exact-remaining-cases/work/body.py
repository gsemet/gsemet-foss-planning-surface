import sys
p = sys.argv[1]
lines = open(p, encoding="utf-8").read().split("\n")
def row(start, new):
    i = next(n for n, l in enumerate(lines) if l.startswith(start))
    lines[i] = new
row("| Words of a footnote definition", "| Words of a footnote definition, also in a quote, an alert, a note or a list item (not a selection from its first character) | a badge at top level, the words that refer to the footnote in a container | exact |")
i = next(n for n, l in enumerate(lines) if l.startswith("| A list item written over two lines"))
lines[i] = lines[i].replace("| whole block | exact, except words under", "| whole list at top level or in a quote (already exact in a note or an alert) | exact, except (for a selection on the page) words under")
lines.insert(i + 1, "| A paragraph that breaks `$…$` math or a `{code}` role over two lines | whole paragraph | exact |")
row("| A paragraph directly followed by", "| A paragraph directly followed by `$$` math | whole block | exact, except, for a selection on the page, in the first paragraph of a definition in a definition list |")
row("| An `<img>` tag on its own line", "| An `<img>` tag on its own line that closes a note, tab, card, dropdown or alert | exact, except: the other tab highlighted in a tab item, about 15px of space under the image right under an HTML comment, and a moved comment in an alert after a fenced code block taking the alert from its first line | exact, no extra space, except the known limits: whole container, a badge, or (a moved comment after raw HTML and a blank line) a badge and about 15px of space |")
row("| A reference link written", "| A reference link written `[URL]` that has a definition, inside a sentence | whole paragraph | exact |")
row("- A passage that is only an", "- A passage that starts on an `<img>` tag closing a note, dropdown, card or tab item can still take the directive from its start, for example after a table, a `***` rule or `$$` math. The previous release does the same; the known limits give the full list.")
row("- Two footnote definition forms", "- An `<img>` tag right under a footnote definition still widens or loses the highlight in several forms, such as a one-token or heading definition. The previous release does the same; the known limits list them.")
i = next(n for n, l in enumerate(lines) if l.startswith('- "Copy as Markdown" of words under'))
lines[i] = '- "Copy as Markdown" still copies more than the selection in two cases, as the previous release does: words under a heading that opens a tight list item copy the heading with its list marker, and a selection in the first paragraph of a definition that `$$` math follows with no blank line copies the whole definition list. The settings page lists both.'
if lines[i-1] == "" and lines[i-2].startswith("- "):
    del lines[i-1]
row("- Where an exact marker would add space", "- Where an exact marker would add space under an image or drop the marker, the comment takes the whole block, as before; after a block of raw HTML and a blank line, a moved comment on the tag alone shows a badge and the image keeps about 15px of space (a known limit).")
open(p, "w", encoding="utf-8", newline="\n").write("\n".join(lines))
