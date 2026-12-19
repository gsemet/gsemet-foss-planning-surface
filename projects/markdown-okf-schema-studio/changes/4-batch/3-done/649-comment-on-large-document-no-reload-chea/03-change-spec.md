# Comment on a large document: no reload, cheaper Save and compose box

Change CR for release 1.18.0. Source: the owner's word of 2026-12-19 (`intake/request.md`), the
design advisor's report `intake/perf-design.md` (problems 1 and 2, options 1A, 1B and 2A) and the
Chief of Staff's answers (`02-answers.md`). Read at `main` `9fd595f5`.

## Goal

On a 2 MB document with review threads, saving a new comment makes the Studio reload the whole page
two or three times per launch: the page needs 1.6 to 2.0 s to apply the thread update, the host waits
only 2 s for its answer, and a late answer ends in a dropped patch and a full page load (which also
redraws every diagram). The owner wants, before 1.18.0:

- no full page load after saving a comment;
- a cheaper Save (today median 2950 ms on 2 MB);
- a cheaper compose box (today median 487 ms on 2 MB),

with the smallest safe changes, proven by the `comment` journey of the performance campaign.

Baseline: `docs/performance/2026-12-19-performance-analysis.md` in the repository (2 MB: compose box 487 / p95 618 ms, Save to highlight 2950 / 3682 ms, 2 or 3 full
page loads per launch; 500 kB: compose box 113 / 160 ms, Save 369 / 854 ms).

## What changes

Three independent parts, one PR. Each part keeps today's output; only 1A changes a behaviour that
REVIEW-076 states.

### 1A. The host's wait for the page's answer covers the page's apply (host)

File: `src/session/features/threadChanges.ts`, class `ThreadChangeController`.

- Today `tryApply` arms `update.timer = setTimeout(() => this.fallBack(preview, update),
  CONTENT_PATCH_ACK_TIMEOUT_MS)` (2 s, `src/session/features/pageLoadState.ts:114`) before `send`,
  which first awaits `threadsFor` and then posts `previewThreadChange`.
- After: the thread change has its own wait for the page's answer
  (`previewThreadChangeApplied` or `previewThreadChangeRefused`), started when `send` has posted the
  `previewThreadChange` message, and its value is `CONTENT_PATCH_APPLY_TIMEOUT_MS` (30 s,
  `pageLoadState.ts:120`), the guard content patches already use for a page that works
  (`02-answers.md`: 30 s). When it ends without an answer, `fallBack` runs as today (stage put back,
  `probe.threadChangeFallbacks` + 1, the current text renders).
- Unchanged: `drop` on any other change (a typed edit while the update awaits still renders and the
  late answer does nothing), the refusal path, `awaited`, `applied`, the `qualifies` conditions, the
  protocol (no new message, no receipt: the advisor rejects a receipt because the page applies the
  update in one synchronous task). The guard before the post is open question 1.
- `CONTENT_PATCH_ACK_TIMEOUT_MS` stays for content patches; `threadChanges.ts` no longer imports it
  unless question 1 keeps it for the time before the post.

Requirement: `requirements/tiers/swrs/review/SwRS-MDOKFSTUDIO-REVIEW-076.md` (the only SwRS whose text
changes, `02-answers.md`):

- `description` and "Normative behavior": "when the page does not confirm within 2 seconds" becomes
  "when the page does not confirm within 30 seconds of the update being posted" (same sentence
  otherwise).
- S6 WHEN: "or says nothing for 2 seconds" becomes "or says nothing for 30 seconds after the update
  was posted".
- New scenario S13 (boundary), title "The page answers after 3 seconds": GIVEN a thread update posted
  to a page; WHEN the page confirms it 3 seconds after the post; THEN nothing is rendered, no content
  patch or page HTML is assigned, `threadChangeFallbacks` stays 0 and the record of the host follows
  the action as in S10.
- Verification notes, "Criteria": the render count is 0 for S13 too.
- Run `just requirements-update` (frontmatter lists and links are generated, never hand-edited) and
  add a dated entry to `requirements/tiers/log.md`.

Tests (`@tests_req` markers move with the tests, `02-answers.md`):

