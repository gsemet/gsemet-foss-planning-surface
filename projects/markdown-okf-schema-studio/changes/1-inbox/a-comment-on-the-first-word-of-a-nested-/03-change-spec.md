# Place a first-word comment inside its own admonition or card

Short name: `nested-first-word`. Destination: running batch batch-16. Priority: P1.

## Goal

A reader who comments on the first word of an admonition or a grid card gets a thread on that word, in
that block. Today the thread starts outside the block, often outside the outermost one, and in several cases
the highlight also covers text the reader did not select. After this change the first word of a body or
of a title behaves like any other word, at every nesting depth.

## Reproduction

### What was run

The planner (`planNewThread` in `src/core/comments/inFilePlacement.ts`) and the renderer
(`renderMyst`) were run on `main` at `66d7ea18`, with the selection given as source offsets. In the tables, `[S]`
and `[E]` are the start and end markers. Every case was run with LF and with CRLF, except the title
rows, "other body word of a titled card" and "paragraph after an inner admonition and a blank line" (LF
only). LF and CRLF gave the same placement.

Not done yet: the reproduction in a real Studio window, and a selection made on the page. The first
round does both before it changes code (see "Evidence").

### The start marker leaves the block, the highlight is right

| First word of | Where the start marker goes today |
| --- | --- |
| An untitled admonition after a paragraph | End of that paragraph, outside: `Intro.[S]`, then `:::{note}`, then `Inner[E] text.` |
| An untitled admonition in an admonition, after text of the outer one | End of the outer text: outer block instead of inner |
| The same, with an option line (`:class: x`) or a blank line after the opening line | The same |
| An untitled admonition that is the first child, 2 or 3 levels deep | End of the paragraph before the **outermost** admonition |
| The same, as the first block of the document | A line of its own before the outermost admonition |
| An untitled admonition in a titled card, after text of the card | End of the card's text |
| The first card of a grid, untitled | End of the paragraph before the grid |

### The highlight is wrong too

| Commented word | Text between the markers today |
| --- | --- |
| First word of an admonition that follows a closed sibling admonition | `One. Inner`: the sibling's text is included |
| First word of the second untitled card of a grid | `One. Inner`: the first card's text is included |
| First word of a paragraph right after an inner admonition closes, no blank line | `One. Inner` |
| First body word of a titled card | The card title and the word |
| **Any** word of an admonition title, nested or not | The whole outermost admonition |
| **Any** word of a card title | The whole grid |

These already work and must not change: the first body word of a titled admonition (the start marker ends the
title line, which is in the same block), a paragraph after an inner admonition and a blank line, and any other
body word.

### Cause

- `inlinePlaces()` never writes a start marker at the beginning of a line, because a line that starts with
  `<!--` opens an HTML block. It uses the end of the previous text line. When that line is an opening line, its
  `while (opening)` loop climbs to the text before the container, through every nested opening.
- When the previous line is a closing fence, or there is no text before, the inline place fails the page
  checks. `attempts()` then widens the start to the top-level block.
- A word of a title gets no inline place, so both ends widen to the top-level block.
- The renderer does not read thread markers in a card title: it shows them as text. An admonition title
  hides them correctly.

This is a specified rule, not a slip: `SwRS-MDOKFSTUDIO-REVIEW-046` S1 says "the line before the container
otherwise". The requirement changes with the code.

## What changes

### 1. Placement of a first body word (`src/core/comments/inFilePlacement.ts`)

- When the word opens its line and the previous text line is not text of the word's innermost container
  (it is an opening line, an option line, a card title, or the closing fence of a sibling or child), the first
  place tried is **a line of its own just before the word's line, inside that container**, with the same
  indentation or container prefix.
- Example: `:::{tip}`, then `<!-- COMMENT:t_x:start -->`, then `Inner<!-- COMMENT:t_x:end --> text.`
- The present places stay behind it, in their present order, as the fallback when that place fails a check.
- The rule holds for admonitions, `grid-item-card` and `grid-item`, at every depth, with colon and
  backtick fences, and when the container is in a list item.
- The first body word of a titled admonition keeps its present place.

The probe wrote this place by hand for all these kinds, LF and CRLF. The Studio page was unchanged, the
highlight was exactly the word, and the thread was read back. The page of a plain CommonMark reader does change:
see question 1.

### 2. Placement in a title

- A word of an admonition title or a card title takes both markers inline, right around the word:
  `:::{tip} <!-- COMMENT:t_x:start -->Inner<!-- COMMENT:t_x:end --> title`.
