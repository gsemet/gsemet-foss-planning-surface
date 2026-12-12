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
