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

No renderer behaviour changes. Only the shipped skill (`SKILL.md` and one new example in
`references/examples.md`), its test, its requirement and the writing-skill maintenance guideline
change.

## What changes

The prose changes to the skill are in `skills/writing-for-markdown-okf-schema-studio/SKILL.md`,
plus one definition-list example in `skills/writing-for-markdown-okf-schema-studio/references/examples.md`
(section 5). The tone stays that of the files: short, developer-docs English, no emoji
(writing-skill-maintenance guideline, rule 4).

### 1. A "Radio groups" section (request point 1)

A new `## Radio groups` section, placed with the other example sections (after "Cards and tabs",
before "Review threads"), holds exactly one complete example in a `markdown` fence of four
backticks, like "Cards and tabs", and no introductory prose (the example and "Common mistakes"
say it all, and the line count below needs it):

- a title line (a paragraph, for example `Rollout:`), then an empty line, then the list;
- two choices, each a list item that starts with `- ( )` or `- (x)`, exactly one `(x)` (the
  request allows two or three; two keeps the file within the line limit, see "Line count");
- no empty line between the choices (an empty line ends the group in the renderer).

The example is not a copy of the plan of `references/examples.md` (request point 6): its title and
choices are its own (the plan's groups are "Approach" and "Rollout" with its own choices; this
example may reuse the title `Rollout:` only with different choices, or take another title). It
renders as one `role="radiogroup"` labelled by the title paragraph (`aria-labelledby`), the
renderer's behaviour for a group that starts the list.

### 2. The "Choices" row of the "What renders" table (request point 2)

The row `| Choices | two or more list items in a row that start with ... |` is reworded: the words
"list items in a row that start with" are replaced by "a Markdown list (each line starts with `- `)
whose items start with `( )` or `(x)`", keeping "two or more", the rest of the row ("a radio group;
the reader's click moves the `x` in the file") and adding a pointer to the new section, in the form
the "Review" row uses: `(see "Radio groups" below)`. The row stays one table row, which Markdown
cannot wrap: it is not held to 100 columns.

### 3. A "Common mistakes" list (request point 3)

A short list in the "Radio groups" section, after its example, introduced by the line
`Common mistakes:` and followed directly by its items (CommonMark lets a bullet list interrupt a
paragraph; no empty line between them, for the line count). The four mistakes of the request, in
prose with inline code only, never as a `markdown` example:

- (a) "no `- ` before `( )` or `(x)`: the lines merge into one paragraph, no radio is rendered and
  no error appears;"
- (b) "all choices on one line;"
- (c) "`[ ]` or `[x]`: a task list, not a radio group;"
- (d) the user's words, shipped as written: "several `(x)` in the same group: forbidden, the
  preview shows every one of them checked; preselect one choice only."

Each item is a list item starting with `- ` and never with `- (`, so none of them is read as a
radio. The list stays in `SKILL.md`, as the request says.

Rule 3 of the maintenance guideline is amended in the same pull request to allow this list (see
"Maintenance guideline" below).

### 4. A pointer in "Taste" (request point 4)

On the "Taste" item "Alternatives to decide between: ... a **radio group** with your
recommendation preselected `(x)`", the pointer `(see "Radio groups")` is added right after `(x)`,
and the item is rewrapped at 100 columns. It stays three lines:

    - Alternatives to decide between: **tabs** or a comparison table; when the reader must pick one, a
      **radio group** with your recommendation preselected `(x)` (see "Radio groups"). Parallel items
      (phases, options, risks): **cards** in a grid. One highlighted fact: a single **card**.

### 5. The instruction to open the examples (request point 5)

