# Save a comment without rendering the whole document again

## Goal

A reviewer who saves a comment in the preview waits 1.6 s on a 500 kB document and 5.7 s on a
2 MB one before the highlight shows (performance study `performance-analysis`, finding 3, measured
on `c0d08b2f`; limit 500 ms). The save edits only the comment text of the Markdown file, yet Studio
renders and patches the whole page again. After this change, a comment action that changes nothing
of the page but its comments shows its result without that render: the page is told what changed
and places the comment. The user sees the same page as today, sooner, and a large page is no longer
reloaded in full after a comment (answers: no visible change other than speed and the end of
unwanted page reloads).

Facts and figures come from the accepted study report
`changes/4-batch/3-done/592-performance-analysis/04-study-report.md` of the planning surface
(answers). This CR runs after the web embedding CRs (`embed-core`, `embed-page`, `embed-host`,
`make-the-studio-embeddable-in-a-web-appl`), which change the same session and page code: this
specification names behaviour and seams, not line numbers, and its change serves the web host as
well as VS Code (answers).

## Dependencies and order

- CR-593 (`performance-report-and-tools`) is a dependency: it brings `just perf-campaign`, with
  which section 4 measures before and after.
- This CR runs in series after `stop-reloading-a-large-page-in-full-afte` and
  `make-a-source-editor-keystroke-cheap-on-`, which change the same render, patch and page code.
  It reads the reload count that `stop-reloading-a-large-page-in-full-afte` adds to
  `just perf-campaign` (full page document assignments per journey, the preview probe's
  `htmlAssignments`) to prove section 4's "no page reload during the comment journey".

## What happens today

A comment action (create, reply, resolve, reopen, delete, retarget, and the first reply or state
change of a thread of `<name>.comments.json`, which moves it into the document) is handled by the
comments controller (`src/session/features/comments.ts`). It plans text edits of the thread's
markers and thread block (`src/core/comments/inFileThreads.ts`, `inFilePlacement.ts`,
`inFileMove.ts`) and applies them to the open document as one undo step (`editDocument`,
`src/session/features/documentComments.ts`). Then the ordinary path of any text change runs:

1. `HostEvents.onDocumentChanged` (`src/session/hostEvents.ts`) queues a render of the whole
   document in every preview of it (SwRS-MDOKFSTUDIO-LIFE-039).
2. The render result goes through `RenderingController` (`src/session/features/rendering.ts`):
   `planContentPatch` (`src/core/preview/contentPatch.ts`) parses the whole page with parse5 to plan
   a content patch (8.5 MB of HTML at 2 MB of Markdown), posts it and arms the 2 s fallback
   (`armContentPatchFallback`, `CONTENT_PATCH_ACK_TIMEOUT_MS` in
   `src/session/features/pageLoadState.ts`) that reloads the whole page when the page is slow to
   acknowledge (study finding 1).
3. The page morphs its whole content (`contentMorph.replace`), which removes every comment element,
   and places every thread again (known issue of SwRS-MDOKFSTUDIO-REVIEW-224).
4. The comments controller posts the thread list (`previewComments`, `post` and
   `postedDocumentThreads`), and the page places it (`setThreads`, `src/page/modules/commentThreads.ts`
   and `commentPlacements.ts`).

Study profile "Compose box and Save" of one comment save on the 2 MB mix (host 5.3 s, renderer
2.5 s sampled): host garbage collector 518 ms, unist visit 508 ms, comment anchoring 201 ms, parse5
about 520 ms; page `contentMorph.replace` 107 ms, layout reads and the comment text walk.

What a comment action changes in the rendered page is narrow, by construction: a thread block
renders nothing, each marker renders as one empty hidden element that carries the thread ID
(`convertThreadMarkers`, `src/core/render/commentMarkers.ts`, SwRS-MDOKFSTUDIO-REVIEW-226). The
placement of a new thread is accepted only when `comparable` (`inFilePlacement.ts`) gives the same
string for the `renderMyst` output with the markers and without them. `comparable` removes the
marker elements, every `data-…-line` attribute and the source line of the tab and radio ids
(`myst-tab-<n>`, `myst-tabpanel-<n>`, `myst-radio-group-<n>`, `myst-radio-<n>`), and also strips
the whitespace between tags and collapses runs of blank lines. So the check compares the output of
`renderMyst` only, not the page of the preview's render pipeline, and it accepts two pages that
differ by whitespace text between tags. Lines added or removed by a thread block shift the source
line numbers of everything below it.

