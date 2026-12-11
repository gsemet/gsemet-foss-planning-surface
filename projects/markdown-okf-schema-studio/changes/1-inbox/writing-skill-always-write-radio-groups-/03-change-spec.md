# Writing skill: always write radio groups with list markers

## Goal

An agent that follows the writing skill writes every radio group as a Markdown list, each choice
starting with `- ( )` or `- (x)`, so Studio always renders the radios. Today the skill's "Choices"
row says only "list items in a row that start with `( )` or `(x)`" and shows no example in
`SKILL.md`; an agent wrote the choices with no list marker:

    ( ) Option A
    (x) Option B

Markdown merges those lines into one paragraph, the preview renders no radio and nothing warns the
user (no diagnostic: the markers are restored as plain text, `src/core/render/radioGroups.ts`).

No renderer behaviour changes. Only the shipped skill, its test, its requirement and the
writing-skill maintenance guideline change.

## What changes

All prose changes to the skill are in `skills/writing-for-markdown-okf-schema-studio/SKILL.md`.
The tone stays that of the file: short, developer-docs English, no emoji (writing-skill-maintenance
guideline, rule 4). `references/examples.md` is not changed.

### 1. A "Radio groups" section (request point 1)

A new `## Radio groups` section, placed with the other example sections (after "Cards and tabs",
before "Review threads"), holds exactly one complete example in a `markdown` fence of four
backticks, like "Cards and tabs":

- a title line (a paragraph, for example `Rollout:`), then an empty line, then the list;
- two or three choices, each a list item that starts with `- ( )` or `- (x)`, exactly one `(x)`;
- no empty line between the choices (an empty line ends the group in the renderer).

The example is not a copy of the plan of `references/examples.md` (request point 6): its title and
choices are its own. It renders as one `role="radiogroup"` labelled by the title paragraph
(`aria-labelledby`), the renderer's behaviour for a group that starts the list.

### 2. The "Choices" row of the "What renders" table (request point 2)

The row `| Choices | two or more list items in a row that start with ... |` is reworded: the words
"list items in a row that start with" are replaced by "a Markdown list (each line starts with `- `)
whose items start with `( )` or `(x)`", keeping "two or more", the rest of the row ("a radio group;
the reader's click moves the `x` in the file") and adding a pointer to the new section (for
example `(see "Radio groups" below)`, the form the "Review" row uses). The row stays one table row,
which Markdown cannot wrap: it is not held to 100 columns.

### 3. A "Common mistakes" list (request point 3)

A short list headed "Common mistakes" in the "Radio groups" section, after its example, with the
four mistakes of the request, in prose with inline code only, never as a `markdown` example (an
example shows only syntax Studio renders: writing-skill-maintenance guideline, rule 3):

- (a) no `- ` before `( )` or `(x)`: the lines merge into one paragraph, no radio is rendered and
  no error appears;
- (b) all choices on one line;
- (c) `[ ]` or `[x]`: a task list, not a radio group;
- (d) several `(x)` in the same group: preselect only one choice. (The renderer marks every `(x)`
  as checked, so the group shows several selected radios until the reader clicks.)

The list stays in `SKILL.md`, as the request says.

### 4. A pointer in "Taste" (request point 4)

On the "Taste" line "a **radio group** with your recommendation preselected `(x)`", a pointer to
the "Radio groups" section is added (for example `(see "Radio groups")`), the edited prose rewrapped
at 100 columns.

### 5. The instruction to open the examples (request point 5)

This sentence is added to `SKILL.md`, just below the "What renders" table and its palette-mode
paragraph, where the table it refers to is read, with the user's words kept exactly as written,
the parenthesis included:

> Before writing a document, open references/examples.md for any syntax of the table that has no
> code example in SKILL.md (radio groups, definitions, `{ref}`, review threads).

The path is written as a link inside the skill folder, `[references/examples.md](references/examples.md)`,
as the file already does; no other word changes. The sentence is wrapped at 100 columns.

### 6. Length and duplication (request point 6)

One code example per syntax in `SKILL.md`: the radio group gets one; no other example is added.
Nothing of `references/examples.md` is copied, and nothing is moved out of `SKILL.md`. "Keep the
current length" is read as the same tone and density, not a file under 160 lines: `SKILL.md` has
158 lines today and points 1, 3 and 5 add about 20, so the line limit is raised to 180 (below).

### Line limit raised to 180

In the same pull request, the limit of `SKILL.md` goes from 160 to 180 lines in three places:

- `test/core/render/writingSkill.test.ts`: `const MAX_SKILL_LINES = 160;` becomes `180`;
- `requirements/tiers/swrs/rendering-core/SwRS-MDOKFSTUDIO-CORE-073.md`, scenario S2: the row
  "`SKILL.md` is longer than 160 lines" becomes "longer than 180 lines";
- `.agents/guidelines/writing-skill-maintenance.guideline.md`, rule 2: "Keep `SKILL.md` at about
  150 lines (the check refuses more than 160)" becomes "about 170 lines (the check refuses more
  than 180)", the rest of the rule unchanged.

`SKILL.md` after the change stays at 180 lines or fewer.

### Test: `test/core/render/writingSkill.test.ts`

