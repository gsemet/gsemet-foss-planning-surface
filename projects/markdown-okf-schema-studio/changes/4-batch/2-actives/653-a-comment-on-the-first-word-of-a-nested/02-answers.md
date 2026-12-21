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

## The owner's answers to the third specification's questions (2026-12-21)

They refuse the glued form (the marker at the end of the previous text). Their words, then what the Chief of Staff measured after
(`prototypes/01-placement-trial/`). Nothing here is final: the design is settled in the dedicated grill, CR-653 is held until then (order O-6).

- Q1, later list items: "evidemment que non il faut pas le faire on est dans le meme cas qu un titre, ou un item de list ou d dans un tableau: il y a un element de syntax qui est au debut de la ligne, donc pas la peine de faire un retour a la ligne". So: inline after the list mark.
  **Measured conflict:** right after `- ` the marker opens an HTML block; bold text shows as `**bold**` on GitHub's engine. To take back to the owner, with the form "marker alone after the dash, text on the next line".
- Q2, block touching the one before: "oui il faut rajouter une ligne vide avant le premier commentaire".
  **Measured:** readers that do not know `:::` then show two paragraphs instead of one.
- Q3, second untitled card: the marker goes alone on its line **inside** the card, as its first body line ("pourquoi tu cherches compliqué ?").
  **Measured:** no Sphinx warning is expected there, not run; readers that do not know `:::` show two paragraphs instead of one.
- Q4, first cell of a table row without outer pipes: "CA c est le vrai cas a etudier en detail. trouve moi des options". Options measured in the trial's README.
- Q5 and Q6: not answered.
- Then: "il faut que tu bloques 653 tant qu on a pas ce design propre. tu vas lancer un griller dedier et tu vas lui me faire donner des EXAMPLES riches et varie pour que lon mette au propre tout ca".

## Dedicated grill (Griller, 2026-12-21)

Measures: `prototypes/02-simple-rules-trial/`. Candidate rules shown to the owner: a line that opens with a syntax sign takes the marker
inline after it; a line that opens with text takes it alone on the line above, in the same block.

- nested-first-word-Q7 (marker inside a `:::` block, just above the text, or above the outermost block): asked, not answered.
- nested-first-word-Q8 (first word of a plain list item): **open**. The owner holds that the inline form is valid:
  `2. <!-- COMMENT:t_x:start -->Installer<!-- COMMENT:t_x:end --> le` followed by `serveur` as inline code.
  Measured on that exact text: the list stays whole, but GitHub shows the backticks as text, and so do bold and links
  (`results-github-numbered-list.txt`). With plain text only, GitHub is unchanged. Taken back to the owner.
- nested-first-word-Q8, **answered (owner, 2026-12-21): A.** For the first word of a plain list item (bullet or numbered, any depth, tight or
  loose), the marker always goes alone after the list mark and the text goes to the next line, indented under it. One form, whatever the
  item holds. This replaces the owner's earlier "inline after the dash". Accepted cost, shown to them: Sphinx and MyST-Parser drop the
  class `simple` and may space the list a little more; mystmd adds an empty paragraph in a loose list. A task item is not concerned: inline after `[x] `.
- nested-first-word-Q7: the owner's words, 2026-12-21: "Le rendu GitHub est le même". **Read by the Griller as A** (marker alone on its line,
  inside the block, just above the text, for every `:::` block), told to the owner, to be confirmed in the closing restatement.
  Measured on the exact example (`results-github-container.txt`): same words, same raw `:::`, one more paragraph break; identical when the
  block already has a blank line under its opening. B (above the outermost block) changes nothing on GitHub.
- **Principle (owner, 2026-12-21), on the table question:** "Il faut une manière de mettre ce commentaire qui n ai pas d impact sur le rendu c est
  primordial". No effect on the rendering comes first.
- nested-first-word-Q9 (first cell of a table row without outer pipes, header row included), **settled by that principle: outer pipes added to the whole table**,
  marker inline after the first pipe. It is the only measured form, but for the refused glued one, that changes no reader that showed the table. Told to the owner. The pipes
  stay when the comment is deleted (told to them; an exception to "deleting gives the document back byte for byte").
- Consequence for Q7, **reopened** as nested-first-word-Q10: inside a `:::` block adds a paragraph break on GitHub, so it does not meet the principle.
- Consequence for Q8: kept. The list's height does not change in furo, sphinx_rtd_theme, pydata and book themes; it grows from 54 to 86 px in `basic` and from
  71 to 105 px in `alabaster` for three items (`results-list-themes.txt`). Told to the owner with Q10.
