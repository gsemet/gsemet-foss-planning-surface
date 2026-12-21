# Release notes that explain each feature, in the VS Code style

## Goal

The owner, reviewing the 1.18.0 notes (PR #752, 2026-12-19): the tone of the paragraphs is wrong,
readers do not know what a feature is about; take the VS Code release notes as inspiration. The
release-notes rules of the project change so that a reader who never used a feature understands,
from its item alone, what it is, why they care, how to use it and what it does not do.

Source of every decision below: `intake/request.md` (the owner's words) and the owner's review
comments on PR #752, read from his pending review (quoted in "The 1.18.0 example" below). The CR
has no `01-intent.md` or `02-answers.md`: what the request leaves open is in "Questions for the
Chief of Staff", not decided here.

## What changes

One file of the repository: `.agents/guidelines/release-process.guidelines.md`, section
"Release notes" (subsections "Writing", "Structure", "Self-check"; "Images" only where named
below). The steps of a release, "The kind", "Embedding API", "Publishing", "Announcement thread"
and "Hero image" keep their rules.

### 1. A feature item (subsection "Writing", list "Each highlight is ...")

The rule for a highlight of kind feature is replaced by this shape, in this order:

1. **A plain title**: says what the feature is in a user's words, no project jargon, no internal
   name ("Move the edges of a comment on text", not "Comment edge grips").
2. **A first sentence that says what the feature is about and why a user cares**, the old
   behaviour first: what the user had to do or could not do before, then what the feature gives
   ("Previously, that span was fixed when you created the comment, so a comment that covered one
   word too few had to be deleted and written again.").
3. **How to use it**: the gesture, command, setting or prompt that starts it, in one or two plain
   sentences.
4. **A screenshot after the paragraph**, under the rules of "Images".
5. **The limits in plain sentences**: what it does not do, where it does not apply, what is
   experimental.

The existing "at most two sentences, then the picture, nothing under the picture" rule no longer
applies to a feature item (see question 1 for fix, restore and breaking items and for the word
budgets).

### 2. Performance (subsection "Writing", bullet "Performance"; subsection "Structure")

All performance gains of a release go into **one performance block**: one highlight, with at most
**five before/after rows** (a table, columns: what you do, before, after), on the measures that
matter most to a user. Figures measured elsewhere (a CI job, a test count, a second campaign) are
merged into that block, never a second performance section (owner on #752: "Do a block about
performance increase with before/after on the meaningful scores (5 max)" and "Merge into the
performance improvement block"). An estimated figure stays said as an estimate.

### 3. No internal identifiers (subsection "Writing")

The existing sentence "no ticket numbers, no requirement IDs, no internal terms ..." is extended to
name internal identifiers in general: commit hashes, requirement ids and their scenario numbers,
error codes or internal names of a component, change request numbers. Where this rule stops (the
folded "For contributors" section) is question 3.

### 4. Self-check (subsection "Self-check")

A new question is added to the list, which becomes eleven questions:

> Could someone who has never used this feature explain what it does after reading the item?

The other ten questions stay; question 7 ("is every budget of Length kept?") follows the answer to
question 1 below. The sentence before the list says "each question" (not "ten"), so it needs no
change; if a count of questions appears anywhere else in the file, it is updated.

### 5. The 1.18.0 example (new subsection, last of "Release notes", before "Announcement thread")

A new subsection `### Example: 1.18.0` holds two quoted examples, copied into the guideline (not
linked to a commit), so the guideline stays self-contained:

**What not to write**: each item of the 1.18.0 notes as first proposed (the notes file at commit
`e914f9367a56ab43f80e665296e68afa2c6a6bb4` of PR #752), each followed by the owner's review comment
on it, as the reason:

| Item as first proposed | Owner's comment |
| --- | --- |
| "## The Markdown that Studio renders has a specification" / "Collaborative Flavored Markdown 0.1 shows each example beside what Studio displays, with a Markdown copy to download: [read it on the project site]." | Title: "Markdown OKF Studio opens its Markdown customization as "CFM" specification". Text: "We are glad to open a specification on the adaption of CommonMark supported by Markdown OKF Schema studio Markdown for the Collaborative feature. This allows to declare WITHIN the markdown document threads, annotations. It supports annotating a word or a paragraph, even part of a picture or specific lines in source code." |
| "## Move the edges of a comment on text" / "Drag the grip at either end of the highlight to move that edge to another character of the block, in one undo step." | "A thread related to a text can now be finely adapted by grabing one of it edge and moving to the exact word you need to emphasis in the comments." |
| "## Fixed: a comment on a whole code block shows on the block", with a picture and no sentence | "You need to explain more what this feature is and what this change is about." |
| "## Comments and edits do less work" (CI job and test figures) and "## Editing a very large document is faster" (campaign figures), two sections | "This is part of CI performance. Do a block about performance increase with before/after on the meaningful scores (5 max)." and "Merge into the performance improvement block" |
| "**Canvas in GitHub Copilot App**: the Copilot plugin opens workspace Markdown files in the Studio editor, and can ship with the canvas already built." (one line of the smaller changes) | "Add a section about the new feature: Github Copilot Canvas, what it is, what its look like, how to install it and its limitation (you need to ask to the agent to open a md into Markdown Studio canvas, you cannot do from the ui). Give a screenshot" |

The owner's comments are quoted as he wrote them (typos kept, marked `[sic]` once or not at all:
see question 4); they are the reasons, not text to copy.

**The example to follow**: the edge-grip item as merged in 1.18.0
(`docs/releases-notes/2026-12-18-v1.18.0/release-notes.md` on `main`, rewritten by the release
Driver in #752):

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

A short line under it names its parts: what it is (first sentence), the old behaviour and why you
care (second), how to use it (third), the limits (last two), then the screenshot.

### 6. Rules that contradict the new shape

These existing rules of the guideline contradict the request; each is changed only as the answer
to its question says (questions 1, 2 and 5):

- "Writing": "at most two sentences, then the picture. Nothing comes under the picture".
- "Structure", item 3: "Two to four highlight sections ... each with at most two sentences".
- "Length": each highlight's text at most 40 words; the visible part at most 250 words for a
  feature release.
- "Images": "When the change replaces a behaviour you can see, the picture puts the before and the
  after side by side in one image, and the text does not describe the before again", and "When the
  picture shows the whole change, the highlight has no sentence".
- "Writing", "Never use": "'Before:' or 'Now:' labels" stays (the old behaviour is told in a
  sentence, "Previously, ...", not with a label).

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
- The guideline at the PR's head holds: the five-part feature shape; the one performance block of
  at most five rows; the internal-identifier rule; the eleventh self-check question, worded as in
  the request; the `### Example: 1.18.0` subsection with the five "what not to write" rows and the
  edge-grip text identical to the one in `docs/releases-notes/2026-12-18-v1.18.0/release-notes.md`
  at the same head (compare the two texts, not a copy).
- No rule left in the file contradicts the new shape: the Inspector reads "Writing", "Structure",
  "Length", "Images" and "Self-check" at the PR's head and names each sentence it checked against
  section 6 above.
- A dry run: the Inspector applies the eleven questions to the "what not to write" items and to
  the edge-grip example; every bad item fails at least one question (the new one at least for the
  CFM, edge-grip, code-block and canvas items; the performance one for the two performance
  sections), and the edge-grip example passes all of them. The answers go in the CR's evidence.
- `uv run --no-sync --group docs --group release --group requirements pytest test/build/test_guideline_isolation.py`
  passes (the guideline stays a project rule that never links to the process guideline).
- `just preflight` passes (on Windows, its static and security stages; CI runs the rest).
- Commit type `docs:` (no scope), per `.agents/guidelines/git-commit-message.guidelines.md`.

## Questions for the Chief of Staff

1. **Length and sentence limits.** The request's shape (what and why, old behaviour, how to use,
   limits) does not fit "at most two sentences" or 40 words per highlight; the merged edge-grip
   example has five sentences, about 110 words. Drop the per-item limits, or raise them (for
   example, a feature item of at most 120 words, the visible part of a feature release without a
   cap or a higher one)? And do fix, restore and breaking items keep the two-sentence rule, or take
   the same shape (the code-block fix comment, "You need to explain more what this feature is",
   suggests the same shape)?
2. **Where the limits go.** The request lists "screenshot after the paragraph, limits in plain
   sentences" in that order: do the limits come after the screenshot (as the merged canvas item
   does), or at the end of the paragraph before it (as the merged edge-grip item does)? The
   example to follow puts them before the picture.
3. **The folded "For contributors" section.** Does "no internal identifiers" apply there too? The
   merged 1.18.0 notes list requirement scenario ids (DELIV-001 S1 ...) in that section, and the
   error code `studio_not_built` in the canvas item.
4. **Quoting the owner's comments.** Quote them verbatim, typos included, or fix the spelling
   ("grabing", "emphasis", "performnce") in the guideline?
5. **Number of highlights and the before | after picture rule.** Does "Two to four highlight
   sections" stay (1.18.0 shipped five)? And does "the text does not describe the before again"
   when the picture is a before | after image give way to "old behaviour first"?
6. **Performance block placement and method text.** The 1.18.0 block carries a chart, two
   paragraphs of method and two `Known issue:` lines full of figures. Should the method and the
   over-limit figures move to the folded "Details" section, leaving the block with its sentence,
   its table of at most five rows and one known-issue line?