## Definition: a thread-only change

A change of the document is a **thread-only change** for a preview when all of these hold:

- it is the edit of one comment action of the review threads, applied by the comments controller
  through `editDocument` (a typed edit, an undo, a redo, a block edit, a paste, an action of an
  inline `<!-- THREAD` chip or a change from outside is never one);
- the preview shows that document, its page is loaded and ready for the stage it shows, and the
  text before the action is the text of that stage (`RenderStage.sourceText`): no other change is
  waiting to be rendered or being rendered for it, and no earlier thread-only update awaits the
  page's confirmation;
- `markdownOkfSchemaStudio.preview.incrementalUpdates` is on (with it off every change loads the
  whole page today, and comment actions still do);
- the panel is visible (a hidden panel renders when it is shown, as today, SwRS-MDOKFSTUDIO-LIFE-039 S5);
- the rendered page of the new text, made by the preview's own render pipeline, would differ from
  the page shown only by: marker elements added or removed; the attributes whose value is a source
  line of the document (`data-line`, `data-end-line` and every other `data-…-line` attribute the
  renderer writes with a line number as its value; not the flag `data-single-line`, whose value
  does not change) and the ids that hold a source line (`myst-tab-<n>`, `myst-tabpanel-<n>`,
  `myst-radio-group-<n>`, `myst-radio-<n>`), shifted by the lines the action added or removed; and
  the host knows, for each marker element added, where it goes in the page. Any other difference,
  whitespace text between tags included, makes the change not thread-only, unless the update
  carries that difference for the page to apply.

The host decides the last point without rendering the whole document. The rule it uses is the
coder's to design (for a create or a move, the placement check already rendered the text with the
markers; a reply, resolve, reopen or retarget changes only the thread block; a delete removes a
thread block and its markers). The placement check's equality is not enough alone: it holds on the
`renderMyst` output with whitespace stripped, so a create whose pages differ by whitespace text is
not thread-only unless the update carries the difference. Whatever the rule, it says "not
thread-only" whenever it cannot show the equality, and the equivalence test (evidence E2) proves it
on the real render pipeline, not on `renderMyst` alone. Any change that is not thread-only takes
today's path, unchanged.

## What changes

### 1. Core: recognise a thread-only change (`src/core/comments/`)

- A pure module beside the other thread modules (for example
  `src/core/comments/threadOnlyChange.ts`, no host API, no parser of the page), shared by the host
  and its tests. From the text before, the edits of the action and what the action's planning
  already knows (the thread ID, the kind of action, the placement's checked render for a create or
  a move), it returns either "not thread-only" or the update of the page:
  - the line map: from which source line, by how many lines, the numbers move (one or several
    ranges, as the edits of the action give them);
  - the marker elements to remove, by thread ID and side (`start`, `end`);
  - the marker elements to add: thread ID, side, element (`span` or `div`, as
    `convertThreadMarkers` makes it), and where it goes, named in the page's terms (the mapped
    block that holds it by its source line after the change, and the offset in that block's
    rendered text, or "before" / "after" that block for a marker on a line of its own). The coder
    chooses the exact form; the page must be able to place it without any other knowledge;
  - any whitespace text the render of the new text adds or removes between elements, when the rule
    can name it; otherwise "not thread-only".
- The placement check of a create (`planNewThread`, which renders the whole document twice with
  `renderMyst` and reads it twice with markdown-it) is unchanged, except: only if section 4's
  target at 500 kB is not met without it, this CR may make that check cheaper (for example, reuse
  the render of the shown text for the "before" page) without removing any part of it (Chief of
  Staff, question 1). The existing placement tests stay unchanged in intent.
- The 800-line ratchet holds: `inFilePlacement.ts` and `comments.ts` are near it; new code goes to
  new modules.

### 2. Host: no render for a thread-only change (`src/session/`)

