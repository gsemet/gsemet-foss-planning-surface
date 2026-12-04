# Left to fix after pull request 607

Written 2026-12-04 when the owner cut the work short. The Driver completes this list, with source
text, in its hand-back. Re-check each against what is merged.

Known before the cut:
- Highlight wider than the selected text, also on `main`, no image or URL: a quoted table in a later
  part; a pipe-less table opening a list item; a line under a heading opening a list item; a paragraph
  glued to `$$` (round 5 and 6 may have fixed some).
- First words after a `(target)=` marker still widen (round 5 review; round 6 may have fixed it).
- A plain Markdown reader shows a comment marker in a later paragraph of a footnote or definition
  list (ruled limit).
- A one-token footnote definition followed only by a title widens (ruled limit).
- Every placement the cut returns to `main`'s behaviour (to be listed by the Driver).

Follow-up item: `1-inbox/comment-highlight-older-widenings-left-a`.
