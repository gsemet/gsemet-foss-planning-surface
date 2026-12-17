# Highlight a thread on a whole code block; fix hostBridgeInChromium

Short name: `thread-on-whole-code-block-orphaned`. Destination: batch-15, at the end of the queue
(answer 3). It waits for no other CR by design.

Code read at `ed97ce35` (`main`). File paths, functions and requirement ids are those of that commit.

## Goal

A reviewer puts a comment thread on a whole fenced code block: the two markers stand on their own
lines around the block and the thread block has no `<target>`. Today the Studio reads the thread
and its messages, then lists it in the "Orphaned comments" box. The block is not highlighted, so the
reviewer cannot see what the comment is about. Example 20 of the CFM page states this as a gap.

After this change, a thread on a whole code block highlights the whole block and shows the comment
badge, the way diagrams and math blocks show it today. A thread on one or more lines of a code block
(a `<target kind="code">`) keeps highlighting exactly its passage. The CFM page states the difference,
and example 20 is no longer a deviation. Three other cases that fall into "Orphaned comments" today
get their place too (answer 9).

The same change fixes the test `hostBridgeInChromium` ("a preference the reader sets is still set
after the application's page reloads"), which fails now and then, also on `main`. The cause is
proved first, then the test or the code is fixed.

## Decisions (02-answers.md)

| Id | Decision | Section |
| --- | --- | --- |
| 1 | Option C, both. A thread on the whole block highlights the whole block with its pin; a thread on lines highlights those lines; the CFM page states the difference and example 20 stops being a deviation. | "Page", "CFM specification" |
| 2 | `hostBridgeInChromium` is fixed in this CR. A Debugger-style proof of the cause comes before any change; the test is not marked flaky or skipped without proof. | "The flaky test" |
| 3 | Batch-15, end of the queue; waits for no other CR; the shared files are named. | "Files shared with other CRs" |
| 4 | A real-Studio screenshot of the three cases (today's gap fixed, block thread, line thread) goes in the CR evidence and updates CFM example 20 and its picture; no username or home folder visible. | "Evidence" |
| 5, 10 | "The pin" is the existing comment badge (`data-okf-comment-badge`). The whole code block is highlighted AND shows the badge, as diagrams and math blocks show it. No new kind of marker. | "What the reviewer sees", "Page", "Requirements", "Evidence" |
| 6 | "Thread on lines" is today's `<target kind="code">` (example 21), highlighted character by character; nothing changes there. The page states the difference. | "CFM specification" |
| 7 | Markers around a code block and text (a caption, words beside the block in a note or a list): the text and every code block between the markers are highlighted, as text and pictures are today. | "Page" |
| 8 | A click in a highlighted whole code block opens the thread; selecting text by dragging never opens or closes it; `codeRetarget.ts` keeps the thread for "Set target" in that case. | "Page" |
| 9 | Three cases stop being orphaned and get the badge: a second whole-block thread on the same block; a code target whose block rank no longer exists (REVIEW-060 S3); a `literalinclude` alone between the markers. | "Page", "Requirements" |
| 11 | The layout rule "moves no block or text edge" holds for the box of the code block; the badge takes its usual line below it. | "Page", "Evidence" |
| 12 | The CFM display test requires `[data-okf-comment-thread="t_5e6f7a8b"]` on the code block of example 20, in `cfmCapture.ts`'s check. | "CFM specification" |
| 13 | Shared files with CR-635, CR-629 and CR-633 are named; the code block place follows CR-633's rule for planning threads again. | "Files shared with other CRs" |
| 14 | A changelog line under `## Unreleased`; only the release and its notes stay out of scope. | "Changelog" |
| 15 | `exportContent.ts` exports a highlighted code block with no comment or button attribute, with a test. | "HTML export" |
| 16 | `test/site/cfmSource.ts` (the `display` field), REVIEW-010 and REVIEW-027 (hidden comments remove the highlight) are covered. | "CFM specification", "Requirements" |

## What the reviewer sees

| The document holds | Today | After |
| --- | --- | --- |
| Markers on their own lines around one fenced code block, no `<target>` (CFM example 20) | Listed in "Orphaned comments" with "no quoted text"; the block shows nothing | The whole code block is highlighted and the badge stands on its line below the block; a click on the block or the badge opens the popover; not in "Orphaned comments" |
| The same thread, resolved | Orphaned | The block takes the resolved (dimmed) look of a resolved highlight; the badge takes its resolved look |
| The same markers and a `<target kind="code">` on one or more lines (CFM example 21) | Exactly the characters of the passage are highlighted (SwRS-MDOKFSTUDIO-REVIEW-059) | Unchanged |
| Markers around a code block and text (a caption, words beside the block in a note or a list), no `<target>` | The text is highlighted; the code block is not | The text and every code block between the markers are highlighted, as text and pictures are today (answer 7) |
| A second thread with no target whose markers wrap the same code block | Orphaned | It shows its own badge beside the block; the block's highlight stays the first thread's (answer 9) |
| A code target whose markers wrap no code block of its rank any more (REVIEW-060 S3) | Orphaned | The badge beside the block between the markers, with the "Target not found" line in its popover (answer 9) |
| A `literalinclude` alone between the markers | Orphaned | The badge beside it (answer 9) |
| Markers around only a diagram or a math block | The badge marks the block (SwRS-MDOKFSTUDIO-REVIEW-047#S3) | Unchanged |
| Any of the above with comments hidden (the Comments button off) | — | No highlight and no badge; the block reads and behaves as plain code (REVIEW-027 S7, S8) |

"Highlights the whole block": the box of the code block (its frame, not only its text) takes the
highlight, in the light, dark and Cream themes. The text of the block, its syntax colours and its
copy button stay as they are. A click in the block opens the popover; Enter or Space on the focused
block too (REVIEW-010 S1, S2). Selecting text by dragging in the block neither opens nor closes the
popover (answer 8).

"A second thread": the first is the thread whose start marker comes first in the file; each later
one gets the badge (answer 9).

## What changes, area by area

### Page (`src/page/modules/`)

The cause, read in the code and stated by CR-634's coder (`work/coder/r2.md` of CR-634): in
`commentPlan.ts`, `between` finds no text between the markers (a `pre` and its `code` are in `SKIP`)
and no picture, so it returns nothing; `place` then gives a document thread no quote search, and
`badge` finds no block because the rendered `pre` (or the element that carries its `data-line`) is not
an eligible block (`eligible` refuses an element under a `SKIP` ancestor). The thread falls to
`{ kind: "orphan" }`. The unit test `test/page/modules/commentDocumentThreads.test.ts` ("markers
around only a code block put the badge on it, the thread not orphaned") passes only because its fake
DOM puts `data-line` on a bare `pre`. The coder confirms this cause on the real render (Chromium)
before changing the code, and says in the round notes which element carries `data-line`. The same
`eligible` refusal is the likely cause of the three orphaned cases of answer 9; the coder confirms
each on the real render.

- `commentPlan.ts`:
  - A thread of the document with no target whose markers hold code blocks takes those code blocks as
    part of its place, as `between` takes the pictures between the markers (`images` of a `mark`
    place). The code blocks are counted as `codesIn` (`codeSelection.ts`) counts them for a code target
    (fenced, indented, `code`, `code-block`, `sourcecode`, `code-cell`; not a diagram, math or
    `literalinclude`).
  - Markers that hold only code blocks: the place holds those blocks and the badge (answers 5, 10).
    Markers that hold text and code blocks: the place holds the text and every code block, as text
    and pictures today (answer 7).
  - A code block already highlighted by an earlier thread (start marker first in the file) is not
    taken again: the later thread gets a badge beside that block (answer 9).
  - A code target whose rank no longer exists, and a `literalinclude` alone between the markers, get
    a badge beside the block between the markers instead of `{ kind: "orphan" }` (answer 9; REVIEW-060
    S3 already states the first).
  - A diagram or a math block alone between the markers keeps the badge.
- `commentPlacements.ts`: the code block that a place holds gets the highlight attributes
  (`data-okf-comment-thread`, the resolved state, `tabindex`, `role`, `aria-haspopup`) and opens the
  popover, as `updateImages` does for a picture, and loses them when the thread goes. It is never
  wrapped in a `mark`. The badge of a whole-block thread is placed as the badges of diagrams and math
  blocks are (`badge` with `after: true`, its own line below the block). The memory of planned threads
  covers the code block place: a thread planned again restores or clears the code block's attributes,
  per CR-633's rule (its specification, section 3.5), whichever of the two lands first.
- Click and selection (answer 8): a click with no selection in a highlighted code block opens the
  thread, as a click on a highlighted paragraph does; a mouse-up that ends a drag selection does not
  toggle the popover. `codeRetarget.ts`: the thread kept for "Set target" (`kept`, `offer`) stays the
  whole-block thread while the reader selects a passage in that block, so "Set target" is offered on
  it. Today `offer` refuses an orphaned thread (`thread.orphaned === true`), so "Set target" is never
  offered for a whole-block thread; after this change it is.
- `src/core/preview/styles/reviewCommentStyles.ts` (and `commentStyles.ts` if the rules that hide
  highlights when comments are off live there): the style of a highlighted code block, open and
  resolved, and its focus ring. The box of the code block keeps its geometry: the highlight moves no
  edge of the code block or of its text (answer 11). The badge takes its usual line below the block.
- Hidden comments (REVIEW-027 S7, S8): a highlighted code block loses its highlight, its focus stop
  and its button role while comments are hidden, and a click on it opens nothing.

### HTML export (`src/core/export/exportContent.ts`)

Today the export strips the button role and `aria-haspopup` of a highlighted picture (`img` with a
comment attribute). It does the same for a highlighted code block: the exported `pre` (and whatever
element carries the comment attributes) keeps no `data-okf-comment*`, `role`, `aria-haspopup` or
`tabindex` attribute, and no badge is exported. A test in the export's unit tests feeds a page with a
highlighted code block and asserts that the exported code block carries no comment or button
attribute and still holds its code (answer 15).

### CFM specification (`docs/cfm/0.1/`, `test/core/render/cfm-spec-examples/0.1.json`)

- Example 20, `docs/cfm/0.1/index.md`: the result sentence says the whole code block is highlighted
  and shows the comment badge, with an open thread from Bob, and no longer that the Studio lists it
  among the orphaned comments.
- "What a thread can be attached to": one or two sentences under the table state the difference: a
  thread with no target on a code block is about the whole block, highlights the whole block and shows
  the badge; a thread with a target of kind `code` is about its passage and highlights only that
  passage (example 21). No example is added, so no example is renumbered.
- `0.1.json`, example 20: `"display": "orphaned"` is removed.
- `test/site/cfmCapture.ts` (`checkDisplayed`): for example 20 the check requires
  `[data-okf-comment-thread="t_5e6f7a8b"]` on the code block itself (the rendered `pre` or the element
  that carries the block), not only somewhere on the page, and opens its popover (answer 12). It
  fails on today's code.
- If no example uses `display` any more, the field and its branch go from `test/site/cfmSource.ts`
  (the `orphaned: thread.display === "orphaned"` mapping), from `cfmCapture.ts`, and from the
  `ExpectedThread` type of `test/core/render/cfmSpecExamples.test.ts`, so a deviation cannot come back
  unseen (answer 16).
- The picture of example 20 on the site is the one the site build takes (`captureExample`); it shows
  the highlighted block, its badge and its popover once the code is fixed. No picture is committed.
- Version rule ("The CFM specification" of `CONTRIBUTING.md`): a changed result makes a new version,
  unless the version was never published. Pages deploy only from a version tag
  (`.github/workflows/pages.yml`), and at `ed97ce35` no tag contains the commit that added
  `docs/cfm/0.1/` (`3cc4a4c8`): 0.1 was never published and changes under its number. The coder runs
  `git tag --contains 3cc4a4c8` again at the head under test; if a tag contains it, that is a stop
  and a question for the Chief of Staff, not a new folder made alone.

### User documentation and changelog

- `docs/user/review-comments.md`, the paragraph "The preview highlights the text between the two
  markers": it says that a thread on a whole code block highlights the block and shows the badge, a
  thread on a passage of code highlights the passage, and a second thread on the same block, a
  `literalinclude` or a code block whose passage is gone shows the badge.
- The writing skill (`skills/writing-for-markdown-okf-schema-studio/`): no syntax changes, so no
  change is planned. The coder checks that no sentence of the skill says a whole-block thread is
  orphaned or shows only a badge (`references/examples.md` speaks of badges near line 304), and
  corrects one that does, per `.agents/guidelines/writing-skill-maintenance.guideline.md`.
- `CHANGELOG.md`: one line under `## Unreleased` (step 2 of
  `.agents/guidelines/release-process.guidelines.md`): a thread on a whole code block highlights the
  block instead of falling into Orphaned comments (answer 14). The flaky-test fix gets a line only if
  the proof finds a product bug.

### The flaky test (`test/host-web/hostBridgeInChromium.test.ts`)

The test sets the theme mode to "current", waits until `localStorage` holds a key that starts with
`markdownOkfSchemaStudio.`, reloads the application's page and expects "current". It fails now and
then with `'cream' !== 'current'`, alone and in `just check`, on `main` too (CR-634's coder, rounds 1
and 2).

1. Proof first, as a Debugger would: reproduce the failure on the head of `main` with the test alone
   (`STUDIO_REQUIRE_CHROMIUM=1`, repeated, for example 30 runs, and under the load of `just check`),
   give its rate, and find the cause with a trace (what `localStorage` holds before the reload, when
   the theme key is written, what the instance reads after it). One hypothesis to check, not a
   finding: the wait is met by any key of the prefix, such as `viewPreferences` written at start, and
   not by the theme key with the value "current", so the reload can come before the write
   (`src/host-web/webPreferences.ts`, `src/core/state/previewTheme.ts`). The proof is written in the
   round notes and in the PR body.
2. Then the fix that the proof calls for: the test waits for the real condition (the theme key with
   its value), or the code writes the choice when the reader makes it, if the proof shows the Studio
   loses the reader's choice (then it is a product bug, and SwRS-MDOKFSTUDIO-EMBED-014 gets its
   scenario or a known issue per the constitution).
3. Never: `skip`, `todo`, a retry, a longer timeout alone, or a change of the assertion's intent
   (the reader's choice comes back after the reload).

### Files shared with other CRs

- CR-633 (`633-part-a-step-3-page-touches-only-chang`, active): `src/page/modules/commentPlan.ts`,
  `src/page/modules/commentPlacements.ts` (its memory of planned threads must cover the code block
  place), `src/page/modules/commentThreads.ts`, `requirements/tiers/log.md`.
- CR-629 (`629-move-a-text-comment-edges`, pending): `src/page/modules/commentPlan.ts`,
  `src/page/modules/commentPlacements.ts`, `src/core/preview/styles/reviewCommentStyles.ts`,
  `docs/user/review-comments.md`, `requirements/tiers/log.md`; and `src/page/modules/codeRetarget.ts`.
- CR-635 (`635-close-the-gfm-gaps`, active): `docs/cfm/0.1/index.md`,
  `test/core/render/cfm-spec-examples/0.1.json`, `requirements/tiers/log.md`.
- This CR rebases on whichever lands first and keeps both intents. `requirements/tiers/log.md` gets a
  dated entry of its own.

## Out of scope

- Any other anchor kind: threads on a diagram, a math block, a figure, a picture, words; a new form of
  thread on whole lines of code; a change of the file format.
- Grips on a whole-block highlight (CR-629 and CR-589 cover grips).
- The release and its release notes (the changelog line is in scope, answer 14).
- Other flaky tests: only `hostBridgeInChromium`'s reload test, and any test of the same file that the
  proof shows shares its cause.

## Requirements (`requirements/`)

Read `requirements/guidelines/requirements.guidelines.md` and `requirements/guidelines/project.guidelines.md`
("During a change") first.

- SwRS-MDOKFSTUDIO-REVIEW-047, scenario S3 ("A range with no text to highlight"): today it states
  that markers around only a code block put the badge on the block. It is split: a thread with no code
  target whose markers surround only a code block highlights the whole block AND shows the badge, and
  opens its thread on a click or Enter; a thread whose markers surround only a diagram, a math block or
  a `literalinclude` shows the badge; a second whole-block thread on the same block shows its own
  badge. Markers around text and code blocks highlight both (answer 7). Whether a part becomes a new
  scenario of REVIEW-047 or a new SwRS (`okfreq new`, never a hand-allocated id) follows the project
  guidelines. The `@implements_req` and `@tests_req` markers go with the code and the tests.
- SwRS-MDOKFSTUDIO-REVIEW-060, scenario S3 ("The code block is gone"): its statement already asks for
  the badge; its test proves it on the real render, where it is orphaned today.
- SwRS-MDOKFSTUDIO-REVIEW-010 (S1, S2): a highlighted code block is a target that opens the popover on
  click and on Enter or Space; a drag selection in it does not toggle the popover (answer 8). Named in
  the new or changed scenario, or a scenario of its own, per the guidelines.
- SwRS-MDOKFSTUDIO-REVIEW-027 (S7, S8): hiding comments removes the code block's highlight and badge,
  and the former highlight behaves as plain code.
- SwRS-MDOKFSTUDIO-REVIEW-059 (passage of a code target): unchanged; its relation to the whole-block
  case is named in "Related requirements".
- SwRS-MDOKFSTUDIO-EMBED-014: touched only if the proof shows a product bug (see "The flaky test").
- `just requirements-update`, and a dated entry in `requirements/tiers/log.md`.

### Existing assertions that change

- `test/page/modules/commentDocumentThreads.test.ts`, "markers around only a code block put the badge
  on it, the thread not orphaned": it asserted a badge and no highlight. By answers 1, 5 and 10 it now
  asserts the highlight of the whole block AND the badge; the PR body says why. The diagram and math
  case keeps its test of the badge.
- `test/core/render/cfm-spec-examples/0.1.json`, example 20: `display: orphaned` removed (see above).

## Evidence

- A test that fails on the previous code and passes after, on the real render in Chromium (for example
  a case of `test/page/commentHighlightBlocksInChromium.test.ts`): the CFM example 20 document shows
  `[data-okf-comment-thread="t_5e6f7a8b"]` on the code block, the badge on its line below the block, no
  orphan entry, and a click on the block opens the popover with "Is this the right formula?". In the
  same file, each on the real render:
  - the thread resolved: the resolved highlight and badge;
  - markers around a code block inside a note;
  - markers around a code block and a caption: the caption text and the block highlighted (answer 7);
  - a second whole-block thread on the same block: the first highlights, the second has its badge, no
    orphan (answer 9);
  - a code target whose rank no longer exists: the badge and the "Target not found" line, no orphan
    (REVIEW-060 S3);
  - a `literalinclude` alone between the markers: the badge, no orphan;
  - a diagram alone between the markers: still the badge only;
  - a drag selection in the highlighted block neither opens nor closes the popover, and "Set target"
    is offered on the whole-block thread (answer 8);
  - comments hidden: no highlight, no badge, a click opens nothing (REVIEW-027);
  - the box of the `pre` has the same position and size with and without the thread (answer 11).
- The HTML export test: the exported code block carries no comment or button attribute (answer 15).
- The CFM display test (`test/site/cfmSpec.browser.test.ts`) passes with example 20 highlighted and
  `[data-okf-comment-thread="t_5e6f7a8b"]` on its code block, at the head under test, reading
  `docs/cfm/0.1/index.md` and `0.1.json` of that head.
- Example 21 and the existing code-target tests (`test/page/modules/commentCodeTargets.test.ts`,
  `test/page/modules/codeRetarget.test.ts`) pass unchanged: the line thread still highlights only its
  passage.
- `hostBridgeInChromium`: the proof (cause, trace, failure rate on `main` before), then the fixed test
  run alone at least 30 times in a row and in `just check`, all green.
- Screenshots in the real Studio (the VS Code preview), light theme at least: (a) CFM example 20
  before (orphaned, on the base) and after (highlighted with its badge, popover open); (b) a block
  thread; (c) a line thread on the same block (example 21). They go in the CR evidence and in the PR
  body per "Screenshots in the PR" of `.agents/guidelines/pull-request.guidelines.md`. The picture of
  example 20 on the CFM page is the one the site build captures at the head (`just site-assemble`),
  checked to show the highlighted block and its badge. No image shows the username or the home folder.
- `just preflight` passes.

## Questions for the Chief of Staff

None. Answers 5 and 6 settled the two earlier questions; the order of two whole-block threads on one
block (the start marker first in the file keeps the highlight) is this specification's reading of
answer 9, to correct if the owner meant otherwise.
