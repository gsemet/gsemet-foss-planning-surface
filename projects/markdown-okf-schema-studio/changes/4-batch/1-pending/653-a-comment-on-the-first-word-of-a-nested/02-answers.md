# Answers

Short name: `nested-first-word`

Destination: running batch batch-16.

Owner, 2026-12-21: "Reproduit et fait fixer". No grill; the specification starts with the reproduction.

## The owner's answers to the spec's questions (2026-12-21)

- Q1: NO paragraph break for other readers. Compatibility with other Markdown readers (GitHub and the like) is what matters; Studio's own rendering is ours and may change. So the start marker stays **inline on the same line, right before the word**, as for a heading (`## <!-- COMMENT:t_x:start -->Title<!-- COMMENT:t_x:end -->`), also for the first word of an admonition or card body (`<!-- COMMENT:t_x:start -->Inner<!-- COMMENT:t_x:end --> text.` on the body's first line). Where the Studio renderer then shows a different page (the finding of the probe), change the renderer to hide the marker, not the placement. Requirement 046 S4 is kept for other readers' pages: no extra paragraph, no moved text.
- Q2 (Chief of Staff, follows from Q1): GitHub alerts are included, with the same inline marker, since the plain reader's page does not change.
- Q3 (Chief of Staff): CFM specification: a new version if 0.1 is already published (check the git tags and the changelog), else an edit of 0.1.

Destination: running batch batch-16. Order: after consecutive-comments-orphan-existing-thread (CR-652), before edge-to-block-start.

## Later owner messages replace the "inline at the start of the line" form above (2026-12-21)

- A line must never start with the start marker followed by text (an HTML block would break a plain reader's Markdown on that line). A line holding only the start marker is accepted where the measures show no plain reader's page changes. For a plain paragraph: a blank line, then the marker alone on its line, then the paragraph.
- Intensive trials with several parsers; a place that changes one parser's output for a block kind is not used for it.

## Settled by the Chief of Staff, run 2 (2026-12-21)

- Q2: a place is refused only when it changes a reader that the end marker leaves unchanged.
- Q3: yes, a comment on a title word may go around that word.
- Q4: yes, an accepted limit (already true today for a comment in a heading).
- Q5: yes, CR-652 keeps its edit of CFM 0.1 and 0.2 starts from that text.
- Q1 goes to the owner.

- Q1 (owner, 2026-12-21): NO. No new marker form, no place that changes a reader page. Where no safe place exists, the marker keeps its present place and Studio resolves the start on the reading side.

## Settled by the Chief of Staff, run 3 (2026-12-21), the spec's three questions, on its recommendations

- Q1: yes, a new comment may use another safe place of the existing form (end of the first card's text); the cost, deleting the neighbouring text by hand also deletes the start marker, is accepted.
- Q2: yes, the highlight may include the title when a titled admonition has no text line before it.
- Q3: no, a hand-written marker before a titled container does not include the title; CFM 0.2 says so.
- Accepted limit: a top-level paragraph right after `:::` with no blank line still refuses the comment.
