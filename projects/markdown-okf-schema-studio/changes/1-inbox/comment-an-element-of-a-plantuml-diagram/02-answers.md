Short name: `puml-elements`

Split from `comment-an-element-of-a-plantuml-box-and` (plantuml-elements-Q6). The answers are those of
that grill, in `../comment-an-element-of-a-plantuml-box-and/02-answers.md` (read it whole). The
specification text written before the split is `intake/spec-before-split.md`: take its parts on
`.puml` files; the critic of 2026-12-28 has read them.

Scope: element comments on a PlantUML diagram kept in a `.puml` file, the six types; the file is never
written.

Destination: running batch batch-16.
Spec critic: ran on 2026-12-28 on the text before the split; none again.
## Decided by a Fable advisor (2026-12-28; the owner: no more questions on this subject, "utilise un advisor fable")

- advisor-A (plantuml-elements-Q7): **Order counts.** `class Foo` written after an include that already made `Foo` is not pickable; the specification as written stands.
- advisor-B (stack order): **Mermaid types → `.mmd` files (after CR-728) → PlantUML in the document → `.puml` files.** PlantUML work may start on the Mermaid types branch and is rebased onto the `.mmd` branch. No question stays open.

Fixes to apply, no question:
- `comment-an-element-of-a-plantuml-box-and`: order paragraph and decision 10 state that stack position (after `.mmd`); remove the answered question.
- `comment-an-element-of-a-plantuml-diagram`: Evidence C7, second bullet: "declares `class Foo` before the include, on another line number than in `inc.puml`: picked; on the same line number: nothing; declared after the include: nothing"; decision 18 says "declares, or first names, before the include"; the base-branch question becomes the stated order.