- `test/session/threadChangeSession.test.ts`, "no confirmation in two seconds renders the current
  text" (`REVIEW-076#S6`): its intent stays (no answer in time renders the current text, the late
  answer does nothing), its times change from 1900 / 200 ms to the new wait, counted from the post.
  The PR body says why this assertion changed (constitution, section 3).
- New test in the same file, `@tests_req SwRS-MDOKFSTUDIO-REVIEW-076#S13`: with `mock.timers`, the
  page answers `previewThreadChangeApplied` 3 s after the post: renders 0, `threadChangeFallbacks` 0,
  `threadChanges` 1, the record not outdated. It fails on today's code (the 2 s timer renders).
- `test/session/threadChangeRecord.test.ts`: kept green; adapt only a timing that names the old wait.

### 1B. The page reads the blocks once per plan (page, pure refactor)

File: `src/page/modules/commentPlanMemory.ts` (`createPlanMemory`, `@implements_req
SwRS-MDOKFSTUDIO-REVIEW-044`).

- Today `begin` (`:280-327`) calls `expected(thread)` for each thread it plans again; `expected`
  (`:207-226`) calls `blocks()` (`:147-155`), which runs one whole-document
  `document.querySelectorAll(EDITING)` per call, then reads `spanOf` of every block. Cost: threads ×
  blocks, and one whole-document query per thread. On 2 MB with 400 threads this is most of the
  1.6 to 2.0 s page task (advisor's profile).
- After: `begin` builds the list of eligible blocks (without those under an open editor, using the
  editors it already reads at `:286`) and their line spans once per plan, and `expected` reads that
  list instead of calling `blocks()` per thread. The `session().blocks` the planner reads
  (`src/page/modules/commentPlan.ts:210`) may serve the same list for that plan. Same plan, same
  threads planned again, same page.
- No SwRS text changes. Existing tests stay green unchanged:
  `test/page/modules/commentThreadsUpdate.test.ts` (REVIEW-044 S1 to S6, including "reads the mapped
  blocks once"), `test/core/comments/placementCheckCost.test.ts`,
  `test/page/threadChangeInChromium.test.ts`, `test/page/threadCreateInChromium.test.ts`.
- New cost test, `@tests_req SwRS-MDOKFSTUDIO-REVIEW-044` (an existing scenario, the coder picks
  it), in `test/page/modules/commentThreadsUpdate.test.ts` or a new file beside it if the 1 500-line
  test limit requires: on a page whose positions compare (the memory's path, not the "plan whole"
  path of a document without `compareDocumentPosition`), a change that plans N threads again and one
  that plans 2N; the count of whole-document `querySelectorAll` calls during each plan is the same.
  It fails on today's code (one `EDITING` query per thread planned).

### 2A. "Inside chrome" passed down the numbering (core, pure refactor)

File: `src/core/mapping/rawCopyTree.ts`, class `RawCopyTree` (`@implements_req
SwRS-MDOKFSTUDIO-EDIT-059`), shared by the raw copy (`src/page/features/rawCopy.ts:149`) and the
compose box (`src/page/modules/selectionBetween.ts:29`, called by `open()` of
`src/page/modules/commentCompose.ts`).

- Today the constructor numbers every node (`number`, `:50-58`) and, for each text or atomic inline,
  calls `inChrome`, which walks all its ancestors up to the content and builds a chrome probe for each
  (`chromeAncestor`, `:76-86`).
- After: `number(node, next, inChrome)` carries whether an ancestor is chrome: one `isChrome` test per
  element, inherited by its descendants, in place of one ancestor walk per text. The content element
  itself is never tested, as today (the walk stops at `content`). `chromeAncestor` stays for
  `outOfChrome` (two calls per selection). Same `order`, `last` and `texts`, so the same edges, raw
  copy and selection.
- No SwRS text changes. Existing tests stay green unchanged: `test/core/mapping/rawCopy.test.ts`,
  the `rawCopyBalance*.test.ts` files, `test/page/modules/commentCompose.test.ts`.
- New cost test, `@tests_req SwRS-MDOKFSTUDIO-EDIT-059`, under `test/core/mapping/`: a counting
  adapter (counts `parent`, `hasClass`, `attributeNames` calls) over a tree whose texts sit at depth d
  and at depth 2d, same text count; the constructor's probe calls do not grow with the depth (or: are
  at most a constant per node). It fails on today's code.
- 2A stays in scope; it is dropped only if the Driver reaches the round limit and says so
  (`02-answers.md`). Dropped, the PR says so and the CHANGELOG line names no compose-box gain.

### Probe: `threadChangeFallbacks` in the `comment` journey's report

The owner wants this counter in the evidence (`intake/request.md`).

- `src/host-vscode/testHooks.ts` `getActivePreviewForTests()`: also returns
  `threadChangeFallbacks` (from `preview.probe`, `src/session/previewSession.ts:79`).
- `test/integration/perfComplex.ts` `comment()`: the journey's report holds the counter before and
  after the journey (beside `renders`), as `reloadedDuringSave` and `renders` are today.
- `test/integration/perfCampaignReport.ts` and `test/integration/perfCampaign.ts`: the campaign
  pools it per launch for the `comment` journey, and `summary.md` shows it per launch beside "Full
  page document assignments during each journey" (information only, never a failure, like the
  assignments). A unit test in `test/build/perfCampaign.test.ts`, like the one of `reloadCounts`.

