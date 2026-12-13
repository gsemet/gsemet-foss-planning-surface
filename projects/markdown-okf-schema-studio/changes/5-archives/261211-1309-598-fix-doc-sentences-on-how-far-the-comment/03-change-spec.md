# Fix doc sentences on how far the comment highlight widens

## Goal

A reader of the comment documentation, of the requirements or of the writing skill is told the truth
about how far a comment highlight (and, for one copy limit, "Copy as Markdown") can widen. Today a
few sentences say a page selection takes *less* than it really does: in each case the preview can
take the whole top-level block around the passage. The fix states the limit generally ("the highlight
can take the whole block around it") instead of listing exact shapes.

Documentation and requirement wording only: no behaviour change, no code, no test change.

## Decisions (from `02-answers.md`)

- D1. Documentation and requirement wording only; no behaviour change.
- D2. State the limit generally (the highlight may widen to the whole top-level block in such cases),
  never a list of exact shapes.
- D3. Also fix any sentence of the same kind that CR-590 or CR-591 left false, if one is found.
  Finding of this specification: none. The image-frame sections added by CR-590 and CR-591
  (`docs/user/review-comments.md` "Comment on frames of an image" and "Change the frames of a saved
  comment", SwRS-MDOKFSTUDIO-REVIEW-245 to 255, the frame lines of
  `skills/writing-for-markdown-okf-schema-studio/references/examples.md` and of
  `skills/review/SKILL.md`) make no claim that a selection highlight stays narrower than a block. The
  coder re-reads them once with the same eye; a sentence found false there is fixed in the same way
  (D2) and named in the PR body, otherwise nothing changes there.

## What changes

Line numbers are those of `main` at 170f3d3d; the coder finds each sentence by its text.

### 1. Tight-list heading item, comment highlight

- `docs/user/review-comments.md`, "Known limits", the *Selection only* item that begins "A passage
  in the words under a heading that opens an item of a tight list" (about line 128-131). Keep the
  sentence that names the place; replace the clause "the highlight starts at the heading, or at the
  item above it in a nested list." with a general one, in substance: "the highlight can take the
  whole list or quote around it."
- `requirements/tiers/swrs/review-annotations/SwRS-MDOKFSTUDIO-REVIEW-226.md`, scenario S2 table,
  the row "An end in the first paragraph of a definition of a definition list that display math
  follows … or in words under a heading that opens an item of a tight list …" (about line 114).
  Replace "the highlight takes the definition list, or the item from its heading (from the item
  above in a nested list)" with, in substance: "the highlight can take the whole top-level block
  around the passage (the definition list, or the list or quote that holds the item)". The rest of
  the row (known limit, source offsets) stays.
- `skills/writing-for-markdown-okf-schema-studio/references/examples.md` (about line 309-310): the
  matching item already makes no narrower claim (the paragraph above it says the highlight is often
  the whole container); it stays unchanged.

Why: `- one` / `- ## Title` / `  plain words` / `- next` highlights [one, Title, plain words, next];
in a quote with words above the list, the highlight starts at those words; probe
`h-nested-second-page` gives [top, other, Title, plain words].

### 2. Tab item with display math inside a note

- `docs/user/review-comments.md`, *Selection only* item "A passage in a tab item that holds display
  math (`$$`) or a footnote definition" (about line 203-205). Replace "Inside a note, a tab item that
  holds display math is highlighted alone, with its label." with, in substance: "Inside a note, the
  highlight can take the whole note."
- `SwRS-MDOKFSTUDIO-REVIEW-226.md`, row "A passage selected on the page in a tab item that holds
  display math or a footnote definition" (about line 136). Replace "inside a note, a tab item that
  holds display math is highlighted alone, with its label (known limit)" with, in substance: "inside
  a note, it can take the whole note (known limit)". The source-offsets sentence stays.
- `skills/writing-for-markdown-okf-schema-studio/references/examples.md` (about line 354), the item
  "selection only: a passage in a tab item that holds `$$` or a footnote definition takes the whole
  tab set (inside a note, a tab item with `$$` is highlighted alone);". Replace the parenthesis with,
  in substance: "(inside a note, the whole note)".