- For an admonition title, the probe showed both pages unchanged with these markers.
- For a card title, the renderer first has to hide the markers, as it does in an admonition title
  (`convertThreadMarkers` in `src/core/render/commentMarkers.ts` and the pass that builds the card title).
  Without markers, a card title renders exactly as today.

### 3. Page check

The check that compares the plain reader's page (`plainPage()`) follows the answer to question 1. The check of
the Studio page is not relaxed.

### 4. Requirements and documents

- `SwRS-MDOKFSTUDIO-REVIEW-046`: S1 (the first-character row, a new row for titles, the highlight row), and S4 if
  question 1 is accepted. Then `just requirements-update` and a dated entry in `requirements/tiers/log.md`.
- `SwRS-MDOKFSTUDIO-REVIEW-049` (thread moved from a comments file) and `-083` (moved edge of a thread) use
  the same planner. Read them and correct any sentence the new rule makes false.
- Every text that states the old rule: `docs/user/review-comments.md` (about line 62),
  `skills/writing-for-markdown-okf-schema-studio/SKILL.md` (about line 147) and its
  `references/examples.md` (about line 249), and the CFM specification, `docs/cfm/0.1/index.md` line 242
  (question 3).

## What does not change

- The thread block stays below the top-level block, for the first word as for any other word.
- Threads already in a document are not rewritten or moved.
- Placement in paragraphs, headings, list items, tables, code, images and footnotes outside the cases above.
- No setting, command, message or card is added.

## Out of scope

- Repairing threads that were saved with the old placement.
- The other known limits listed in `SwRS-MDOKFSTUDIO-REVIEW-046` S2.
- Titles and first words of tabs and dropdowns as a goal of their own. The probe showed that the first body
  word of a tab has the same fault (the tab title is highlighted too). If the shared rule fixes it, a test records it.

## Evidence

1. **Reproduction first.** Core tests in `test/core/comments/inFilePlacement.test.ts` for each row of the two
   reproduction tables, LF and CRLF, shown failing on the code before the fix. Each checks the written text,
   the block that holds the start marker, and the unchanged page.
2. **Real Studio window, before and after.** Select the first word on the page and comment, for: an admonition in
   an admonition, an admonition in a card, the second card, an admonition title and a card title. Report the
   saved source and the highlighted text. No image shows the username or the home folder.
3. **Highlight in Chromium.** In `test/page/commentInContainerInChromium.test.ts`, the marks are exactly the
   selected word for a nested admonition, a second card, a titled card's body and both kinds of title.
4. **Card title rendering.** A test in `test/core/render/commentMarkers.test.ts` that the markers are hidden in
   a card title.
5. **Nothing else moves.** The other existing placement tests pass unchanged. Only these assertions
   change, each with its reason, because they state the old rule:
   - `inFilePlacement.test.ts`, the rows that expect `Outer text.[S]` before `:::{tip}`, `Intro.[S]` before
     `:::{note}`, and `[S]` before `:::{note}` as the first block;
   - `commentInContainerInChromium.test.ts`, "a comment on the first word of an untitled note": the written
     source changes, the highlight stays `["First"]`.
   - The row for a GitHub alert (`Intro.[S]` before `> [!NOTE]`) follows question 2.
6. **Gates.** `just check` and `just preflight` pass. The real VS Code jobs pass on the branch
   (`gh workflow run ci.yml --ref <branch> -f heavy=true`).

## Questions for the Chief of Staff

1. **May the plain reader's page gain one paragraph break?** With the marker on its own line, a reader that does
   not know directives (GitHub, for example) shows `:::{tip}` and `Inner text.` as two paragraphs instead of one.
   Requirement 046 S4 forbids any such change today. No other tested place inside the block kept both pages
   unchanged, except when a blank line already follows the opening line, or when the body starts with a list
   or the fence uses backticks.
   *Recommendation: yes, for that paragraph break only, next to a directive's fence, option or title line.* If no,
   the marker of most untitled admonitions and cards cannot be inside the block. The fix would then cover
   titles, those exceptions and, at best, the wrong highlights.
2. **Are GitHub alerts (`> [!NOTE]`) included?** The request names admonitions and grids. A first word in an alert
   has the same fault, and the own-line place kept the Studio page unchanged. Its effect on
   GitHub's own alert display was not checked. *Recommendation: include them only if a check on GitHub shows the
   alert still displays as one; otherwise leave them as they are.*
3. **Does the CFM specification get a new version?** Version 0.1 says "when the passage opens a line, the start
   marker goes at the end of the line before". The new place contradicts it, and CONTRIBUTING.md asks for a
   new version when a rule of a published version changes. I did not check whether 0.1 is published.
   *Recommendation: apply that rule: a new version if 0.1 is published, an edit of 0.1 if not.*