- The comments controller, when it applies a comment action, tells the session the change is a
  comment action and hands it the update of section 1 (the seam between `editDocument` and
  `HostEvents.onDocumentChanged`; `DocumentStore.isApplying` already tells the session that an edit
  is the extension's own).
- For each preview of the document for which the change is thread-only:
  - no render is queued for that change, no content patch is planned or posted, no page HTML is
    assigned;
  - it posts one message to the page with the update of section 1 and the thread list the comments
    controller would post: a new message type in `src/core/protocol/hostToPage.ts` (for example
    `previewThreadChange`). Like `previewComments`, it is addressed to the render the page shows
    (`documentId`, `revision` and `requestId` of the shown render, the request id kept), and it
    names the new revision apart (for example `newRevision`). The page validates it as the other
    host messages are, and applies it only when it shows that render;
  - the session records the new text as shown: the preview's stage gets the new text and revision
    (`sourceText`, `activeDocumentRevision`), and every record that describes the shown page stays
    true for it (the page HTML record the next content patch is planned from, the diagnostics and
    their lines in VS Code's Problems panel, the stage's source origins and anything else a later
    feature reads). The test of each is that it gives what it gives after a full render of the new
    text (E3);
  - the host waits for the page's confirmation of the update, within the existing 2 s wait of a
    content patch (`CONTENT_PATCH_ACK_TIMEOUT_MS`). Without a confirmation in that time, or on the
    page's refusal (section 3), it renders the current text as today (content patch or full load,
    as the existing fallback decides). A change that arrives while the update awaits confirmation
    is not thread-only and renders as today;
  - the other features that follow a document change do so as today, with the result a full render
    would give: scroll anchors (`shiftAnchorsForEdits`), the lines of the comments file's threads
    (`shiftForEdits`), the line marker, the incoming changes, the side-by-side baseline
    (`previewBaselineDiff`), the frontmatter, the history and the edit waits.
- Two new page-to-host messages in `src/core/protocol/pageToHost.ts` (`PAGE_TO_HOST_VALIDATORS`),
  for example `previewThreadChangeApplied` and `previewThreadChangeRefused`, each naming the update
  by its request id and new revision. Their entry in `PAGE_MESSAGE_GATES`
  (`src/session/pageMessages.ts`) is `own-id`: matched by the update they answer, so the answer
  reaches the waiting host. In the web host's classification of page messages (`embed-host`), both
  are "no write": allowed in every mode. A refusal names no reason the user sees.
- For every other preview of the document (hidden, not ready, `incrementalUpdates` off, a render
  pending), the change renders as today. Previews of other documents that include this one render
  as today.
