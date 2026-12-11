# Writing skill: always write radio groups with list markers

The writing skill `skills/writing-for-markdown-okf-schema-studio/SKILL.md` must make agents always write radio groups correctly.

Observed problem: an agent wrote the choices with no list marker:

    ( ) Option A
    (x) Option B

Markdown merges those lines into one paragraph, the extension renders no radios, and nothing warns the user. The valid syntax is the one in `references/examples.md`: each choice is a list item starting with `- `.

Requested changes to SKILL.md:

1. Add a short "Radio groups" section with one complete example in a ```markdown block (like the "Cards and tabs" section): two or three choices with `- ( )` and `- (x)`, a title line before the list, and an empty line between the title and the list.
2. In the "Choices" row of the "What renders" table, replace "list items in a row that start with" by an explicit wording: "a Markdown list (each line starts with `- `) whose items start with `( )` or `(x)`", and point to the new section.
3. Add a "Common mistakes" list: (a) no `- ` before `( )` / `(x)`: the lines merge into one paragraph, no radio is rendered and no error appears; (b) all choices on one line; (c) `[ ]` / `[x]` (a task list, not a radio); (d) several `(x)` in the same group: only one choice is preselected.
4. In the "Taste" section, on the line "a radio group with your recommendation preselected `(x)`", add a pointer to this section.
5. Add an instruction in SKILL.md: "Before writing a document, open references/examples.md for any syntax of the table that has no code example in SKILL.md (radio groups, definitions, `{ref}`, review threads)."
6. Keep the current tone and length: no duplication between SKILL.md and examples.md, one code example per syntax in SKILL.md.

Then check that every example of SKILL.md renders (same test pipeline as the other examples) and that lines stay at 100 columns at most.
