# A code-cell shows no stray +++ line

Destination: running batch batch-16. Code read, and bug reproduced, at `main` `adea5c41`.

## Goal

In the preview, a `{code-cell}` shows its code, then the note about its output, and no `+++` line that the author
did not write.

## What happens today

Reproduced with `renderMyst`: the source

````markdown
```{code-cell} python
print(1)
```
````

gives `<p data-line="1">+++</p>`, then the code, then the "Code cell output is not executed…" note.

The same extra paragraph appears when the cell is in a note, a quote, a list item, a GitHub alert, context tags, a
card, a grid card, a tab, a dropdown, a footnote or a definition, after a `+++` line at the root, and in an included
document. A `{code-block}` does not have it.

Cause: two different nodes have the type `block`.

- The parser makes one from a `+++` line, with the text after the marker in `meta` and no `kind`.
- The `{code-cell}` directive of `myst-directives` returns its code and its output wrapped in one, with
  `kind: "notebook-code"`. No `+++` line exists.

`rewrite` in `src/core/render/mystNestedBlockBreaks.ts` takes every `block` below a root child for a `+++` line: it
writes the paragraph `+++`, then the content of the block.

## What changes

### 1. `src/core/render/mystNestedBlockBreaks.ts`

- `rewrite` replaces the wrapper of a code cell by its content, with no `+++` paragraph. The wrapper is recognised
  by its `kind`, `"notebook-code"`, which a node made from a `+++` line never has, not even when the author writes
  `+++ {"kind": "notebook-code"}`.
- The comments of the file say that a `block` has these two origins.
- The three callers need no change: the main document and the included one (`mystRenderer.ts`), and the lines
  between context tags (`mystContextTags.ts`).

A trial of this rule, in memory, removed the paragraph in every case listed above and changed nothing else in the
HTML of the cases compared in full.

What stays as it is:

| Source | Result |
| --- | --- |
| A `+++` line the author writes inside a container | Text, as SwRS-MDOKFSTUDIO-MYST-030 S1 says (see the question at the end) |
| A `+++` line at the root, or the footer separator of a card | No text, as today |
| A `+++` line in the code of a cell | Part of the code, as in any code block |
| The code, its numbering and emphasis, its source lines, the output note and its warning | Unchanged |

### 2. Tests

- `test/core/render/blockBreakInContainer.test.ts`: the code-cell cases C1 to C4 below.
- `test/core/render/mystScenarios.test.ts`: the included document (C5), with its helper `renderBothWays`.
- Each new test is marked `@tests_req SwRS-MDOKFSTUDIO-MYST-030#S1`. No existing assertion changes.

### 3. Requirement and changelog

- `requirements/tiers/swrs/myst/SwRS-MDOKFSTUDIO-MYST-030.md`, S1: one row in the table. Input: a `{code-cell}`, at
  the root, in a container or in an included document. Outcome: its code and its output note, with no `+++`
  paragraph. The verification notes name the new tests. The normative sentence does not change.
- `just requirements-update`, and a dated entry in `requirements/tiers/log.md`.
- `CHANGELOG.md`, `## Unreleased`: one `fix:` line, for example "fix: a `{code-cell}` no longer shows a `+++` line
  above its code", ending with the change request reference that `pull-request.guidelines.md` asks for.

## Decisions applied

- Reproduce first: done above; C1 repeats it as a test that fails on the base.
- The block break marker is never shown as text: applied to the marker a code cell brings with it.
- A bug fix with a test, an SwRS row and a changelog line: parts 1 to 3.

## Out of scope

- Running a code cell, or changing its output note or warning.
- The `:caption:` and `:tags:` options of a `{code-cell}`, which the preview does not show today.
- Cards, grids and tabs in an included document, which show as source text today, their own `+++` separator included.
- `docs/known-limitations.md` and the writing skill: neither mentions this line.

## Evidence

- **C1**: a `{code-cell}` alone at the root renders its code and its output note, and no paragraph `+++`. The test
  fails on the base and passes at the head.
- **C2**: the same for a cell in a `{note}`, a quote, a list item, a GitHub alert and context tags, and for a cell
  after a `+++` line at the root.
- **C3**: in a `{note}` that holds a cell and a `+++` line written by the author, exactly one paragraph `+++`
  shows, after the cell. `+++ {"kind": "notebook-code"}` in a `{note}` still shows as text.
- **C4**: a cell whose code has a `+++` line shows that line in its code block, and no paragraph `+++`.
- **C5**: a cell in an included document shows its code and its output note, and no paragraph `+++`.
- **C6**: the existing tests of `blockBreakInContainer.test.ts` and `mystScenarios.test.ts`, and "MyST code-cell
  directives render numbered input without claiming execution" in `mystFeatures.test.ts`, pass with their
  assertions unchanged.
- **C7**: before and after screenshots of the preview on the source at the top of this text: the `+++` line is
  there before and gone after, and the rest looks the same.
- **C8**: `just requirements-lint` passes, and `just requirements-update` leaves nothing to commit.
- **C9**: `just check` passes, then `just preflight`, or the pull request's CI is green at the same commit.

## Questions for the Chief of Staff

1. `02-answers.md` says "the block break marker is never shown as text". Does this also cover a `+++` line the
   author writes inside a note, a quote, a list item or an alert?
   - **No, code cells only (recommended, and what this text describes).** It is what the intent asks. Showing such a
     line as text is the current requirement, SwRS-MDOKFSTUDIO-MYST-030 S1, with its own tests.
   - **Yes.** The line then disappears from the page. This reverses S1 and changes the assertions of its tests, so
     this text must be rewritten.
