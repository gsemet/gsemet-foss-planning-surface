# Make edit mode and diagrams cost only what is near the viewport

Priority: P1. Part C of `make-every-edit-cost-follow-the-changed-` (part A), split out by the Chief of Staff on 2026-12-15. **It runs after part A**, on a `main` that holds it. It does not depend on part B (`comment-actions-do-not-render`).

Intent: on a large document, turning edit mode on or off and opening a block should cost what is on screen, not every block of the page. The study CR-592 also saw edit mode take 14 and 32 s to turn off after several commits: this is explained before anything is changed. Diagrams far from the viewport should not delay the reader's actions.

CR-604 already removed the hover restyle and the rebuild of the table handles, and #706 already draws near diagrams first. This change takes only what they leave, with the figures measured before and after.