The existing test "every example of the writing skill renders without a diagnostic or an
unresolved directive" already renders every `markdown` block of `SKILL.md` through
`renderPreviewDocument`, the same pipeline as the other examples: the new example is checked by it
with no change. Added, each with `// @tests_req SwRS-MDOKFSTUDIO-CORE-073#S1`, reading the shipped
`SKILL.md` at the head under test (no copy):

- **The radio group example of SKILL.md renders as one labelled group.** The `## Radio groups`
  section of `SKILL.md` holds exactly one `markdown` example; rendered, it gives exactly one
  `role="radiogroup"` with `aria-labelledby`, two or three `role="radio"`, exactly one of them
  `aria-checked="true"`, and no diagnostic. Every choice line of the example starts with `- (`.
- **SKILL.md says how to write a radio group.** The line that starts with `| Choices |` contains
  "each line starts with `- `" and names the "Radio groups" section; the "Taste" line that names
  the radio group names the section too; the "Common mistakes" list names `- `, `[ ]` and several
  `(x)`; the sentence of point 5 is present, with the parenthesis
  "(radio groups, definitions, `{ref}`, review threads)".
- **The radio group section stays at 100 columns.** Every line of the `## Radio groups` section
  (up to the next `## ` heading), its prose, its example and its "Common mistakes" list, is at most
  100 columns. The check covers that section only: table rows, which Markdown cannot wrap, and the
  existing lines of `SKILL.md` are not checked and not rewrapped. The other edited prose (the
  "Taste" line, the sentence of point 5) is held to 100 columns in review.

The existing shape test keeps refusing a `SKILL.md` over `MAX_SKILL_LINES`, now 180 (it carries
the S2 marker it has today).

### Requirement: SwRS-MDOKFSTUDIO-CORE-073

`requirements/tiers/swrs/rendering-core/SwRS-MDOKFSTUDIO-CORE-073.md`:

- scenario S1: the THEN adds that `SKILL.md` itself shows a radio group example that renders as
  one labelled group with exactly one preselected choice, and states the list-marker rule;
- scenario S2: the line-limit row takes 180, as above.

`SKILL.md` keeps its `@implements_req SwRS-MDOKFSTUDIO-CORE-073` marker. Then
`just requirements-update`, its generated files committed, and a dated entry in
`requirements/tiers/log.md`.

### Commit and changelog

Commit type `docs` with no scope, as the earlier skill-only change `docs: teach the writing skill
how charts and diagrams take the theme`; a `docs` pull request adds no CHANGELOG line
(pull-request guideline, "CHANGELOG line", which applies to `feat` and `fix`).

## Decisions of the answers

- The six points of `intake/request.md` are the whole scope: sections 1 to 6 above.
- The check the user asks for: every code example of `SKILL.md` renders through the same test
  pipeline as the other examples (existing test, plus the new radio group test), and lines stay at
  100 columns at most.
- Shipped content: the skill is updated in this pull request; no renderer behaviour changes.
- Line limit (Chief of Staff, 2026-12-11): raised to about 180 in the test, the requirement and the
  guideline, in the same pull request; nothing moved out of `SKILL.md`; "Common mistakes" stays in
  it.
- 100 columns (Chief of Staff, 2026-12-11): every new or changed prose line stays at 100 columns,
  enforced by a test on the new "Radio groups" section and its "Common mistakes" list; table rows
  and existing lines are not rewrapped.
- Wording of the instruction (Chief of Staff, 2026-12-11): the user's words exactly as written,
  "(radio groups, definitions, `{ref}`, review threads)".
- Commit type (Chief of Staff, 2026-12-11): `docs`, no CHANGELOG line.

## Out of scope

- Any change to the renderer (`src/core/render/radioGroups.ts`, `checkboxMarkers.ts`), for
  example a warning for radio markers outside a list: a separate change request.
- Any change to `references/examples.md` or `references/svg.md`.
- Rewrapping or rewording the rest of `SKILL.md` beyond the lines named above; moving existing
  detail of `SKILL.md` to `references/`.
- A 100-column check on the whole of `SKILL.md`.
- A mistake not in the request (for example an empty line between two choices, which splits the
  group).
- The review skill `skills/review/` and its own 160-line limit (SwRS-MDOKFSTUDIO-REVIEW-234).

## Evidence

- `just unit` (or `just check`): `test/core/render/writingSkill.test.ts` passes, the new tests
  included; each new test is seen failing first on the unchanged `SKILL.md` (no "Radio groups"
  section, old "Choices" wording).
- The shape test passes with `MAX_SKILL_LINES = 180`, and `SKILL.md` has 180 lines or fewer.
- The 100-column test on the "Radio groups" section passes.
- The guideline, the SwRS S2 row and the test constant all say 180 (the guideline "about 170").
- `uv run --no-sync --group requirements okfreq validate --check-links --project-root .` and the
  coverage check pass; `just requirements-update` leaves no diff.
- `just preflight` passes (on Windows its static and security stages; CI runs the others).
- By hand, once: the new example opened in the Studio preview shows radios, and the four lines of
  the observed problem (without `- `) show one paragraph; the PR body says so.
