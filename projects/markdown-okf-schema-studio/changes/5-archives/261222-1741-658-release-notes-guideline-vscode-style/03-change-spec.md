# Release notes that explain each feature, in the VS Code style

## Goal

The owner, reviewing the 1.18.0 notes (PR #752, 2026-12-19): the tone of the paragraphs is wrong,
readers do not know what a feature is about; take the VS Code release notes as inspiration. The
release-notes rules of the project change so that a reader who never used a feature understands,
from its item alone, what it is, why they care, how to use it and what it does not do.

Sources: `intake/request.md` (the owner's words); `intake/owner-review-752.md`, the source of record
of the owner's seven review comments on PR #752, verbatim; `02-answers.md` (first round: Q1 to Q6;
second round, after the spec-critic: Q7 to Q12). Each answer is cited where it applies as "(A-Qn)".

## What changes

One file of the repository: `.agents/guidelines/release-process.guidelines.md`: its introduction
(line 8) and its section "Release notes" (subsections "Writing", "Structure", "Length", "Images",
"Self-check", plus a new example subsection). The steps of a release, "The kind", "Embedding API",
"Publishing", "Announcement thread" and "Hero image" keep their rules.

The new guideline text names no process role (no "Driver", "Inspector", "Coder", "Foreman",
"Chief of Staff"): `test/build/test_guideline_isolation.py`,
`test_no_project_rule_names_a_process_role`, fails on one. The roles named in "Evidence" below are
this specification's wording, not guideline text.

### 1. A feature item (subsection "Writing", list "Each highlight is ...")

Every change of kind feature gets its own highlight, in this shape (A-Q9, A-Q10):

1. **A plain title**: says what the feature is in a user's words, no project jargon, no internal
   name ("Move the edges of a comment on text", not "Comment edge grips").
2. **Three to four sentences**, in this order: what the feature is; the old behaviour, in one
   sentence (what the user had to do or could not do); the new one; how to use it (the gesture,
   command, setting or prompt that starts it) (A-Q5, A-Q10).
3. **At most two sentences of limits**, in plain words: what it does not do, where it does not
   apply, what is experimental. They do not count in the three to four (A-Q10).
4. **The screenshot, after the text**: the whole text comes first, limits included, then the
   picture, under the rules of "Images" (A-Q2). Nothing comes under the picture, except the short
   Markdown example of a new syntax (existing rule, kept).

### 2. A fix, restore or breaking highlight (subsection "Writing")

It takes two sentences: the old behaviour, then the new one, with no word budget (A-Q7). Its
heading keeps its kind's words ("Fixed: ...", "Restored: ...", what changed and what you must do),
then the picture.

### 3. Length (subsection "Length")

- A highlight is limited in sentences, not words: a feature item as section 1, a fix, restore or
  breaking highlight as section 2; the 40-word highlight budget is removed (A-Q1, A-Q7).
- The visible-part budget (120 words for a fix, restore or internal release, 250 for a feature or
  breaking one) counts the rest of the visible part: the highlights, the text and the table of the
  performance block are outside it (A-Q1, A-Q7, A-Q8).
- Subtitle (16 words) and smaller-change or folded lines (20 words, one sentence) are unchanged.

"Length" stays a judgement, not a check.

### 4. Performance (subsection "Writing", bullet "Performance"; subsection "Structure")

All performance gains of a release go into **one performance block**: one highlight, in the
feature shape: the old behaviour first, three to four sentences (A-Q8), then a table of at most
**five before/after rows** (columns: what you do, before, after) on the measures that matter most
to a user, then its picture. Figures measured elsewhere (a CI job, a test count, a second campaign)
are merged into that block, never a second performance section (owner's comments 4989646589 and
4989647383 in `intake/owner-review-752.md`). An estimated figure stays said as an estimate. Its
text and table are outside the 250-word budget (A-Q8).

The method text (machine, runs, load, the code measured) and the figures beyond the five rows,
over-limit figures included, go in the folded "Details" section (A-Q6). "Details" names the
measured code by its version or date, never by a commit hash (A-Q11). A user-facing known issue
keeps its `Known issue:` line in the visible part (existing "Bad news" rule), in one sentence, its
figures in "Details".

### 5. No internal identifiers (subsection "Writing")

The sentence "no ticket numbers, no requirement IDs, no internal terms ..." is extended to name
internal identifiers in general: commit hashes, requirement ids and their scenario numbers, error
codes and internal names of a component, change request numbers. It applies to the user sections:
the header, the highlights, the smaller changes, "All fixes" and "Details". The folded "For
contributors" section may name scenario ids and internal names such as `studio_not_built` (A-Q3).

A name the user types or sees on screen (a setting id, a command, a plugin name) is not an internal
identifier. The rule "Name a setting as a setting: the setting `markdownOkfSchemaStudio.…`, with its
default value and where to turn it on" stays as it is.

### 6. The 1.18.0 example (new subsection `### Example: 1.18.0`, last of "Release notes", before "Announcement thread")

Two examples, copied into the guideline (not linked to a commit), so it stays self-contained.

**What not to write**: each item of the 1.18.0 notes as first proposed in PR #752, next to the
owner's review comment on it, quoted verbatim from `intake/owner-review-752.md`, typos included
(A-Q4). The comments are the reasons, not text to copy. The CFM row joins two comments (4989627817
on the title, 4989639750 on the text); its labels "Title:" and "Text:" are this specification's,
not the owner's.

| Item as first proposed | Owner's comment |
| --- | --- |
| "## The Markdown that Studio renders has a specification" / "Collaborative Flavored Markdown 0.1 shows each example beside what Studio displays, with a Markdown copy to download: [read it on the project site]." | Title: "Markdown OKF Studio opens its Markdown customization as "CFM" specification". Text: "We are glad to open a specification on the adaption of CommonMark supported by Markdown OKF Schema studio Markdown for the Collaborative feature. This allows to declare WITHIN the markdown document threads, annotations. It supports annotating a word or a paragraph, even part of a picture or specific lines in source code." |
| "## Move the edges of a comment on text" / "Drag the grip at either end of the highlight to move that edge to another character of the block, in one undo step." | "A thread related to a text can now be finely adapted by grabing one of it edge and moving to the exact word you need to emphasis in the comments." |
| "## Fixed: a comment on a whole code block shows on the block", with a picture and no sentence | "You need to explain more what this feature is and what this change is about." |
| "## Comments and edits do less work" (CI job and test figures) and "## Editing a very large document is faster" (campaign figures), two sections | "This is part of CI performance. Do a block about performance increase with before/after on the meaningful scores (5 max)." and "Merge into the performnce improvment block" |
| "**Canvas in GitHub Copilot App**: the Copilot plugin opens workspace Markdown files in the Studio editor, and can ship with the canvas already built." (one line of the smaller changes) | "Add a section about the new feature: Github Copilot Canvas, what it is, what its look like, how to install it and its limitation (you need to ask to the agent to open a md into Markdown Studio canvas, you cannot do from the ui). Give a screenshot" |

In the guideline, the comments are quoted with the same text; the guideline does not name the
commit or the comment ids.

**The example to follow**: the edge-grip item as merged in 1.18.0
(`docs/releases-notes/2026-12-18-v1.18.0/release-notes.md`), quoted as is; the guideline
introduces it with "as merged in 1.18.0" and names no one who wrote it:

> ## ✋ Move the edges of a comment on text
>
> A comment thread on text is attached to a span of text, which Studio highlights. Previously, that
> span was fixed when you created the comment, so a comment that covered one word too few had to be
> deleted and written again. You can now adjust it finely: open the comment, then grab the grip at
> either end of the highlight and move that edge to the exact word you want to emphasise. The grips
> appear when the comment popover opens and while the pointer or the keyboard focus is on the
> highlight. An edge moves within the same block of text, and one undo step restores the previous
> span.
>
> `<img src="comment-edge-grips.png" alt="A comment on a sentence, with a grip at each end of its highlight and its popover open">`

A short line under it names its parts (A-Q10): what it is (sentence 1), the old behaviour
(sentence 2), the new one (sentence 3), how to use it (sentence 4), the limit (sentence 5), then
the screenshot.

### 7. Existing rules changed to fit

- Introduction, line 8, "The model is release 1.2.0.": becomes "The model of a release is 1.2.0;
  the model of a release-notes item is the 1.18.0 example in "Release notes"." (1.2.0 stays the
  model of the release folder, thread and hero image; the notes items follow the new example.)
