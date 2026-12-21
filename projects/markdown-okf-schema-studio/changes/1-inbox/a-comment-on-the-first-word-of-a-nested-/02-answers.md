# Answers

Short name: `nested-first-word`

Destination: running batch batch-16.

Owner, 2026-12-21: "Reproduit et fait fixer". No grill; the specification starts with the reproduction.

## The owner's answers to the spec's questions (2026-12-21)

- Q1: NO paragraph break for other readers. Compatibility with other Markdown readers (GitHub and the like) is what matters; Studio's own rendering is ours and may change. So the start marker stays **inline on the same line, right before the word**, as for a heading (`## <!-- COMMENT:t_x:start -->Title<!-- COMMENT:t_x:end -->`), also for the first word of an admonition or card body (`<!-- COMMENT:t_x:start -->Inner<!-- COMMENT:t_x:end --> text.` on the body's first line). Where the Studio renderer then shows a different page (the finding of the probe), change the renderer to hide the marker, not the placement. Requirement 046 S4 is kept for other readers' pages: no extra paragraph, no moved text.
- Q2 (Chief of Staff, follows from Q1): GitHub alerts are included, with the same inline marker, since the plain reader's page does not change.
- Q3 (Chief of Staff): CFM specification: a new version if 0.1 is already published (check the git tags and the changelog), else an edit of 0.1.

Destination: running batch batch-16. Order: after consecutive-comments-orphan-existing-thread (CR-652), before edge-to-block-start.