This sentence is added to `SKILL.md` as its own paragraph, just below the palette-mode paragraph
that follows the "What renders" table, where the table it refers to is read. It carries the user's
words exactly as written, the parenthesis included (user's choice, 2026-12-12):

> Before writing a document, open references/examples.md for any syntax of the table that has no
> code example in SKILL.md (radio groups, definitions, `{ref}`, review threads).

The path is written as a link inside the skill folder, `[references/examples.md](references/examples.md)`,
as the file already does; no other word changes. Wrapped at 100 columns, it is two lines:

    Before writing a document, open [references/examples.md](references/examples.md) for any syntax of
    the table that has no code example in SKILL.md (radio groups, definitions, `{ref}`, review threads).

So that the pointer holds for every syntax it names, a small definition-list example is added to
`references/examples.md`, which has none today. Checked against the files at `main` (a6f4e9fe):

| Named syntax | Example in `SKILL.md` | Example in `references/examples.md` |
| --- | --- | --- |
| radio groups | none today; the new "Radio groups" section adds one | yes, the plan (groups "Approach" and "Rollout") |
| definitions | none (the "Inline" row only names them) | none today: added by this change |
| `{ref}` | none (the "Inline" row only names it) | yes, ``{ref}`cost` `` in the "Front matter, table of contents, label and reference, math, list table" example |
| review threads | yes, the "Review threads" section | yes, several thread examples (from line 175) |

After the change every named syntax has an example in `references/examples.md`; nothing named is
left without one. The parenthesis keeps "radio groups" and "review threads" although `SKILL.md`
then shows a code example of both: these are the user's words, kept by the user's choice.

The new example goes right after the "Front matter, table of contents, label and reference, math,
list table" example (it ends with the task list `- [ ] Renderer started`), as one line of
introduction and one complete document in a `markdown` fence of four backticks, for example:

    A definition list: a term, then its definition on the next line after `: `:

    ````markdown
    Parser
    : Reads the Markdown into a tree.

    Renderer
    : Turns the tree into the preview page.
    ````

It uses the syntax the "Inline" row already names (`Term` then `: text`). `references/examples.md`
has no line limit; nothing else in it changes.

### 6. Length and duplication (request point 6)

One code example per syntax in `SKILL.md`: the radio group gets one; no other example is added to
`SKILL.md`. Nothing of `references/examples.md` is copied into `SKILL.md`, and nothing is moved
out of `SKILL.md`. "Keep the current length" is read as the same tone and density, not a file under
160 lines (Chief of Staff, 2026-12-11).

### Line count

`SKILL.md` has 158 lines at `main` (a6f4e9fe). The check is `text.split("\n").length <=
MAX_SKILL_LINES`: it counts the trailing newline as one more element, so a limit of 180 allows a
file of 179 lines or fewer. Counted additions:

| Addition | Lines |
| --- | --- |
| "Radio groups": heading, empty line | 2 |
| example: opening fence, title, empty line, two choices, closing fence | 6 |
| empty line, `Common mistakes:` | 2 |
| the four mistakes: (a) two lines, (b) one, (c) one, (d) two | 6 |
| empty line before "Review threads" | 1 |
| sentence of point 5: two lines, plus its empty line | 3 |
| "Choices" row reworded (one table row) | 0 |
| "Taste" pointer (the item stays three lines) | 0 |
| **Total** | **20** |

`SKILL.md` after the change: 178 lines, one under the 179 allowed. A third choice in the example,
or a wrap that costs one more line, still fits (179); both together do not, which is why the
example has two choices and no introduction.

### Line limit raised to 180

In the same pull request, the limit of `SKILL.md` goes from 160 to 180 in three places:

- `test/core/render/writingSkill.test.ts`: `const MAX_SKILL_LINES = 160;` becomes `180`;
- `requirements/tiers/swrs/rendering-core/SwRS-MDOKFSTUDIO-CORE-073.md`, scenario S2: the row
  "`SKILL.md` is longer than 160 lines" becomes "`SKILL.md` has more than 179 lines (the check
  counts the trailing newline)";
- `.agents/guidelines/writing-skill-maintenance.guideline.md`, rule 2: "Keep `SKILL.md` at about
  150 lines (the check refuses more than 160)" becomes "Keep `SKILL.md` at about 170 lines (the
  check allows 179 lines or fewer: it counts the trailing newline)", the rest of the rule
  unchanged.

`SKILL.md` after the change has 179 lines or fewer (the check counts the trailing newline).

### Maintenance guideline: `.agents/guidelines/writing-skill-maintenance.guideline.md`