- "Writing", "Each highlight is a heading ... then at most two sentences": replaced by sections 1
  and 2 (A-Q7, A-Q10).
- "Structure", item 3, "Two to four highlight sections ... each with at most two sentences":
  every feature has its own highlight, the performance block is one; above four highlights, the
  least important fixes move down to the smaller changes (A-Q9); each highlight takes the shape of
  its kind (sections 1, 2 and 4).
- "Length": as section 3.
- "Images": "the text does not describe the before again" is replaced by "old behaviour first":
  the text says the old behaviour in one sentence, then the new one, also when the picture is a
  before | after image (A-Q5). "When the picture shows the whole change, the highlight has no
  sentence" is removed, since every highlight now says its old behaviour (A-Q5, A-Q7).
- "Writing", "Never use": "'Before:' or 'Now:' labels" stays: the old behaviour is told in a
  sentence ("Previously, ..."), not with a label.
- "Structure", item 5, "Details": also holds the performance method and the figures beyond the
  block, the code named by version or date (A-Q6, A-Q11).

### 8. Self-check (subsection "Self-check")

The count becomes eleven (A-Q12):

- a new question, for every highlight, fixes included, and not for smaller-change or folded lines
  (A-Q9): "Could someone who has never used this feature explain what it does after reading the
  item?";
