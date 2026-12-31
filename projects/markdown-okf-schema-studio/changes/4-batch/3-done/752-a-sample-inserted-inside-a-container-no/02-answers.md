# Answers

- The user (2026-12-29): before release 1.19.0, in batch-16. Same rule as CR-746 for paragraphs: the sample goes after the whole block that holds the caret (the outermost one for nesting), never inside it.
- Base: CR-746 (PR #901).

## Specification questions, answered by the user (2026-12-29)

- Q1: A, the rule applies within the text box; writing after the whole block in the document is filed on its own, after 1.19.0.
- Q2: inside the directive when its body is Markdown; after it from the opening, option or closing lines, or when the body is data.
- Q3: after </details> from the summary or a tag line; inside from the content.
