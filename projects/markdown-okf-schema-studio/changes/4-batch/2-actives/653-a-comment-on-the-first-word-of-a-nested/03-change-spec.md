# Make a first-word comment start on the word the reader selected

Short name: `nested-first-word`. Destination: running batch batch-16. Priority: P1. Kind: fix.
Order: after CR-652 (`consecutive-comments-orphan-existing-thread`, merged). It absorbs the inbox item `edge-to-block-start` (section 5b).

Fourth revision, written by the Chief of Staff from the dedicated grill of 2026-12-21 (`02-answers.md`, section "Dedicated
grill"). It replaces the third revision entirely: its decision table, its reading rule "the marker above the outermost container"
and its six questions are void. Measures: `prototypes/01-placement-trial/` and `prototypes/02-simple-rules-trial/`.

In this document `[S]` and `[E]` stand for `<!-- COMMENT:t_x:start -->` and `<!-- COMMENT:t_x:end -->` only inside the tables;
the examples show the real markers.

## Goal

A reader who comments on the first word of a block gets a thread that starts on that word: in the source, in the highlight, in the
thread's passage, in the edge grips and when an edge is moved. The owner's bug: in an admonition or a grid card, nested or not, a
comment on the first word is written from the outermost level, and its highlight takes text that was not selected.

The start marker now goes in one of five places, the catalogue below (R0 to R4 and one exception), validated by the owner. Nothing
is refused for its place. A thread written in an old place is read right at once and rewritten into the catalogue at the next save.

## The owner's decisions (2026-12-21)

- **No effect on the rendering comes first** ("Il faut une manière de mettre ce commentaire qui n'ait pas d'impact sur le rendu, c'est
  primordial"), for every reader that renders the block: MyST-Parser, Sphinx, mystmd (notes), GitHub and plain CommonMark readers for
  what they render.
- **Accepted:** "Si éventuellement ça veut dire qu'une ligne vide apparaîtra sur GitHub temporairement je peux vivre avec". The paragraph
  break that GitHub and the plain readers add inside a `:::` body they already show as raw text is accepted.
- **A line never starts with the start marker followed by text** (a CommonMark HTML block would swallow the line's Markdown).
  A line holding only the start marker is fine.
- **No glued form:** the start marker is never written at the end of the text before the word, except on a continuation line of the
  same paragraph (the exception).
- **No new marker form.**
- **Q11:** a selection that starts in a block's title and goes into its body selects the whole block.
- **Q12:** "il faut aligner au chargement sur un format valide": a thread in an old form is brought to the catalogue's form.
- **CFM stays 0.1:** "met à jour la spec en la gardant en 0.1". CFM 0.1 is edited in place, no 0.2. This departs from the version rule of
  CONTRIBUTING.md ("The CFM specification": a changed rule makes a new version). It is the owner's word; the pull request states it.

## The Chief of Staff's readings (not said by the owner, flagged to them)

1. **Q12, "au chargement":** what the reader sees is right from the load; the file is rewritten at the next save, never by opening alone
   (CR-652's guarantee). See "Old forms".
2. **A word of a container title** (`:::{admonition} Title`, card, tab, dropdown) is R1: its line opens with a sign that keeps inline
   content. The grill's R1 list names headings, table cells and task items only.
3. **Q11 beyond the container:** a selection from a title that ends past the container's end widens to the top-level block, as today.

## Reproduction (on `main` at `66d7ea18`, kept from the third revision)

| First word of | Today |
| --- | --- |
| A paragraph after a paragraph | `Intro.[S]`, blank line, `Inner[E] text.`: right highlight, glued marker |
| A later list item | `- one[S]` / `- Inner[E] …` |
| An untitled admonition after a paragraph | `Intro.[S]` outside the admonition; the thread has no edge grips |
| An untitled admonition, first child 2 or 3 levels deep | End of the paragraph before the **outermost** admonition |
| A titled admonition, a titled card body, the first tab | The highlight takes the title(s) and the word |
| An admonition after a closed sibling, the second untitled card | The highlight takes the sibling's text: `One. Inner` |
| A footnote | The whole footnote is highlighted |
| Any word of an admonition, card or tab title | The whole outermost block is highlighted |
| An admonition or top-level paragraph right after `:::`, no blank line | "The comment cannot be placed here." |

Cause: `inlinePlaces()` in `src/core/comments/inFilePlacement.ts` falls back to the end of the previous text line, climbing out of
every nested opening; `attempts()` widens to the top-level block when a page check fails; reading takes the first character after the
marker as the start, even when it is `:::{note}`, an option or a title. The old rule is written in `SwRS-MDOKFSTUDIO-REVIEW-046` S1
and in CFM 0.1 ("Where the markers go").

## The catalogue: where the start marker goes

The end marker does not change: inline right after the last selected character, as today.

### R0. The word does not open a line

Inline, right before the word, as today.

```markdown
Il faut <!-- COMMENT:t_x:start -->installer<!-- COMMENT:t_x:end --> le **serveur**.
```

### R1. The line opens with a sign that keeps its content inline

`##` heading (ATX), table cell with pipes, task item after its box `[ ]` / `[x]`, and a word of a container title (`:::{admonition}`,
card, tab or dropdown title): inline, right after the sign.

```markdown
## <!-- COMMENT:t_x:start -->Installation<!-- COMMENT:t_x:end --> du serveur

- [x] <!-- COMMENT:t_x:start -->Installer<!-- COMMENT:t_x:end --> le **serveur**

| <!-- COMMENT:t_x:start -->Nom<!-- COMMENT:t_x:end --> | Rôle |
| --- | --- |
| web | front |
```

A table without outer pipes, any cell that opens its row (header row included): Studio adds outer pipes to **every row of that table**,
then places the marker inline after the first pipe. The pipes stay when the thread is deleted (the one exception to "deleting gives the
document back byte for byte").

```markdown
Nom | Rôle
--- | ---
web | front
```

becomes

```markdown
| <!-- COMMENT:t_x:start -->Nom<!-- COMMENT:t_x:end --> | Rôle |
| --- | --- |
| web | front |
```

### R2. The line opens with text

The marker alone on the line just above the word's line, **inside the same block**, with the same prefix (`> `) or indentation.
It covers: a paragraph (first in the document, after a blank line, under a heading, after a code block, rule, image, table, list,
HTML block or closed `:::`); a setext heading; a quote and its later paragraphs; a definition and its term; a paragraph in `<div>` or
`<details>`; a GitHub alert body; the body of an admonition, card, `grid-item`, tab or dropdown at any depth, the second and later card
or tab included, under its title and option lines; a block that touches the one before with no blank line; a later paragraph of a list
item.

```markdown
Intro.

<!-- COMMENT:t_x:start -->
Inner<!-- COMMENT:t_x:end --> text.
```

```markdown
> [!NOTE]
> <!-- COMMENT:t_x:start -->
> Installer<!-- COMMENT:t_x:end --> le **serveur**.
```

```markdown
::::{note}
:::{admonition} Avant de commencer
:class: tip
<!-- COMMENT:t_x:start -->
Installer<!-- COMMENT:t_x:end --> le `serveur` prend dix minutes.
:::
::::
```

```markdown
::::{grid} 2
:::{grid-item-card}
Préparer la machine.
:::
:::{grid-item-card}
:class: tip
<!-- COMMENT:t_x:start -->
Installer<!-- COMMENT:t_x:end --> le **serveur**.
:::
::::
```

```markdown
- Préparer la machine.

  <!-- COMMENT:t_x:start -->
  Ensuite<!-- COMMENT:t_x:end --> installer le **serveur**.
```

### R3. The first word of a list item or of a footnote

The marker alone after the mark; the text moves to the next line, indented to the item's content. One form for every item: bullet or
numbered, first or later, tight or loose, any depth. A task item is R1, not R3.

```markdown
1. Préparer
2. <!-- COMMENT:t_x:start -->
   Installer<!-- COMMENT:t_x:end --> le `serveur`
3. Tester
```

```markdown
Texte[^1].

[^1]: <!-- COMMENT:t_x:start -->
    Installer<!-- COMMENT:t_x:end --> le **serveur**.
```

An item whose first word sits in emphasis (`- **Inner** text`): a selection that starts at the emphasis mark keeps R3 (marker before the mark); a selection that starts at the word, after the mark, is R0 inside the emphasis (`- **<start>Inner**`). Both read valid in every reader measured (round 3 correction of the earlier "keeps R3 whatever the item holds").

### R4. A whole block

Code, math, raw HTML, a diagram, a figure, an image alone, and (Q11) a selection that starts in a container's title and ends in its
body: the start marker alone on its line before the block, the end marker alone on its line after it, as today for code. For Q11 the
block is the container whose title holds the selection's start; when the selection ends beyond that container, today's widening to the
top-level block applies.

### Exception: a continuation line of the same paragraph

A word that opens a line continuing the paragraph (or list item, or quote paragraph) of the line before: the marker at the end of the
previous line, as today (before its hard break, if any). An own line would split the paragraph in every reader.

### Accepted costs (owner, 2026-12-21)

- R2 inside a `:::` body or an alert body: GitHub and the readers that show `:::` (or `[!NOTE]`) as raw text show one more paragraph
  break in that raw text. Readers that render the block (MyST-Parser, Sphinx, mystmd for notes, GitHub for alerts) are unchanged.
- R3: MyST-Parser and Sphinx drop the list's class `simple`. The list gets taller in the `basic` and `alabaster` themes (three items:
  54 to 86 px, 71 to 105 px), unchanged in furo, sphinx_rtd_theme, pydata and book themes. mystmd adds an empty paragraph in a loose
  list. Readers without footnote support show one more break in a footnote's raw text.
- mystmd shows cards and tabs as code, so a marker in them shows, as any marker there does today.
- R1 table pipes: Python-Markdown in a `:::` body and mistune in a list or quote already show no table; their raw text gets the pipes.
- Titles (with reading 2 above): Sphinx and MyST-Parser build a class from an admonition's title, so a marker in the title changes that
  class, as a comment inside a title already does today. Not in the owner's list; flagged with reading 2.
- GitHub drops a space in the hidden permalink label of a heading holding any comment (already true today).

## Reading: where a passage starts

One function in `src/core/comments/` resolves the start of a thread from the source; everything that needs the start uses it: the page
highlight (`convertThreadMarkers` in `src/core/render/commentMarkers.ts`), the passage and the edge grips (`textBetween()` in
`src/core/comments/inFileSource.ts`, `retarget: "text"`), the move planner (`planTextMove()` in `src/core/comments/inFileTextMove.ts`,
which uses it instead of `START_LEAD`), the planner's own check, and the old-form rewrite. Deletion and repair still remove or rewrite
the marker at its raw position.

**Rule.** When the end marker stands in text and only white space follows the start marker on its line, the passage starts at the next
visible content after the marker. Skipped: blank lines, prefixes and marks (`>`, list, task, footnote, definition and alert marks),
container opening lines with no title, option lines, closing `:::` lines, the `---` row of a table, other threads' markers and thread
blocks. A title is visible content: the passage starts in it. In every other case the passage starts where it does today; a whole-block
comment (end marker on a line of its own) is one of them.

| Source | Passage starts at |
| --- | --- |
| R2 `[S]` / `Inner[E] text.` | `Inner` |
| R2 in a card: `:::{grid-item-card}` / `:class: tip` / `[S]` / `Inner[E] …` | `Inner` |
| R3 `2. [S]` / `   Inner[E] …` | `Inner` |
| Old: `Intro.[S]` / blank / `Inner[E] text.` | `Inner` |
| Old: `Intro.[S]` / blank / `:::{note}` / `:::{tip}` / `Inner[E] …` | `Inner` |
| Old: `Intro.[S]` / blank / `:::{admonition} Title two` / `Inner[E] …` | `Title` (then Q11: the whole admonition, see below) |
| Old: `[S]` own line / `:::{admonition} Title two` / `Inner[E] …` | `Title` (same) |

## Old forms: brought to the catalogue (Q12)

Threads written before this change stay valid and are read with the rule above from the moment the document opens: highlight, passage
and grips are right before anything is written.

Then the source is rewritten into the catalogue's form **at the next save**, by the repair that already moves an old start marker before a
heading (`planMarkerRepair` in `src/core/comments/inFileRepair.ts`, `SwRS-MDOKFSTUDIO-REVIEW-055`, run by the session's will-save
event). Opening a document never writes it (CR-652's guarantee, kept). This is the Chief of Staff's reading of "au chargement": aligned
when loaded for everything the reader sees, written to the file on the first save. To be confirmed by the owner; a change to "rewrite
the buffer when the document opens" would only move the trigger, not the rules.

The rewrite moves the start marker of a thread whose resolved start is not where the catalogue would write it for that start:

- Resolved start on a body or paragraph word: the start marker moves to the catalogue place for that word (R1, R2 or R3); the end
  marker stays.
- Resolved start in a container's title and end marker in its body (Q11): the thread becomes a whole-block thread on that container
  (R4): start alone before it, end alone after it. The highlight grows to the block, as Q11 wants.
- Already in the catalogue's place, or a whole-block thread: nothing moves.

Nothing else of the source changes; the thread block and the comments are untouched; the repair never blocks a save (as today); it
follows the review-comments setting and workspace trust, as REVIEW-055 S3.

## What changes

### 1. Placement (`src/core/comments/inFilePlacement.ts`, `planCreate()` in `src/core/comments/inFileThreads.ts`)

- `inlinePlaces()` and `attempts()` follow the catalogue; the header comment that states the old rule is rewritten. `MarkerPlace`
  learns an own-line place (line end and prefix or indentation) and the R3 split (marker after the mark, text to the next line with the
  item's content indentation), and the R1 table-pipe rewrite.
- The page checks stay, with one change: the plain-reader check (`plainPage()`) accepts, for an R2 marker inside a `:::` body or an
  alert body, the single paragraph split at the marker's line; any other difference still fails. The Studio page check is unchanged:
  same page, hidden marker elements only. A new check: the start resolved from the written source is the first selected character.
- When a check fails, today's fallback (the whole top-level block) applies. The glued end of the previous line is no longer an attempt,
  except for the continuation line.
- CR-652's rule holds: no marker on a line that holds a thread block, no other thread changed (`sameOtherThreads`).
- Deleting a thread gives the document back byte for byte: an own-line marker goes with its whole line; R3 joins the text back after
  the mark (`2. Installer…`); only R1's added table pipes stay.
- The refusal of a top-level paragraph or admonition right after `:::` with no blank line goes: R2 places it.

### 2. Reading (new function in `src/core/comments/`, used as listed above)

The rule of "Reading". Threads on the first word of a nested admonition or a card get `retarget: "text"`, hence their grips.

### 3. Old-form rewrite (`src/core/comments/inFileRepair.ts`)

`planMarkerRepair` grows from the heading case to every rule of "Old forms". The heading case is R1 and stays covered.

### 4. Studio's renderer

Each catalogue place hides the marker and highlights exactly the selected word, and the page without markers renders as today. To
check and fix where needed: an own-line marker under `> [!NOTE]` keeps the alert (`src/core/render/mystGithubAlerts.ts`, and the alert
pattern of `src/core/mapping/rawCopyScan.ts`); markers in card and tab titles are hidden (`src/core/render/mystGridToctree.ts`); an R3
marker keeps the item and its first paragraph; a footnote's start element is in the footnote.

### 5. The permanent matrix test

- One case list, `test/core/comments/placementMatrix.cases.json`: every row of the catalogue and of "Reading", first, middle and last
  word, LF and CRLF, with the document the planner writes and the word the passage starts at.
- JavaScript part, `test/core/comments/placementMatrix.test.ts` (`just unit`, hence `just check`): the planner writes the listed
  documents, Studio reads back the selected word, and the page with and without markers is the same in the readers of the lock files
  (`markdown-it` presets, `marked`, mystmd's `myst-parser`, Studio).
- Python part, `sphinx/tests/test_comment_placement_matrix.py` (`just sphinx-check`): the same list in `markdown-it-py`, MyST-Parser and
  Sphinx, one Sphinx build for all.
- A difference fails and prints the case, the reader and both pages. The only allowed differences are written in the case list, each
  with its reason (an accepted cost above, or what the end marker alone already causes).
- No new package in the lock files. Each part runs in about a minute.

### 5b. Moving a start edge back to the first character (absorbs `edge-to-block-start`)

The inbox item `edge-to-block-start` (the owner's bug: the start grip cannot be dragged back to the start of its block, "The comment
cannot be placed here.") is folded into this change and abandoned. Its measures, on `main` at `66d7ea18` with `planTextMove`: the end
edge reaches the last character everywhere; the start edge to the first character is **refused** in an untitled admonition (with or
without option lines, colon or backtick fence), a GitHub alert, a task item, a paragraph under a target line `(tgt)=`, a footnote, the
first cell of a `list-table`, the first paragraph of a tab, and in a quote after a table, raw HTML or display math, or a list item after
a rule; in the second paragraph of a quote it is accepted but **the grips disappear**.

Cause: `START_LEAD` in `src/core/comments/inFileTextMove.ts` checks characters, and `textBetween()` skips only blanks. Fix here:

- A moved start is placed by the catalogue, as a new comment on the same words, and checked by the reading function (section 2), not
  by `START_LEAD`, which goes. Since R2 and R3 keep the marker inside the word's block, no place takes in another block's text: the
  question "refuse or widen" of `edge-to-block-start` no longer arises.
- Still refused with "The comment cannot be placed here.": an empty passage, crossed edges, a passage in another block or outside the
  document.
- Every accepted move keeps a text thread with both grips (second paragraph of a quote included).
- A task item is a list item: `classifyMove` (`src/core/comments/threadMoveChange.ts`) updates it in place, or
  `SwRS-MDOKFSTUDIO-REVIEW-083` S3 states the exception.
- `SwRS-MDOKFSTUDIO-REVIEW-083`: a scenario for an edge moved to the first and to the last character of each block above, grips kept;
  S2 states the refusals that remain. The three existing tests that expect a refusal after a table or raw HTML in a quote and after a
  rule in a list now expect the catalogue's place.
- The code grips (`src/page/modules/codeRetarget.ts`) do not change.

### 6. Requirements

- `SwRS-MDOKFSTUDIO-REVIEW-045` (reading): the reading rule and its table, as a clarification.
- `SwRS-MDOKFSTUDIO-REVIEW-046` (writing): S1 becomes the catalogue; S2 lists the accepted costs and drops the limits that go (the
  refusal after `:::`); S4 names the matrix test; S7 covers the new places.
- `SwRS-MDOKFSTUDIO-REVIEW-055` (repair on save): from the heading case to every old form; title and description follow.
- `-049`, `-064`, `-082`, `-083` (moves, grips, moved edges): correct any sentence the new places make false.
- `just requirements-update` and a dated entry in `requirements/tiers/log.md`.

### 7. CFM 0.1, in place (owner's word)

`docs/cfm/0.1/index.md`, "Where the markers go": the catalogue replaces "when the passage opens a line, the start marker goes at the
end of the line before" (and CR-652's added clause). It states that a line never starts with the start marker followed by text, the
reading rule, Q11, and that old forms are read and rewritten. Its examples and `test/core/render/cfm-spec-examples/0.1.json` agree.
The pull request says, under the owner's decisions, that 0.1 is edited in place against CONTRIBUTING.md's version rule, on the owner's
word of 2026-12-21.

### 8. Other texts

`docs/user/review-comments.md` (from "The markers go exactly around the selected text"); the writing skill
`skills/writing-for-markdown-okf-schema-studio/SKILL.md` and `references/examples.md` (its sentence forbidding a marker after
`> [!NOTE]` changes); `CHANGELOG.md`: one `fix:` line under Unreleased with `(CR-653 nested-first-word, PR #<n>)`.

## What does not change

The end marker's place; the thread block below its top-level block; a whole-block comment on code, math or an image; the marker
format; no setting, command or message is added.

## Out of scope

A comment refused because its thread block has no place; the other limits of REVIEW-046 S2 that this change does not name; a parser
not in the lock files; moving an edge into another block.

## Evidence

1. **Reproduction first:** core tests in `test/core/comments/inFilePlacement.test.ts` for each row of the reproduction table, LF and
   CRLF, failing before the fix: written text, resolved start, both pages.
2. **Catalogue:** one test per R0 to R4 example of this document and the exception, written text exact.
3. **Reading:** the resolver on each row of its table, with another thread's marker or block between.
4. **Old forms:** `test/core/comments/inFileRepair.test.ts` for each rule of "Old forms", and a session test that opening writes
   nothing and the save writes the catalogue form (`test/session/commentRepairOnSave.test.ts`).
5. **Deletion:** for each place, deleting the thread restores the document (table pipes apart).
6. **Matrix:** both parts pass; the report shows them failing when one place is made unsafe (a marker opening a line with text).
7. **GitHub:** the final examples of this document sent once to GitHub's renderer with neutral text, one request at a time; the result
   in the report.
8. **Chromium highlight** (`test/page/commentInContainerInChromium.test.ts`): exactly the selected word, with both grips, for the nested
   admonition, a titled admonition body, a second card, a tab, a list item, an alert, a footnote and a title word.
9. **Moves** (`test/core/comments/inFileTextMove.test.ts`, LF and CRLF): one case per block of section 5b, start edge to the first
   character and end edge to the last, failing before the fix; after it, the thread stays `retarget: "text"`, the thread block and a
   second thread are unchanged, a move back is accepted, undo gives the former source. Page test
   `test/page/textGripDragInChromium.test.ts`: a drag to the first character of an untitled admonition and of a task item. The real
   window of item 10 also drags the start grip back to the first character in a paragraph, a list item, a task item, a table cell, an
   untitled admonition, an alert and a quote.
10. **Real Studio window, before and after:** select the first word on the page and comment, for the owner's case (first word of a
    nested admonition and of a card), a list item and a paragraph; report the saved source, the highlight and the grips. No image shows
    the username or the home folder.
11. **Gates:** `just check`, `just preflight` (Windows: its stages), the heavy CI on the branch
    (`gh workflow run ci.yml --ref <branch> -f heavy=true`).
