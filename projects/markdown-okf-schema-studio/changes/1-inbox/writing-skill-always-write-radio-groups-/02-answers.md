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
