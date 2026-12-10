# Merged: issue-sync (part C)

Merged into this CR (part B) on the user's word of 2026-12-10: parts B and C are one CR. Its full folder is in 6-trash/issue-sync.

# A listened issue follows its CR: priority label and one state comment

Part C of the split of the owner's comment-on-an-issue feature (the user's Q34, 2026-12-09); builds on part A (the-owner-s-comment-on-an-issue-starts-a).
# The owner's comment on an issue starts a Griller that answers there

## What the owner wants

The project's owner writes "@chantier ..." in a forge issue (GitHub, later GitLab) and gets, in the issue, an answer from a Griller: analysis, estimate, options, a proposed priority or rejection, then, by further comments, a specification and a launch into the running batch.

- The Chief of Staff turns the listening on issues on or off. It costs forge API calls (rate limit), so it is off until asked.
- The server receives the events, as it does for the CRs today; polling first (a webhook is a separate P1 item).
- The Chief of Staff gets the first "@chantier" of an issue and starts that issue's Griller; it stays subscribed to every "@" in issues except those of an issue with a live Griller.
- Before launching anything, the Chief of Staff checks again that the use case is legal and that the comment's author has the permission.
- Dedicated documentation: a Markdown page on configuring a project, and a reference file in the chantier skill on configuring a project and turning the listening on.
- The design is to be as lean as possible.

The decisions are in `02-answers.md`; where an early answer and a later one differ (Q24 to Q26 against Q6, Q8, Q12), the later one holds.


Its answers are the same as this CR's 02-answers.md.
