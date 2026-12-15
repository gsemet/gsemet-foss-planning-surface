# Make comment actions not render the document

Priority: P1. Part B of `make-every-edit-cost-follow-the-changed-` (part A), split out by the Chief of Staff on 2026-12-15. **It runs after part A**, on a `main` that holds it.

Intent: on a large document, saving a comment, replying, resolving, reopening or deleting should show its result at once. CR-602 made these actions send only the thread data in most cases, but two cases still render the whole document: a comment created under a `conf.py` that enables MyST extensions, and a diagnostic on or below the first changed line. This change removes both, with the figures measured before and after.

The other cases that still render today stay as they are. The figures come from the performance study CR-592 and from CR-602.
