# Answers

The user marked this item for the running batch on the board (2026-12-28).
Destination: running batch batch-16.

## Decisions of the Chief of Staff (routine, no behaviour question left)

- Reproduce both first. No stray source, no unresolved directive, and no text of the document hidden. If one case cannot be fixed without hiding text, the text stays visible and the question comes back to the Chief of Staff.

## Open questions of the specification, decided by the Chief of Staff

- Context tags directly after paragraph text make no titled panel; only the literal closing tag goes.
- The one remaining literal `<context>` (tags around Intro, an author card with a blank line, Outro) is an accepted known gap, named in the PR body.

## Split decided by the user (2026-12-29)

- This CR keeps only part 2: a closing context tag right after paragraph text shows nothing (Case 2 of the specification). Question 1 stands: no panel.
- Part 1 (a card between context tags, with its comment placement) leaves this CR. It is filed on its own, to be grilled with its own design, and comes after release 1.19.0.
- Build part 2 alone on current main. The rounds 1-5 work stays on the local backup branch and the worktree; nothing of the card part ships here. No behaviour of comments changes.