- Afterwards the host and the page agree on the shown revision: a selection, a comment, a block
  edit or a checkbox sent by the page after the update is not taken for a request of an older
  render (`handleCreate`'s `message.revision !== revision`, `STALE_REQUEST`).
- The next change that is not thread-only renders and patches as today, from the recorded stage,
  and the page it shows is the page a fresh render of that text shows.

### 3. Page: apply the update in place (`src/page/`)

- `src/page/features/hostHandlers.ts` handles the new message. In one task, before the next paint:
  - every attribute whose value is a source line and every source-line id of the content is
    renumbered by the line map; no other attribute changes;
  - the marker elements named are removed and added, and any whitespace text the update names;
  - the page's shown revision becomes the new one;
  - the threads are placed through `setThreads` (SwRS-MDOKFSTUDIO-REVIEW-224: only the elements of
    the threads that differ change; an open popover, its reply draft and its Delete question stay);
  - every feature that reads source lines after a content patch (the scroll map, the edit mode's
    handles and insert points, the table row handles, find, the structural navigation and the
    sticky headings) sees the new lines, with the same result as after a content patch of the new
    page; the page measures again only when SwRS-MDOKFSTUDIO-REVIEW-224 S4 says so or a line moved
    that a measure holds;
  - then it posts the confirmation of section 2.
- The whole content is not morphed, and no comment element of an unchanged thread is removed.
- When the page cannot apply the update (it does not show the render the message names, a named
  block or marker is not found, an offset is outside the block's text), it changes nothing and
  posts the refusal of section 2; the host renders the current text as today. This fallback is
  tested (E4) and leaves no page half updated.

### 4. Measures (`just perf-campaign`)

- Target (answers): the study's threshold for the journey this CR touches, "Save to highlight",
  500 ms median, on the 500 kB mix (1605 ms at the study).
- At 2 MB the study's figure is 5707 ms (mix) and 4312 ms (comments variant). This CR states its
  before and after there and does not promise the threshold: the page measure of every block
  (finding 4, `measure-only-the-blocks-near-the-viewport`) and the host's placement check remain.
- Before and after are measured with the campaign tools of CR-593 (`just perf-campaign`, with its
  document and journey parameters): the comment journey on the 500 kB mix, the 2 MB mix and the
  2 MB comments variant, 3 launches each, median, p95 and sample count, "before" at the base of the
  pull request, "after" at its head, on the same machine and load rule as the study (load under
  20 % before each launch). Both tables go in the pull request body.
- No page reload during the comment journey in the "after" runs: the reload count of
  `just perf-campaign` (added by `stop-reloading-a-large-page-in-full-afte`) is 0 for it.
- No new blocking threshold in CI (answers). The existing CI KPI "comment creation"
  (`just ci-perf`, `just perf-kpi`) stays within its maximum; its "after" figure is reported.

### 5. Requirements, docs and changelog

- A new SwRS, created with `okfreq new` in the `review-annotations` scope, derived from
  `StRS-MDOKFSTUDIO-REVIEW-003`, stating that a comment action whose change is thread-only updates
  the shown page in place without a render of the document, with the same page as a render of the
  new text, and renders as before otherwise. Scenarios at least: S1 a reply, resolve or reopen;
  S2 a create and a move from the comments file; S3 a delete; S4 the same page as a render (the
  equivalence of E2); S5 the cases that render (pending change, `incrementalUpdates` off, hidden
  panel, an edit not of a comment action, an undo or a redo, a change the rule cannot show); S6 the
  page cannot apply the update, or does not confirm it within 2 s; S7 the next request of the page
  is not stale. `@implements_req` at the classifier, the session's decision, the new messages'
  validators and gate entries, and the page handler; `@tests_req` at E1 to E4.
- SwRS-MDOKFSTUDIO-REVIEW-223 ("Saving one comment restyles few elements of a large document"):
  S1 and its known issues are reworded to the update message (the host writes the thread and posts
  the thread-only update, no longer a content patch then the threads); its test
  (`test/page/commentRestyle.test.ts`, "saving one comment on a large document restyles at most
  100 elements with edit mode off") moves to that path; the requirement states that its limit of
  100 restyled elements holds when every source line attribute below the comment is renumbered.
- SwRS-MDOKFSTUDIO-LIFE-039 ("Typing renders the new text…"): its description names the exception
  (a thread-only change of a comment action does not queue a render, see the new SwRS), with a
  scenario or a related-requirement line, as the okfreq guidelines say.
- SwRS-MDOKFSTUDIO-REVIEW-224: its known issue "A content patch or a new render removes every
  comment element and places every thread again" is reworded: still true for a content patch or a
  render, no longer for a comment action whose change is thread-only.
- The SwRS that lists the page message gates and the web host's message classes (embed-host's)
  name the two new page-to-host messages.
- `just requirements-update`; a dated entry in `requirements/tiers/log.md`.
- `CHANGELOG.md`, "Unreleased": one line that says saving, answering, resolving and deleting a
  review comment (a review thread) no longer renders the whole document, with the before and after
  figures at 500 kB and 2 MB, naming the CR and the pull request. It does not name the inline
  `<!-- THREAD` chips, which are unchanged.
- No rendered syntax changes: the writing skill is not touched.

## Decisions of the grill

1. The source of facts and figures is the accepted study report (finding 3 and its profile
   "Compose box and Save"). Sections "Goal", "What happens today", 4.
2. No visible behaviour change other than speed and the end of unwanted page reloads; a change of
   what the user sees or can do is a question, not a default. The definition of a thread-only
   change, sections 2 and 3 (same page as a render, fallback to today's path), E2.
3. The target is the study's threshold for the journeys touched (500 ms, "Save to highlight");
   where this item alone cannot reach it (2 MB), the figure to improve is stated and measured
   before and after with `just perf-campaign` of CR-593. No new blocking threshold in CI.
   Section 4, E6.
4. The CR runs after the web embedding CRs and names behaviour and seams, not line numbers, and
   covers the web host as well as VS Code. Sections 1 to 3 live in `src/core`, `src/session` and
   `src/page`, which both hosts run; the new messages are classified for the web host; E5.
5. Priority P1, in the performance rework group with the other two P1 items and
   `edit-mode-restyle-after-a-live-update` and the measure of visible blocks (owner's "ok"),
   finalised and planned by the Chief of Staff: in series after
   `stop-reloading-a-large-page-in-full-afte` and `make-a-source-editor-keystroke-cheap-on-`.

Settled by the Chief of Staff under the owner's delegation (2026-12-11):

6. The placement check of a create may be made cheaper, without removing any part of it, only if
   needed for the 500 kB target (section 1).
7. An undo or a redo of a comment action stays on today's path (a render).
8. With `preview.incrementalUpdates` off, comment actions keep the full page load.

## Out of scope

- The other findings of the study: the full reload after a block commit (finding 1,
  `stop-reloading-a-large-page-in-full-afte`), the cost of a source-editor keystroke and of patch
  planning (finding 2, `make-a-source-editor-keystroke-cheap-on-`), the measure of every block
  (finding 4), a patch whose cost follows the change (finding 5,
  `make-a-page-patch-cost-follow-the-change`), the diagrams drawn at load (finding 6), opening a
  block and the edit-mode toggle (findings 7, 8).
- The journeys "selection to Comment button" and "Comment button to compose box".
- An undo or a redo of a comment action, and any edit not made by a comment action: they render as
  today (decision 7).
- The actions of the inline `<!-- THREAD` chips (`previewThreadReply`, `previewThreadDelete`):
  they render as today.
- The comments file `<name>.comments.json`: its own writes (`removeFromFile`) render nothing today
  and are unchanged; only the move of one of its threads into the document is a comment action of
  this CR.
- The content and placement rules of threads, markers and thread blocks: unchanged.

## Evidence

- **E1, unit, the classifier** (`test/core/comments/`, in `just check`'s unit step): for each
  action (create on words of a paragraph, a heading, a list item, a table cell, an admonition line
  and a footnote; a create widened to its block, code, math, a diagram, a figure, a raw table; an
  image target and a code target; reply; resolve; reopen; retarget; delete of a thread Studio placed
  and of hand-written markers on a line of their own in a list item; a move from the comments
  file), the update returned (line map, markers added and removed, whitespace named); and "not
  thread-only" for an edit outside thread text, a text before that is not the shown text, a create
  whose pages differ by whitespace text the update does not carry, and a change the rule cannot
  show.
- **E2, equivalence with a render** (runs in the simulated CI jobs): for every case of E1 that is
  thread-only, the page after the update, applied to the page of the text before, equals the page a
  content patch of a fresh render of the new text gives, both made by the session's real render
  pipeline on the memory host and compared in the page modules on the project's DOM test
  environment, as `test/page/modules/commentThreadsUpdate.test.ts` compares: elements, attributes
  (source lines and ids included), whitespace text, marker elements, highlights, badges, badged
  blocks, orphan box and text node boundaries, with comments shown and hidden. It fails on any
  attribute the update changed that the render does not change (a flag such as `data-single-line`
  included). Fails on the previous code only through E3; E2 guards the equality.
- **E3, session** (`test/session/`, on the memory host, with the comments harness): after each
  thread-only action, `probe.renderedStages`, `probe.contentPatches` and `probe.htmlAssignments` do
  not grow, one update message is posted, addressed to the shown render with the new revision
  named apart, the stage holds the new text and revision, the diagnostics lines are those of a
  render; two previews of the document are both updated; then a typed edit renders and patches,
  and its page equals a fresh render's; a create sent by the page after the update with the new
  revision is not refused as of an older render. Without the page's confirmation within 2 s, and on
  its refusal, the host renders the current text. The cases of S5 render as today. This test fails
  on the previous code (a render is queued).
- **E4, page fallback** (`test/page/`): an update the page cannot apply (other render shown, block
  or marker not found, offset outside the text) changes nothing and posts the refusal; the host
  renders the current text (session test). The protocol tests cover the validators of the three new
  messages and the gate entries (`PAGE_MESSAGE_GATES` is typed by the protocol union).
- **E5, web host**: one test through the web host of `embed-host` (`src/host-web/`, its Chromium
  tests under `test/host-web/`) that a reply in `readwrite` mode adds no render and shows the reply;
  the web host's classification test covers the two new page messages.
- **E6, measures**: the before and after tables of section 4 in the pull request body, the target
  met at 500 kB or the gap stated, a reload count of 0 for the comment journey, the CI KPI "comment
  creation" within its maximum.
- **E7, restyle limit**: `test/page/commentRestyle.test.ts` on the update path (SwRS-MDOKFSTUDIO-REVIEW-223 S1)
  counts at most 100 restyled elements with the source lines below the comment renumbered; it runs
  in the `visual` CI job (`just ci-visual 1`).
- **E8, gates**: `just check`, `just requirements-lint`, `just requirements-update`, `just preflight`
  (on Windows, its static and security stages; CI runs the rest), the existing comment tests and
  acceptance tests of the `review-annotations` group unchanged in intent.