- Rule 2: the limit, as above.
- Rule 3 (Chief of Staff, 2026-12-12): "never show a failing syntax as an example (describe it in
  "Limits" instead)" becomes "never show a failing syntax as an example (describe it in "Limits"
  instead, or in a "Common mistakes" list of prose and inline code inside that syntax's own
  section)". Failing forms are still never shown as code examples.
- "How to check": the family list of the second bullet gains "definition list"; a new bullet says
  the test checks the "Radio groups" section of `SKILL.md`: its one example renders as one labelled
  radio group with exactly one preselected choice, the section stays at 100 columns, the "Choices"
  row, the "Taste" pointer, the four common mistakes and the sentence that sends to
  `references/examples.md` are present, and every syntax that sentence names has an example in
  `references/examples.md`.

### Test: `test/core/render/writingSkill.test.ts`

The existing test "every example of the writing skill renders without a diagnostic or an
unresolved directive" already renders every `markdown` block of `SKILL.md` and `references/*.md`
through `renderPreviewDocument`, the same pipeline as the other examples: the new radio group and
definition-list examples are checked by it with no change. Every new check reads the shipped
`SKILL.md` and `references/examples.md` at the head under test (no copy).

- **`FAMILIES` gains the definition list**: an entry `definition list` whose source matches a line
  that starts with `: ` and whose HTML is a `<dl>` holding a `<dt>` with the term and a `<dd>` (for
  example `/<dl[^>]*>[\s\S]*<dt[^>]*>[\s\S]*Parser[\s\S]*<\/dt>[\s\S]*<dd/u`). The existing family
  test then fails if the example is missing or no longer renders as a definition list.

Added, each with `// @tests_req SwRS-MDOKFSTUDIO-CORE-073#S1`:

- **The radio group example of SKILL.md renders as one labelled group.** The `## Radio groups`
  section of `SKILL.md` (up to the next `## ` heading) holds exactly one `markdown` example;
  rendered, it gives exactly one `role="radiogroup"` with `aria-labelledby`, two or three
  `role="radio"`, exactly one of them `aria-checked="true"`, and no diagnostic. Every choice line of
  the example starts with `- (`.
- **SKILL.md says how to write a radio group.** The line that starts with `| Choices |` contains
  "each line starts with `- `" and `(see "Radio groups" below)`; the "Taste" item that names the
  radio group contains `(see "Radio groups")`; the "Common mistakes" list of the section has all
  four mistakes: (a) names `- ` and "one paragraph", (b) "all choices on one line", (c) `[ ]` and
  "task list", (d) "several `(x)`" and "forbidden"; the sentence of point 5 is present with the
  user's parenthesis exactly: "(radio groups, definitions, `{ref}`, review threads)" (the sentence
  is matched with its line break normalised to a space).
- **Every syntax the sentence of point 5 names has an example in references/examples.md.** Each
  named syntax maps to its `FAMILIES` entry (radio groups: "radio choice in a plan"; definitions:
  "definition list"; `{ref}`: "label and reference"; review threads: "comment thread"), and an
  example of `references/examples.md` matches that family's source and renders its HTML. It fails
  if a name of the parenthesis has no mapping, so the pointer cannot silently go stale.
- **The radio group section stays at 100 columns.** Every line of the `## Radio groups` section
  (up to the next `## ` heading), its example and its "Common mistakes" list, is at most 100
  columns. The check covers that section only: table rows, which Markdown cannot wrap, and the
  existing lines of `SKILL.md` are not checked and not rewrapped. The other edited prose (the
  "Taste" item, the sentence of point 5) is held to 100 columns in review.

The existing shape test keeps refusing a `SKILL.md` over `MAX_SKILL_LINES`, now 180 (it carries
the S2 marker it has today).

### Requirement: SwRS-MDOKFSTUDIO-CORE-073

`requirements/tiers/swrs/rendering-core/SwRS-MDOKFSTUDIO-CORE-073.md`:

- scenario S1: the THEN's family list gains "definition lists"; the THEN adds that `SKILL.md`
  itself shows a radio group example that renders as one labelled group with exactly one
  preselected choice, states the list-marker rule and its common mistakes, and that every syntax
  its sentence pointing to `references/examples.md` names has an example there;
