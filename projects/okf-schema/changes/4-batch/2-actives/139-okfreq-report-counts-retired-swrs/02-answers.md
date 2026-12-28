# Answers: the okfreq reports leave out retired SwRS and see the tests of exempt ones

The user, 2026-12-28, in the thread of Markdown OKF-Schema Studio, to the question "Le rapport de traçabilité montre GFM-001 (et PREVIEW-001) sans couverture. La cause est dans okfreq : il compte les exigences retirées. Comment corriger ?": "Corriger okfreq".
The user, 2026-12-28, here: the release is made only when the P1 backlog and the inbox are finished. This request is in the inbox, so it ships before the release.
Destination: running batch batch-05.

Settled by the Chief of Staff (technical, each to correct if the code says otherwise):
- The JSON and Markdown reports leave retired requirements out of the coverage, as the HTML pages already do.
- In the two old coverage modes, an exempt SwRS that has a counting test is covered. This is the second defect that Studio reported; it is in the same function.
- An exempt SwRS with no test stays "missing" in the two old modes, as documented. Changing that would be a new rule, not asked.
- Report format 3 stays.
- Lands after CR-138, which changes `okfreq/core.py`, `okfreq-cli.md` and `CHANGELOG.md`.
- The narrow crash that CR-138's last round added (file name that is not valid Unicode) is fixed here: one line, before the release.

Spec critic: no: the expected result is what the HTML pages already show.

Specification final, 2026-12-28: no open question.
