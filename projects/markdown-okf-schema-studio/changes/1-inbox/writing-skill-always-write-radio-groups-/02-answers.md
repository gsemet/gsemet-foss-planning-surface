# Answers

## Request of the user (2026-12-11)

- Improve `skills/writing-for-markdown-okf-schema-studio/SKILL.md` so that agents always write radio groups correctly. The full request, in six points, is in `intake/request.md`.
- An agent wrote the choices without a list marker; Markdown merged the lines into one paragraph, no radio rendered, and nothing warned the user.

## Chief of Staff reading of the request

- The six points are the whole scope: a "Radio groups" section, the reworded "Choices" row, a "Common mistakes" list, a pointer in "Taste", the instruction to open `references/examples.md`, and no duplication with `examples.md`.
- The check the user asks for: every code example of SKILL.md renders through the same test pipeline as the other examples, and lines stay at 100 columns at most.
- Shipped content: the same pull request keeps the skill in sync with the renderer (writing-skill-maintenance guideline). No renderer behaviour changes.

## Settled by the Chief of Staff (2026-12-11)

- Line limit of `SKILL.md` (spec question 1): option (a). The user's "keep the current length" means the same tone and density, not a file that stays under 160 lines while carrying six requested additions. Raise the limit to about 180 in the test, in the requirement and in the guideline, in the same pull request; move nothing out of `SKILL.md` and keep "Common mistakes" in it, as the request says.
- 100 columns (spec question 2): option (c) plus review. Every new or changed line of prose stays at 100 columns at most, enforced by a test on the new "Radio groups" section and the new "Common mistakes" list; table rows, which Markdown cannot wrap, and existing lines are not rewrapped.
- Wording of the instruction (spec question 3): keep the user's words exactly as written, `(radio groups, definitions, `{ref}`, review threads)`.
- Commit type (spec question 4): `docs`, no CHANGELOG line, like the earlier skill-only change.

## Settled after the spec critic (2026-12-12)

- Instruction of point 5 (critic 1), the user's choice: keep the sentence, with a corrected parenthesis that lists only syntaxes with no example in SKILL.md and one in examples.md. Shipped text: "Before writing a document, open references/examples.md for any syntax of the table that has no code example in SKILL.md (for example `{ref}`, alerts, math, table of contents)." The writer checks each named syntax against SKILL.md and examples.md before writing it, and the test pins the corrected parenthesis, not the user's original one. examples.md is unchanged.
- Mistake (d) (critic 3), the user's words: several `(x)` in one group is forbidden. Shipped text: "several `(x)` in the same group: forbidden, the preview shows every one of them checked; preselect one choice only."
- Where "Common mistakes" goes (critic 2), settled by the Chief of Staff: in "Radio groups", as the request says, and rule 3 of the maintenance guideline is amended in the same pull request to allow a "Common mistakes" list inside a syntax's own section (failing forms are still never shown as code examples).
- Line count (critic 4): write "179 lines or fewer (the check counts the trailing newline)" and replace "about 20" by a counted estimate.
- Tests (critic 5): the "Common mistakes" assertion covers all four mistakes, (b) "all choices on one line" included; the guideline's "How to check" list gains one bullet for the radio group section checks (rendering and 100 columns).

## Changed by the user (2026-12-12)

- Instruction of point 5: the user now chooses option 3, replacing the choice above. Ship the user's exact words: "Before writing a document, open references/examples.md for any syntax of the table that has no code example in SKILL.md (radio groups, definitions, `{ref}`, review threads)." And add a small definition-list example to `references/examples.md`, which has none today, so that the pointer holds for "definitions". The test pins the user's parenthesis. The writer checks that `{ref}` and the review threads are in examples.md and says what, if anything, still has no example there.
