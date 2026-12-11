# Answers

## Request of the user (2026-12-11)

- Improve `skills/writing-for-markdown-okf-schema-studio/SKILL.md` so that agents always write radio groups correctly. The full request, in six points, is in `intake/request.md`.
- An agent wrote the choices without a list marker; Markdown merged the lines into one paragraph, no radio rendered, and nothing warned the user.

## Chief of Staff reading of the request

- The six points are the whole scope: a "Radio groups" section, the reworded "Choices" row, a "Common mistakes" list, a pointer in "Taste", the instruction to open `references/examples.md`, and no duplication with `examples.md`.
- The check the user asks for: every code example of SKILL.md renders through the same test pipeline as the other examples, and lines stay at 100 columns at most.
- Shipped content: the same pull request keeps the skill in sync with the renderer (writing-skill-maintenance guideline). No renderer behaviour changes.
