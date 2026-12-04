def replace_between(p, start, end, new):
    s = open(p, encoding="utf-8").read()
    i = s.index(start); j = s.index(end, i)
    open(p, "w", encoding="utf-8", newline="\n").write(s[:i] + new + s[j:])

p = "work/pr-body.md"
s = open(p, encoding="utf-8").read()
i = s.index("- **Worse than `main`**")
j = s.index("takes the\n  whole block; in these three forms it does not.\n", i) + len("takes the\n  whole block; in these three forms it does not.\n")
new = ("- **Worse than `main`**, not fixed: a comment ending on an `<img>` tag that is a block of its own,\n"
       "  last in any directive (note, warning, dropdown, tab item, card and the others) or in a GitHub\n"
       "  alert, can add 14px of space under the image in the preview where something that draws no\n"
       "  paragraph sits beside the image. Seen with: an HTML comment (`<!-- c -->`) or a `$$` block\n"
       "  directly above it; a definition written over two lines directly above it or after it (a link\n"
       "  definition, `[l]:` then `b.md`, or `[l]: b.md` then `\"title\"`; a footnote definition,\n"
       "  `[^1]: first` then `    second`). There may be other such neighbours. The user documentation says\n"
       "  such a passage takes the whole block; in these forms it does not.\n")
open(p, "w", encoding="utf-8", newline="\n").write(s[:i] + new + s[j:])

p = "04-leftovers.md"
replace_between(p, "- A comment ending on a note's or alert's last `<img>`", "- The image-only note and alert forms",
 "- A comment ending on an `<img>` block that is last in any directive or GitHub alert can add 14px\n"
 "  of preview space under it where an HTML comment (`<!-- c -->`) or a `$$` block is directly above\n"
 "  the image, or a definition over two lines is directly above or after it (`[l]:` then `b.md`;\n"
 "  `[l]: b.md` then `\"title\"`; `[^1]: first` then `    second`). There may be other neighbours\n"
 "  (`src/core/comments/inFilePlacement.ts`, rule `endsContainerImage`, about line 297).\n"
 "  `docs/user/review-comments.md` (about line 122), the writing skill (`references/examples.md`,\n"
 "  about line 253) and the REVIEW-226 row say such a passage widens: not so in these forms.\n")
