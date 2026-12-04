def edit(p, pairs):
    s = open(p, encoding="utf-8").read()
    for old, new in pairs:
        assert s.count(old) == 1, (p, old)
        s = s.replace(old, new)
    open(p, "w", encoding="utf-8", newline="\n").write(s)

edit("work/pr-body.md", [
 ('  `<img>` in a list inside an alert keeps its source line.\n' if False else 'Other limits:\n\n',
  'Other limits:\n\n- **Worse than `main`**, not fixed: a comment ending on the `<img>` that is the last content of a\n  note or an alert adds 14px of space under the image in the preview, when an HTML comment\n  (`<!-- c -->`) or a `$$` block is directly above the image, or when a link definition written over\n  two lines (`[l]:`, then `b.md`) follows it. The user documentation says such a passage takes the\n  whole block; in these three forms it does not.\n'),
])
s = open("work/pr-body.md", encoding="utf-8").read()
old = "markers around raw `<img>` tags leave the rendered page unchanged"
assert s.count(old) == 1
s = s.replace(old, "markers around raw `<img>` tags leave the rendered page unchanged (except as in\n  Known gaps, \"Worse than `main`\")")
open("work/pr-body.md", "w", encoding="utf-8", newline="\n").write(s)

edit("04-leftovers.md", [
 ("## Limits kept from before the cut (also on `main`)\n",
  "- A selection that ends on an `<img>` tag that is a block of its own and is the last content of a\n  directive or a GitHub alert (`:::{note}`, `words first`, a blank line,\n  `<img src=\"a.png\" alt=\"alt\">`, `:::`): round 8, verifier claim S1.\n- A table in a later indented part of a footnote or definition list\n  (`    | cell words | y |` after `[^1]: First.` and a blank line).\n- A paragraph, heading or list item whose last line ends in a literal backslash\n  (`some plain words here\`, then `<div>raw</div>`).\n\n## Still worse than `main` (round 8 review; no round left)\n\n- A comment ending on a note's or alert's last `<img>` adds 14px of preview space under it when\n  `<!-- c -->` or a `$$` block is directly above the image, or a two-line link definition (`[l]:`,\n  `b.md`) follows it (`src/core/comments/inFilePlacement.ts`, rule `endsContainerImage`, about\n  line 297). `docs/user/review-comments.md` (about line 122), the writing skill\n  (`references/examples.md`, about line 253) and the REVIEW-226 row say such a passage widens: not\n  so in these forms (a two-line definition for the SwRS row).\n- The image-only note and alert forms have no test row of their own.\n\n## Limits kept from before the cut (also on `main`)\n"),
])