- nested-first-word-Q10, **answered (owner, 2026-12-21): A, no effect anywhere.** In a `:::` block (admonition, card, `grid-item`, tab, dropdown), when
  the word is the first text of the outermost block: the marker alone on its line above that outermost block. When text of the same block comes
  before it (second card or tab, block touching the text before, paragraph right after an inner `:::`): the marker at the end of that text, glued,
  only there. This replaces Q7. Where no place changes nothing, the comment is refused.
- The owner then asked for the complete list of the syntax changes, before the specification.
- First item of a list (owner, 2026-12-21): the same form as every item, marker alone after the list mark and the text on the next line, not the
  marker above the list. One form for every item. Cost already accepted with Q8 (class `simple`, spacing in the `basic` and `alabaster` themes).
- Rules 4 and 5 of the first catalogue (owner, 2026-12-21): "pourquoi tu ne fais pas" the marker inside the card under its option lines, and "pareil
  pourquoi pas" for the second card. **This replaces Q10's A:** in every `:::` block (admonition, card, tab, dropdown, any depth, second card
  included), the marker goes alone on its line inside the block, just above the text, under the title and option lines. No glued form.
- Later paragraph of a list item (owner, 2026-12-21): "Non ca doit etre" the marker alone on its own line, indented like the paragraph, just above it,
  not glued. Measured on GitHub: unchanged (`results-github-container.txt`).
- **Accepted (owner, 2026-12-21):** "Si eventuellement ca veut dire qu'une ligne vide apparaitra sur gitihub temporairement je peux vivre avec". The
  paragraph break that GitHub and the plain readers add in a `:::` body they already show raw is accepted. "No effect on the rendering" stays the
  principle for every reader that renders the block (MyST, Sphinx, mystmd for notes).
- Footnote, measured on GitHub: marker alone after `[^1]: `, text on the next indented line, is unchanged; inline after `[^1]: ` shows bold raw.
  Readers without footnote support (markdown-it, marked, markdown-it-myst, markdown-it-py, cmark-gfm) already show the footnote as a paragraph and
  see one more break.
- The owner asked for the catalogue again, complete and simpler. Redone by the Griller as R0 to R4 plus one exception (continuation line of the same
  paragraph: end of the previous line, as today, since an own line splits the paragraph in every reader). Proposed with it: Q11 and Q12 resolve since
  a marker above a block keeps today's meaning, "from the title". Awaiting the owner's confirmation.
- **Catalogue validated (owner, 2026-12-21)**: R0 to R4 and the continuation-line exception, as shown to the owner:
  - R0, word not at a line start: inline around the word, as today.
  - R1, the line opens with a sign that keeps inline content (`##` heading, piped table cell, task `[x] `): inline after the sign. A table
    without outer pipes gets them on the whole table, header row included; they stay after deletion.
  - R2, the line opens with text: marker alone on the line just above, inside the same block, same prefix or indent (paragraph, quote,
    alert body, body of a note, card, tab or dropdown at any depth with the second card included, paragraph after a list or a closed `:::`,
    later paragraph of a list item).
  - R3, first word of a list item (any kind, any depth, first item included) or of a footnote: marker alone after the mark, text on the next
    indented line.
  - R4, whole block (code, math, raw HTML, lone image): own lines around it.
  - Exception: continuation line of the same paragraph: end of the previous line, as today.
  - Accepted costs: the extra paragraph break where GitHub and plain readers show `:::` raw; class `simple` and spacing in `basic` and
    `alabaster`; mystmd showing the marker in cards and tabs it renders as code. Nothing is refused.
- nested-first-word-Q11 (selection from a block's title into its body), **answered (owner, 2026-12-21): "le bloc entier est sélectionné"**.
  Such a selection takes the whole block, written as R4 (own lines around the block).
- nested-first-word-Q12 (comments written in the old forms), **answered (owner, 2026-12-21): "il faut aligner au chargement sur un format
  valide"**. On load, Studio rewrites a marker in an old form into the form of this catalogue.
- **CFM version (owner, 2026-12-21): "met a jour la spec en la gardant en 0.1"**. The change edits CFM 0.1 in place; no CFM 0.2. This departs
  from the version rule of CONTRIBUTING.md ("The CFM specification"); the owner's word, to be reported to the Chief of Staff.
- **Grilled enough (owner, 2026-12-21).** Destination: the running batch, batch-16. Hold O-6 is the Chief of Staff's to lift.
