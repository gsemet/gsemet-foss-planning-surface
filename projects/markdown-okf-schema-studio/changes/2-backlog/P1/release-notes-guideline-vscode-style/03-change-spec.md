# Release notes that explain each feature, in the VS Code style

## Goal

The owner, reviewing the 1.18.0 notes (PR #752, 2026-12-19): the tone of the paragraphs is wrong,
readers do not know what a feature is about; take the VS Code release notes as inspiration. The
release-notes rules of the project change so that a reader who never used a feature understands,
from its item alone, what it is, why they care, how to use it and what it does not do.

Sources: `intake/request.md` (the owner's words), the owner's review comments on PR #752 (quoted
in section 5) and `02-answers.md` (2026-12-21: Q1, Q2, Q3 and Q5 answered by the owner, Q4 and Q6
decided by the Chief of Staff). Each answer is cited where it applies as "(A-Qn)".

## What changes

One file of the repository: `.agents/guidelines/release-process.guidelines.md`, section
"Release notes" (subsections "Writing", "Structure", "Images", "Self-check", plus a new example
subsection). The steps of a release, "The kind", "Embedding API", "Publishing", "Announcement
thread" and "Hero image" keep their rules.

### 1. A feature item (subsection "Writing", list "Each highlight is ...")

The rule for a highlight of kind feature is replaced by this shape, in this order:

1. **A plain title**: says what the feature is in a user's words, no project jargon, no internal
   name ("Move the edges of a comment on text", not "Comment edge grips").
2. **What it is and why a user cares, old behaviour first**: one sentence on the old behaviour
   (what the user had to do or could not do), then the new one (A-Q5). With what the feature is,
   this takes three to four sentences, no more (A-Q1).
3. **How to use it**: the gesture, command, setting or prompt that starts it, in plain sentences,
   within the same three to four.
4. **The limits in plain sentences**: what it does not do, where it does not apply, what is
   experimental.
5. **The screenshot, after the text**: the whole text comes first, limits included, then the
   picture, under the rules of "Images" (A-Q2). Nothing comes under the picture, except the short
   Markdown example of a new syntax (existing rule, kept).

A fix, restore or breaking item keeps the current rule: a heading in its kind's words, at most two
sentences, then the picture (A-Q1). Its first sentence also says the old behaviour (A-Q5).

### 2. Length (subsection "Length")

The limits are raised for feature items (A-Q1):

- a feature item is limited in sentences, not words: three to four sentences for what it is, the
  old and the new behaviour and how to use it, then its limits; the 40-word highlight budget no
  longer applies to it;
- a fix, restore or breaking highlight keeps at most two sentences and 40 words;
- the visible-part budget (250 words for a feature or breaking release) counts the rest of the
  visible part, not the feature items, which their sentence limit already bounds;
- subtitle (16 words) and smaller-change or folded lines (20 words, one sentence) are unchanged.

"Length" stays a judgement, not a check.

### 3. Performance (subsection "Writing", bullet "Performance"; subsection "Structure")

All performance gains of a release go into **one performance block**: one highlight, with at most
**five before/after rows** (a table, columns: what you do, before, after), on the measures that
matter most to a user. Figures measured elsewhere (a CI job, a test count, a second campaign) are
merged into that block, never a second performance section (owner on #752: "Do a block about
performance increase with before/after on the meaningful scores (5 max)" and "Merge into the
performnce improvment block"). An estimated figure stays said as an estimate.

The method text (machine, runs, load, commit measured) and the figures beyond the five rows,
over-limit figures included, go in the folded "Details" section (A-Q6). The block keeps its text,
its table and its picture; a user-facing known issue keeps its `Known issue:` line in the visible
part (existing "Bad news" rule), in one sentence, its figures in "Details".

### 4. No internal identifiers (subsection "Writing")

The sentence "no ticket numbers, no requirement IDs, no internal terms ..." is extended to name
internal identifiers in general: commit hashes, requirement ids and their scenario numbers, error
codes and internal names of a component, change request numbers. It applies to the user sections:
the header, the highlights, the smaller changes, "All fixes" and "Details". The folded "For
contributors" section may name scenario ids and internal names such as `studio_not_built` (A-Q3).

### 5. The 1.18.0 example (new subsection `### Example: 1.18.0`, last of "Release notes", before "Announcement thread")

Two examples, copied into the guideline (not linked to a commit), so it stays self-contained.

**What not to write**: each item of the 1.18.0 notes as first proposed (the notes file at commit
`e914f9367a56ab43f80e665296e68afa2c6a6bb4` of PR #752), next to the owner's review comment on it,
quoted verbatim, typos included (A-Q4). The comments are the reasons, not text to copy:

| Item as first proposed | Owner's comment |
| --- | --- |
| "## The Markdown that Studio renders has a specification" / "Collaborative Flavored Markdown 0.1 shows each example beside what Studio displays, with a Markdown copy to download: [read it on the project site]." | Title: "Markdown OKF Studio opens its Markdown customization as "CFM" specification". Text: "We are glad to open a specification on the adaption of CommonMark supported by Markdown OKF Schema studio Markdown for the Collaborative feature. This allows to declare WITHIN the markdown document threads, annotations. It supports annotating a word or a paragraph, even part of a picture or specific lines in source code." |
| "## Move the edges of a comment on text" / "Drag the grip at either end of the highlight to move that edge to another character of the block, in one undo step." | "A thread related to a text can now be finely adapted by grabing one of it edge and moving to the exact word you need to emphasis in the comments." |
| "## Fixed: a comment on a whole code block shows on the block", with a picture and no sentence | "You need to explain more what this feature is and what this change is about." |
| "## Comments and edits do less work" (CI job and test figures) and "## Editing a very large document is faster" (campaign figures), two sections | "This is part of CI performance. Do a block about performance increase with before/after on the meaningful scores (5 max)." and "Merge into the performnce improvment block" |
| "**Canvas in GitHub Copilot App**: the Copilot plugin opens workspace Markdown files in the Studio editor, and can ship with the canvas already built." (one line of the smaller changes) | "Add a section about the new feature: Github Copilot Canvas, what it is, what its look like, how to install it and its limitation (you need to ask to the agent to open a md into Markdown Studio canvas, you cannot do from the ui). Give a screenshot" |

**The example to follow**: the edge-grip item as merged in 1.18.0
(`docs/releases-notes/2026-12-18-v1.18.0/release-notes.md` on `main`, rewritten by the release
Driver in #752), quoted as is:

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

A short line under it names its parts: what it is (first sentence), the old behaviour (second),
the new one and how to use it (third), the limits (last two), then the screenshot.

### 6. Existing rules changed to fit

- "Writing", "Each highlight is a heading ... then at most two sentences": kept for fix, restore
  and breaking items; a feature item follows section 1 (A-Q1).
- "Structure", item 3: "Two to four highlight sections" stays (A-Q5), the performance block
  counting as one; "each with at most two sentences" becomes "each in the shape of its kind (see
  Writing)".
- "Length": as section 2 (A-Q1).
- "Images": "the text does not describe the before again" is replaced by "old behaviour first":
  the text says the old behaviour in one sentence, then the new one, also when the picture is a
  before | after image (A-Q5). "When the picture shows the whole change, the highlight has no
  sentence" is removed, since every entry now says its old behaviour (A-Q5).
- "Writing", "Never use": "'Before:' or 'Now:' labels" stays: the old behaviour is told in a
  sentence ("Previously, ..."), not with a label.
- "Structure", item 5, "Details": also holds the performance method and the figures beyond the
  block (A-Q6).

### 7. Self-check (subsection "Self-check")

A new question is added, which makes eleven:

> Could someone who has never used this feature explain what it does after reading the item?

Question 7 ("is every budget of Length kept?") reads the new "Length". Question 8 also asks that
no internal identifier appear outside "For contributors". The sentence before the list says "each
question", so it needs no change; any other count of questions in the file is updated.

## Out of scope

- The same change for chantier's own release-notes model: filed separately in the chantier
  planning (P1), per the request.
- Rewriting any published release notes, 1.18.0 included.
- A script check of the new rules: `scripts/release_notes.py --check` checks images and the
  Embedding API section only, and stays as it is; the rules stay judgement, read by the release
  Driver and the owner.
- The announcement thread and the hero image.
- No change under `src/`, `test/`, `requirements/`: no SwRS is touched, no requirements log entry.

## Evidence

- The diff of the PR touches `.agents/guidelines/release-process.guidelines.md` only (plus a
  `CHANGELOG.md` line if the project's changelog rule asks for one for a guideline change).
- The guideline at the PR's head holds: the feature shape of section 1 (text first, then the
  screenshot); the two-sentence rule kept for fix, restore and breaking items; the new "Length";
  the one performance block of at most five rows, with method and extra figures in "Details"; the
  identifier rule with its "For contributors" exception; the eleventh self-check question, worded
  as above; the `### Example: 1.18.0` subsection with the five rows, the owner's comments verbatim,
  and the edge-grip text identical to the one in
  `docs/releases-notes/2026-12-18-v1.18.0/release-notes.md` at the same head (compare the two
  texts, not a copy).
- No rule left in the file contradicts the new shape: the Inspector reads "Writing", "Structure",
  "Length", "Images" and "Self-check" at the PR's head and names each sentence it checked against
  section 6.
- A dry run: the Inspector applies the eleven questions to the "what not to write" items and to
  the edge-grip example; every bad item fails at least one question (the new one at least for the
  CFM, edge-grip, code-block and canvas items; the performance one for the two performance
  sections), and the edge-grip example passes all of them. The answers go in the CR's evidence.
- `uv run --no-sync --group docs --group release --group requirements pytest test/build/test_guideline_isolation.py`
  passes (the guideline stays a project rule that never links to the process guideline).
- `just preflight` passes (on Windows, its static and security stages; CI runs the rest).
- Commit type `docs:` (no scope), per `.agents/guidelines/git-commit-message.guidelines.md`.