- scenario S2: the line-limit row, as above.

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
- Commit type (Chief of Staff, 2026-12-11): `docs`, no CHANGELOG line.
- Instruction of point 5 (user, 2026-12-12, replacing the corrected parenthesis settled after the
  spec critic): the user's exact words, "(radio groups, definitions, `{ref}`, review threads)", a
  small definition-list example added to `references/examples.md` so the pointer holds, and the
  test pins the user's parenthesis. `{ref}` and the review threads are already in
  `references/examples.md`; after the change nothing named lacks an example there (section 5).
- Mistake (d) (user, 2026-12-12): several `(x)` in one group is forbidden, shipped as "several `(x)`
  in the same group: forbidden, the preview shows every one of them checked; preselect one choice
  only."
- Place of "Common mistakes" (Chief of Staff, 2026-12-12): in "Radio groups", with rule 3 of the
  maintenance guideline amended to allow it.
- Line count (spec critic, 2026-12-12): 179 lines or fewer (the check counts the trailing newline),
  with the counted estimate above (178).
- Tests (spec critic, 2026-12-12): the "Common mistakes" assertion covers all four mistakes, (b)
  included; the guideline's "How to check" gains a bullet for the radio group section checks.

## Out of scope

- Any change to the renderer (`src/core/render/radioGroups.ts`, `checkboxMarkers.ts`), for
  example a warning for radio markers outside a list: a separate change request.
- Any change to `references/examples.md` beyond the definition-list example, and any change to
  `references/svg.md`.
- Rewrapping or rewording the rest of `SKILL.md` beyond the lines named above; moving existing
  detail of `SKILL.md` to `references/`.
- A 100-column check on the whole of `SKILL.md`.
- A mistake not in the request (for example an empty line between two choices, which splits the
  group).
- The review skill `skills/review/` and its own 160-line limit (SwRS-MDOKFSTUDIO-REVIEW-234).

## Evidence

- `just unit` (or `just check`): `test/core/render/writingSkill.test.ts` passes, the new tests
  and the new `FAMILIES` entry included; each is seen failing first on the unchanged skill (no
  "Radio groups" section, old "Choices" wording, no sentence of point 5, no definition-list
  example).
- The shape test passes with `MAX_SKILL_LINES = 180`, and `SKILL.md` has 179 lines or fewer
  (`wc -l` gives 178 for the planned layout).
- The 100-column test on the "Radio groups" section passes.
- The guideline (rule 2 and 3, "How to check"), the SwRS S1 and S2 and the test constant agree.
- `uv run --no-sync --group requirements okfreq validate --check-links --project-root .` and the
  coverage check pass; `just requirements-update` leaves no diff.
- `just preflight` passes (on Windows its static and security stages; CI runs the others).
- By hand, once: the new radio example and the definition-list example opened in the Studio
  preview show radios and a definition list, and the two lines of the observed problem (without
  `- `) show one paragraph; the PR body says so.

## How to check

- Read `SKILL.md`: "Radio groups" sits between "Cards and tabs" and "Review threads", with one
  example of two choices and one `(x)`, then `Common mistakes:` and its four items, (a) to (d),
  (d) in the user's words.
- The "Choices" row reads "a Markdown list (each line starts with `- `) whose items start with
  `( )` or `(x)`" and ends with `(see "Radio groups" below)`; the "Taste" item has
  `(see "Radio groups")`.
- The sentence below the palette-mode paragraph ends with "(radio groups, definitions, `{ref}`,
  review threads)."
- `references/examples.md` has the definition-list example after the front matter example.
- `test/core/render/writingSkill.test.ts` covers: the radio group render, the four mistakes, the
  Choices row and Taste pointer, the user's parenthesis, the named syntaxes in `examples.md`, the
  definition-list family, the 100-column section and the 180 limit.
- Rule 3 of the guideline names the "Common mistakes" list; "How to check" has the radio group
  bullet and "definition list" in its family list.

## Questions for the Chief of Staff

None.