Why: a note with an opening line, then a tab set whose tab A holds `$$`, highlights [opening line,
A, B, first words, other tab]: the whole note. "Alone" holds only for a one-tab set alone in a note,
which the general wording still covers.

### 3. Definition list before display math, "Copy as Markdown" (minor)

- `requirements/tiers/swrs/block-editing/SwRS-MDOKFSTUDIO-BLOCK-273.md`, scenario S2, the line "AND
  in a definition list where display math (`$$`) follows the first paragraph of a definition with no
  blank line, a selection in the term or in that paragraph copies the whole definition list …"
  (about line 60). Replace "a selection in the term or in that paragraph" with, in substance: "a
  selection in that definition list, in another of its definitions too," so that it no longer names
  only the term and the first paragraph. The rest (whole list copied, setting off or on, known
  limit) stays.
- `docs/user/settings.md`, `preview.rawCopy.balanceEdges` known limits (about line 32-33): the same
  change to "a selection in the term or in the first paragraph of a definition that display math
  (`$$`) follows with no blank line copies the whole definition list", in substance: "in a
  definition list where display math (`$$`) follows the first paragraph of a definition with no
  blank line, a selection in that list copies the whole list." Both files use the same modality,
  "copies", as the intake states the limit (not "can copy").

The tight-list copy limit of the same S2 scenario and of `settings.md` is not part of this change.

### 4. Requirements bookkeeping

- SwRS-MDOKFSTUDIO-REVIEW-226 and SwRS-MDOKFSTUDIO-BLOCK-273 are `proposed`; their ids, scenario ids,
  relations and markers are unchanged. The REVIEW-226 `description:` front matter makes no narrower
  claim and stays.
- A dated entry `## 2026-MM-DD` (the day of the change) in `requirements/tiers/log.md`, one `###`
  heading for the CR, its reason (sentences said a highlight or copy widened less than it does) and
  the two changed SwRS (wording only, no behaviour change).
- `just requirements-update` run and its generated files committed.

### 5. Commit and pull request

- One commit, type `docs` with no scope (scopes are for `feat` and `fix` only), per
  `.agents/guidelines/git-commit-message.guidelines.md`, for example
  `docs: say how far a comment highlight or a copy can widen`.
- No `CHANGELOG.md` line: the CHANGELOG line is for `feat` and `fix` pull requests
  (`.agents/guidelines/pull-request.guidelines.md`, "CHANGELOG line").
- The writing skill change is wording of a known limit, not a rendered syntax: no other file of
  `skills/writing-for-markdown-okf-schema-studio/` changes.

## Out of scope

- Any behaviour change of the highlight, of marker placement or of "Copy as Markdown" (making the
  highlight narrower is a separate CR).
- Rewriting the other known limits, or listing exact shapes (D2).
- The `CHANGELOG.md` line of CR-586 under `## Unreleased`: it points at the known limits and makes no
  narrower claim.
- Tests: none asserts these sentences (`test/page/commentInContainerInChromium.test.ts` line 487 is
  about other shapes and is unchanged).

## Evidence

Read at the head under test, not from a copy:

- E1. `git grep -n -i -e "highlighted alone" -e "item above it" -e "highlight starts at the heading" -e "item from its heading" -e "term or in the first paragraph" -e "term or in that paragraph" -- docs requirements skills`
  prints nothing.
- E2. `git diff origin/main --stat` lists only `docs/user/review-comments.md`, `docs/user/settings.md`,
  `requirements/tiers/swrs/review-annotations/SwRS-MDOKFSTUDIO-REVIEW-226.md`,
  `requirements/tiers/swrs/block-editing/SwRS-MDOKFSTUDIO-BLOCK-273.md`,
  `skills/writing-for-markdown-okf-schema-studio/references/examples.md`,
  `requirements/tiers/log.md` and the files `just requirements-update` generates (plus a file of the
  CR-590/591 sections only if D3 found a false sentence, named in the PR body).
- E3. The diff of each of the five files changes only the sentences named above; each new sentence
  says the highlight (or copy) can take the whole block, list, quote or note, with no shape list.
- E4. `just requirements-lint` passes; `just check` passes; `just preflight` passes (on Windows, its
  static and security stages, per AGENTS.md).

## Questions for the Chief of Staff

None.