- question 7 also asks "Are all performance figures in one block of at most five rows?" (A-Q12),
  and reads the new "Length";
- question 8 also asks that no internal identifier appear outside "For contributors" (section 5).

The sentence before the list says "each question", so it needs no change; any other count of
questions in the file is updated.

## Out of scope

- The same change for chantier's own release-notes model: filed separately in the chantier
  planning (P1), per the request.
- Rewriting any published release notes, 1.18.0 included.
- A script check of the new rules: `scripts/release_notes.py --check` checks images and the
  Embedding API section only, and stays as it is; the rules stay judgement.
- The announcement thread and the hero image.
- No change under `src/`, `test/`, `requirements/`: no SwRS is touched, no requirements log entry.

## Evidence

- The diff of the PR touches `.agents/guidelines/release-process.guidelines.md` only. No
  `CHANGELOG.md` line; the pull request template's changelog checkbox says "No user-facing change".
- The guideline at the PR's head holds: line 8 as section 7; the feature shape of section 1; the
  two-sentence fix, restore and breaking highlight of section 2; the new "Length"; the one
  performance block of section 4, with method and extra figures in "Details" and no commit hash
  there; the identifier rule with its "For contributors" exception and its user-visible names; the
  self-check of section 8, eleven questions; the `### Example: 1.18.0` subsection with the five
  rows, the owner's comments identical to `intake/owner-review-752.md`, and the edge-grip text
  identical to the one in `docs/releases-notes/2026-12-18-v1.18.0/release-notes.md` at the same
  head (compare the texts, not a copy).
- No rule left in the file contradicts the new shape: the Inspector reads the introduction,
  "Writing", "Structure", "Length", "Images" and "Self-check" at the PR's head and names each
  sentence it checked against section 7.
- A dry run of the item-level questions of the new self-check: 3 (tone of the kind), 4 ("Fixed:"),
  5 (restore), 7 (sentence limits and the single performance block), 8 (consequence, banned
  constructions, identifiers), 9 (pictures) and the new question 11. The Inspector applies them to
  the "what not to write" items and to the edge-grip example: the CFM, edge-grip and code-block
  items fail question 11 at least; the two performance sections fail question 7; the canvas line,
  a smaller-change line to which question 11 does not apply, breaks the "Structure" rule that every
  feature has its own highlight; the edge-grip example passes all of them. The answers go in the
  CR's evidence.
- `uv run --no-sync --group docs --group release --group requirements pytest test/build/test_guideline_isolation.py`
  passes, `test_no_project_rule_names_a_process_role` included.
- `just preflight` passes (on Windows, its static and security stages; CI runs the rest).
- Commit type `docs:` (no scope), per `.agents/guidelines/git-commit-message.guidelines.md`.
