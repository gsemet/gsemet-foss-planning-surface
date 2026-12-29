# Context tags leave no stray source around a card or after text

Destination: running batch batch-16. Code read, and both bugs reproduced, at `main` `adea5c41`.

## Amendment (2026-12-29, the user's decision): split

**Only part 2 is in this CR**: a closing context tag right after paragraph text shows nothing
(section "2. The closing tag after paragraph text shows nothing", with its tests, requirement
scenario and changelog line). Evidence that applies: C5, C6, C7 (its case 2 half), C8, C9 (second
example), C10, C11. Part 1 (cards between context tags, C1 to C4) is out of this CR: it is filed on
its own. Build on current `main`; comment placement and `mystGithubAlerts.ts` behaviour do not change.

## Goal

An author who puts context tags (`<context>` … `</context>`) around a card sees the card, with its
alert, inside the context panel, and the text after the closing tag stays normal text. An author who
puts context tags directly after a line of text no longer sees `</context>` as literal text. No text of
the document disappears.

CR-710 (PR #848, commit `3564c36d`) listed both as known gaps.

## What happens today

### Case 1: a card between context tags

```markdown
<context>
:::{card} Title
> [!NOTE]
> Alerted.
:::
</context>

After.
```

The preview shows a literal `<context>`, the card as an unresolved directive with the alert's source
(a `{note}` fence), the warning "Directive {card} is not available outside a full build.", then a code
block that holds `</context>` **and the whole rest of the document**. This is worse than the request
says: `After.` is swallowed too.

Two causes:

- **A. A blank line inside the card.** A context tag alone on its line opens an HTML block that ends at
  the first blank line. `expandGithubAlertsWithLines` (`src/core/render/mystGithubAlerts.ts`) adds a
  blank line after a rewritten alert that has none, which ends the HTML block inside the card. The
  card's closing `:::` then opens a new, unnamed colon fence that nothing closes. A blank line the
  author wrote inside the card has the same effect.
- **B. The order of the passes.** In `TREE_PASSES` (`src/core/render/mystRenderer.ts`), "grids"
  (`expandGrids`) runs before "context tags" (`splitContextTagHtml`). A card found when the HTML block
  is split is never expanded. So a card **without** an alert, directly between context tags, is
  unresolved too.

The same defect shows with `{grid}` and `{tab-set}`, a four-colon card, two cards in a row, nested
tags, a list item, CRLF line ends and front matter. With `:::{note}` around the alert, the note and the
alert show, but the closing tag and the text after it are swallowed. With blank lines between the tags
and the card, `main` is already right.

### Case 2: context tags directly after paragraph text

```markdown
Some text.
<context>
> [!NOTE]
> Alerted.
</context>
```

The opening tag cannot interrupt the paragraph: it becomes inline HTML in it and shows nothing. The
closing tag, on its own after the alert, is unpaired, so `groupContextTagChildren`
(`src/core/render/mystContextTags.ts`) turns it into literal text. The same literal `</context>` shows
with blank lines around the content, after a list, inside a quote or a list item, with nested tags and
after a card.

## What changes

### 1. A card between context tags is drawn

Files: `src/core/render/mystGithubAlerts.ts`, `src/core/render/mystRenderer.ts`,
`src/core/render/mystContextTags.ts` and, if needed, `src/core/render/mystGridToctree.ts` (760 lines,
the limit is 800).

- The example of case 1 renders one context panel titled `context`, holding the card titled `Title`,
  holding the note. `After.` is a paragraph after the panel. No unresolved directive, no warning, no
  literal tag, no stray `:::`.
- The same holds for a card without an alert, a card with a blank line written by the author (text then
  alert, alert then text, two alerts), `{grid}` and `{tab-set}`, `:::{note}` around an alert, a
  four-colon card, nested context tags, a list item, CRLF and front matter.
- `data-line` and `data-end-line` of the panel, the card and the alert name their lines in the source
  file.

A trial at `main` rendered all these shapes correctly with three steps: do not add the blank line after
an alert in a colon container while a context tag is open above it; put a blank line before a colon
container under an open context tag only when that container holds a blank line of the author; expand
the cards again after the context tags are split. The Coder may choose another way with the same
result. Two traps the trial met:

- A blank line before **every** colon container breaks a panel that works today: `<context>`, `Intro.`,
  `:::{note}`, `Body.`, `:::`, `Outro.`, `</context>`, all without blank lines. This panel must stay.
- Repeating `splitContextTagHtml` restarts its depth count, so Markdown below the 256th level
  (`MAX_CONTEXT_TAG_SPLIT_DEPTH`) was parsed again and `test/core/render/contextTagDepth.test.ts`
  failed. The bound holds for the whole render.

### 2. The closing tag after paragraph text shows nothing

File: `src/core/render/mystContextTags.ts`.

- A closing context tag alone on its line shows nothing when its opening tag, of the same name, stands
  alone on a line of a paragraph above it in the same container and shows nothing itself. The content
  between the two stays shown, without a panel.
- It holds in quotes, list items and included documents, and for nested tags.
- An unpaired closing tag that no such line opens stays visible as text (SwRS-MDOKFSTUDIO-MYST-005 S4).
  An opening tag inside a sentence (`See <context> here.`) does not count as its opening tag.
- A well-formed pair later in the document still makes its panel.
- Only the closing tag's own text is removed, never another text.

### 3. Tests, requirement and changelog

- `test/core/render/mystScenarios.test.ts`: tests of both parts, marked `@tests_req` with the
  scenarios they prove. No existing assertion changes its intent.
- `requirements/tiers/swrs/myst/SwRS-MDOKFSTUDIO-MYST-005.md`: scenarios for a card between context
  tags and for the closing tag after paragraph text, with the verification notes.
  `requirements/tiers/swrs/gfm/SwRS-MDOKFSTUDIO-GFM-015.md` only if its S10 (an alert inside a colon
  container) no longer says what the product does. A dated entry in `requirements/tiers/log.md`, then
  `just requirements-update`.
- `CHANGELOG.md`, `## Unreleased`: one `fix:` line for the two cases.
- No new syntax: the writing skill and `docs/cfm/` do not change.

## Decisions applied

- Destination: running batch batch-16.
- Reproduce both first: done at `main` `adea5c41`; C1 and C5 keep the proof as tests that fail on it.
- No stray source and no unresolved directive: parts 1 and 2.
- No text of the document hidden: part 1 brings back the swallowed text; part 2 removes only a tag.
- If one case cannot be fixed without hiding text, the text stays visible and the question comes back to
  the Chief of Staff. The Coder stops on that case and reports it. One such remainder is known, see
  question 2.

## Out of scope

- Cards in an included document: they are never expanded there, with or without context tags. They stay
  unresolved, but the text after them must no longer be swallowed.
- Standard HTML tags (`<div>`, `<details>`) around a card or an alert.
- An alert inside a card written with backticks: its marker stays literal (SwRS-MDOKFSTUDIO-GFM-015 S7).
- An opening tag followed by a blank line and a closing tag stuck to the text above it (`<context>`,
  blank, `Held.`, `</context>`): the opening tag shows as literal text, today and after this change.

## Evidence

- **C1**: a test renders the example of case 1 and finds the panel, the card and the note nested in that
  order, `After.` outside the panel, and no unresolved directive, warning, literal tag or `:::`. It fails
  on `adea5c41`.
- **C2**: tests show the same result for each other shape listed in part 1: a card without an alert, the
  three shapes with a blank line of the author, `{grid}`, `{tab-set}`, `:::{note}` around an alert, a
  four-colon card, nested tags, a list item, CRLF and front matter.
- **C3**: a test checks `data-line` and `data-end-line` of the panel, the card and the alert, for a card
  without and with a blank line of the author.
- **C4**: a test shows that the panel of `Intro.`, `:::{note}`, `Outro.` without blank lines is kept, and
  `test/core/render/contextTagDepth.test.ts` passes unchanged.
- **C5**: a test renders the example of case 2 and finds `Some text.` and the note, and no literal
  `</context>`. It fails on `adea5c41`. Others cover blank lines around the content, a quote, a list
  item, nested tags and a card as the content.
- **C6**: tests show that a closing tag with no opening tag, and one whose opening tag is inside a
  sentence, stay visible, and that a later well-formed pair still makes its panel.
- **C7**: a test includes a document holding each example: the text after the closing tag of case 1 is
  shown outside the panel, and case 2 shows no literal closing tag.
- **C8**: the existing tests of `test/core/render/` pass with no assertion changed, among them
  `alertInsideColonContainer`, `alertLazyContinuation`, `alertSourceLines`, `contextTagSplit`,
  `gridToctree` and `linearScans`.
- **C9**: screenshots of the preview before and after, for the two examples.
- **C10**: `just requirements-lint` passes, and `just requirements-update` leaves no change to commit.
- **C11**: `just check` passes on the rebased head, then `just preflight` passes or the pull request CI is
  green at the same commit.

## Questions for the Chief of Staff

1. **Panel or no panel after paragraph text?** This specification only stops showing the closing tag, the
   smallest change the answers ask for. The other choice draws the titled panel there too, as for any
   balanced pair. It is wider: `Some text.`, `<context>`, `Held.`, `</context>` without blank lines, where
   both tags show nothing today, would change as well. Is "no panel" right?
2. **One shape keeps a literal opening tag.** In the trial, `<context>`, `Intro.`, a card holding a blank
   line of the author, `Outro.`, `</context>`, with no other blank line, shows the card, the alert and all
   the text, but `<context>` stays literal and there is no panel. Is this accepted as a known gap, or must
   this change fix it?