### CHANGELOG

One `perf:` line under "Unreleased" in `CHANGELOG.md`, with the CR and PR, saying in the user's terms
that saving a comment on a large threaded document no longer reloads the page and that Save and the
compose box are faster, with the medians of the campaign run below (2 MB and 500 kB, before from the
baseline document, after from this run), never the advisor's prototype figures (`02-answers.md`).

## Out of scope

- 1C (no new plan for a thread that only shifted lines), 2B (selection read without numbering), 2C
  (box shown before the selection is read).
- Problem 3 (a comment action scrolls the preview; the thread journey) and the probe fixes 3B: CR 2.
- Problem 4 (opening time) and every option 4A to 4F.
- The host time before the update is posted (0.7 to 1.5 s) and the growth of the page work with
  each Save.
- Any other SwRS text; the release itself and its version bump.

## Evidence

1. `just check` passes; the three new tests (S13, plan query count, numbering probe count) are shown
   failing on `main` `9fd595f5` and passing at the head (the coder or Verifier runs each new test
   against the old source once and records the output).
2. `just requirements-lint` passes after `just requirements-update`; REVIEW-076 shows the 30-second
   description, the new S6 and S13, and `requirements/tiers/log.md` has the dated entry.
3. The CR's heavy step, on the Foreman's machine, idle, one campaign run at a time and no other local
   test meanwhile (`02-answers.md`), at the pushed head with a clean tree:
   `just perf-campaign --document 2m --journey comment --launches 3`, then
   `just perf-campaign --document 500k --journey comment --launches 3`. From each
   `out/reports/perf-campaign/<date>-<commit>/summary.md` and `report.json`:
   - "Full page document assignments" of `comment` = 0 in every launch;
   - `threadChangeFallbacks` = 0 in every launch;
   - "Save to highlight" median and p95, and "Comment button to compose box" median and p95, set
     beside the baseline document's figures.
   The figures go in the PR body and the CHANGELOG line. A figure still over its threshold (expected:
   Save near 1.9 s and the box near 300 ms on 2 MB, per the advisor) is reported, not a failure; a
   full page assignment or a fallback is a failure of this CR.
4. `just preflight` passes (the completion gate; on Windows its static and security stages).

## Questions for the Chief of Staff

1. **The time before the post.** The advisor starts the wait when the update is posted. Today the 2 s
   timer also covers the `threadsFor` await inside `send`, before the post: if that await never
   settled, nothing would render. `threadsFor` failing is already caught (fallback). Options:
   (a) nothing guards the time before the post (the advisor's design taken literally);
   (b) the 30 s wait is armed in `tryApply` and armed again from the post;
   (c) keep the 2 s for the time before the post and arm the 30 s at the post (risk: the host time
   before the post reaches 1.5 s on 2 MB, near 2 s).
   Recommendation: (b), no reload risk and no hang.
2. **Release notes.** The request says the release notes quote the campaign medians. This
   specification has this CR write only the CHANGELOG line, and leaves `docs/releases-notes/` to the
   1.18.0 release, which takes the figures from that line and the PR. Confirm, or this CR also writes
   a highlight in the 1.18.0 release notes.
