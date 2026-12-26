# Answers

Short name: `linear-scans`

Destination: running batch batch-16.
The owner (2026-12-25, Griller session "revue perf et sécurité"), verbatim, on the lot of corrections the review recommended (this item is one of them): "ok pour 2 , a griller tout de suite et mettre dans le batch"

No question to the owner: nothing here changes what the user sees.

Routine points (Griller):

1. Same HTML on every document, byte for byte: the change is in the cost of the two scans only.
2. One test per scan that fails on the old code and does not depend on the clock or on the load of the machine (CR-666 counted steps; CR-678 removed the time-dependent checks).
3. The pull request gives the measures before and after for the sizes of the request (2 000, 4 000 and 8 000 labels; one line of 50, 100 and 200 KB).
4. Out, each named in the pull request as not done: the upstream scans of `markdown-it-myst` on one long line, the footnote tail, the stack overflow on thousands of unclosed tags.
5. A neighbouring scan of the same shape found on the way is reported, not fixed here.

Spec critic: not due (two scans, same output, tests that fail on the old code).

Griller (2026-12-25), on the specification:

- Reviewed against the five points: nothing dropped, nothing invented.
- Correction of routine point 2: the tests CR-666 shipped (`test/core/render/linearScans.test.ts`) have limits in milliseconds; the model of a test with no clock is CR-668 (`test/core/comments/inFileReadCost.test.ts`), as the specification says. The decision stands: no clock.
- The four neighbouring scans the writer found (`FOOTNOTE_SYNTAX`, `DIRECTIVE_NAME_OR_LABEL`, `BRACKET_TEXT`, `normalizeAnchors`) are reported in the pull request of this change and filed as the inbox item `renderer-long-line-scans-footnote-directive-bracket`, not grilled, with no destination.

