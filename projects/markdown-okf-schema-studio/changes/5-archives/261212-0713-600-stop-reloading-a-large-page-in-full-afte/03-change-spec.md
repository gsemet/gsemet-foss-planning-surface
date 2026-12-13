# Stop reloading a large page in full after a block commit

## Goal

On a large document, committing a block edit (or typing in the source editor) sends the page a
content patch. When the page needs more than 2 s to apply it and report ready, the host gives up and
assigns the whole page document again: the reader waits for a second full load, and a block editor
opened in the meantime is destroyed. The performance study CR-592 (finding 1 of its
`04-study-report.md`, measured on `c0d08b2f`) saw it on the 2 MB mixed document: patch posted at
1958 ms, full reload at 4014 ms, page ready at 5442 ms, shown at 6135 ms, where a commit whose patch
took under 2 s showed at 3515 ms. In the study's first three 2 MB editing launches the page was
reloaded under the journey and the typing and live journeys failed; the study does not isolate why
those launches reloaded: they ran without waiting for the page at rest before each edit, and the
first 2 MB editing launches ran under 53 % and 83 % load (study report, "Load and duration" and the
note under "Measures").

After this change, a page that confirmed receipt of a patch and is applying it is not reloaded for
being slow: it has 30 s from its receipt to report ready. The full reload stays for the cases it
exists for: a page that never received the patch, refused it, failed while applying it, or confirmed
receipt and then reported neither ready nor failure within 30 s (02-answers, answer of the user).
Nothing else the user sees or can do changes (02-answers: "No visible
behaviour change other than speed, and the end of unwanted page reloads").

### Dependencies

- CR-594 to CR-597 (web embedding): they change the same session and page code. This CR runs after
  them; this specification names behaviour and seams (functions, messages, files), not line numbers,
  and the change covers the web host as well as VS Code (02-answers).
- CR-593 (performance report and tools): it brings `just perf-campaign`, the measure of the figures
  to improve (02-answers), which this CR extends (section 5) and uses for evidence E0 and E5. This CR
  runs after CR-593 is on `main`.
- Runs before `make-a-source-editor-keystroke-cheap-on-` and `save-a-comment-without-rendering-the-who`
  (02-answers, "Settled by the Chief of Staff under the delegation of the user": order). The wait of
  `save-a-comment-without-rendering-the-who` (its section on the host: the page's confirmation of a
  thread-only update within the 2 s of `CONTENT_PATCH_ACK_TIMEOUT_MS`) keeps its own meaning: 2 s
  for the page's confirmation of that update, not the delivery wait or the 30 s apply guard of
  section 3. This CR keeps the constant's value at 2 000 ms, so that specification stays true; if
  that CR reuses the constant, it does not inherit the receipt rules of this one.

## Where the time goes today (read at `170f3d3d`)

- `src/session/features/rendering.ts` (`updatePreview` path): when a render can be patched, the host
  calls `postContentPatch` then `armContentPatchFallback(preview, result.stage)`.
- `src/session/features/pageDocument.ts`, `armContentPatchFallback`: after
  `CONTENT_PATCH_ACK_TIMEOUT_MS` (`src/session/features/pageLoadState.ts`, 2 000 ms), if the page has
  not reported ready for that stage (`page.readyRequestId`), it calls `freshNonceRecord` and
  `assignWebviewHtml` with the whole html; `assignWebviewHtml` counts the assignment in
  `probe.htmlAssignments`.
- `src/session/pageMessages.ts`, `handlePageState`: a `previewReady` for an earlier request of a patch
  chain re-arms the 2 s wait for the newest stage (SwRS-MDOKFSTUDIO-LIFE-071, S6).
- `src/page/features/hostHandlers.ts` hands `previewContentPatch` to
  `src/page/features/contentPatch.ts`, `applyContentPatch`, which runs in one synchronous task: close
  editors, `contentMorph.replace`, `initializeContent` (it measures every mapped block through
  `rt.scroll.measure()`), then `postPreviewReady()`. On the 2 MB page this task alone can exceed 2 s
  (study profile: `getBoundingClientRect` 1.7 s, style recalculation 1.7 s, layout 1.1 s in the
  editing journeys). The host hears nothing from the page until it ends.
- A patch the page's host message filter refuses (`src/core/protocol/hostToPage.ts`, addressing
  `"render"`: identifiers that do not match) is dropped without a word; an exception inside
  `applyContentPatch` is not caught (`src/page/hostMessages.ts`), so no ready follows. In both cases
  the 2 s fallback is today the only recovery.

## What changes

The request proposes two mechanisms: acknowledge the receipt of a patch apart from its completion,
or scale the wait with the page size. The Chief of Staff chose the receipt, under a condition proved
first (evidence E0): on the 2 MB document in a real window, the host must get the receipt before it
gets the ready report, and within the 2 s delivery wait of section 3. If it does not, the CR stops before any other work and comes back with the
figure; scaling the wait is not done in this CR.

### Order of work

1. Sections 1 and 2 and the host's recording of the receipt (section 3), then E0 in a real window.
2. Only if E0 holds: the rest of section 3, sections 4 to 6, and evidence E1 to E6.

### 1. Protocol: two page-to-host messages

In `src/core/protocol/pageToHostMessages.ts` and `src/core/protocol/pageToHost.ts` (the three steps
its header comment lists), two page-state messages, addressed like `previewReady` (document id,
revision and request id of the render the patch moves the page to, that is `message.next`):

- `previewContentPatchReceived`: the page accepted a content patch and starts applying it.
- `previewContentPatchFailed`: applying an accepted content patch threw; the page is in an unknown
  state.

Both carry no other field. Their validators bound them as every page-state message is bounded. Their
gate in `PAGE_MESSAGE_GATES` (`src/session/pageMessages.ts`) is `"page-state"`. If the web host's
table of page-to-host messages that may write (CR-596, `src/session/pageMessages.ts`) is on `main`,
both are classified as messages that do not write. The names may change in review; the glossary
(`.agents/glossary/common.md`) gets an entry for the receipt next to "Content patch".

### 2. Page: say the patch arrived, and say when it failed

In `src/page/features/contentPatch.ts`, `applyContentPatch`, after the content container was found
(the filter already accepted the message):

- first, before any other work, post `previewContentPatchReceived` with the identifiers of
  `message.next`;
- run the rest as today; if it throws, post `previewContentPatchFailed` with the same identifiers,
  then let the error go on as today (it is still logged as an uncaught error of the page).

A patch the filter refuses, or a page without its content container, posts neither (the host's wait
of section 3 still covers it). Nothing the user sees changes in the page.

### 3. Host: wait for the delivery, never for the work

In `src/session/features/pageDocument.ts`, `src/session/features/pageLoadState.ts` and
`src/session/pageMessages.ts`. `PageLoadState` records the receipt (for example
`receivedRequestId`), cleared with the other fields when a new document is assigned
(`assignWebviewHtml`). Two waits, never running together:

- the delivery wait, 2 s (`CONTENT_PATCH_ACK_TIMEOUT_MS`, unchanged value): it now covers only the
  delivery of the newest posted patch, and it never runs while the page is inside a patch it
  acknowledged (received, not yet reported ready or failed);
- the apply guard, 30 s (a new constant beside it in `pageLoadState.ts`, for example
  `CONTENT_PATCH_APPLY_TIMEOUT_MS = 30_000`): it runs while the page is inside an acknowledged
  patch, from that patch's receipt, and loads the full document when it expires (02-answers, answer
  of the user: "the full page is loaded again if neither a ready report nor a failure report comes
  within 30 s of the receipt").

The rules:

- Posting a patch: if the page is not inside an acknowledged patch, the 2 s wait for this patch
  starts, as today. If it is (a chain: the page acknowledged an earlier patch and has not reported
  ready for it), no delivery wait starts; the apply guard of that earlier patch keeps running.
- A receipt for any patch of the current chain (the newest or an earlier one) stops the delivery
  wait and starts the apply guard, 30 s from this receipt: the page is now inside that patch. A
  receipt for a later patch of the chain replaces the guard of an earlier one, starting again from
  the new receipt.
- The ready report of an earlier patch of the chain ends that patch and stops its apply guard: if
  the newest patch is not yet acknowledged, its 2 s wait starts from that report. This replaces
  today's restart of LIFE-071 S6 ("a ready report for the first restarts the wait for the newest"),
  which is kept as a consequence. The page handles messages in order, so the newest patch is
  delivered only after the earlier ones are applied; its 2 s therefore count only the delivery that
  follows the last earlier patch.
- A receipt for the newest patch, then only the apply guard until its ready report or failure: a
  page that reports ready within 30 s of the receipt keeps its document, however long the work
  took.
- The apply guard expires (30 s after a receipt, with neither a ready report nor a failure report
  for that patch or a later one of the chain): the full document is loaded, as the timer does today
  (`freshNonceRecord`, then `assignWebviewHtml`), and every wait ends. An editor opened in the page
  is lost with it, as with any full reload today.
- `previewContentPatchFailed` for any patch of the chain loads the full document at once, the same
  way, and ends every wait.
- A newest patch the page does not acknowledge within its 2 s (lost message, refused patch, page that
  was destroyed) gets the full document as today. `reportsReloadedDocument` (LIFE-071 S7) is
  unchanged, and it is also how the reload of an expired apply guard is reported.
- `previewReady` for the newest stage clears everything (both waits) as today.
- A receipt or failure report whose identifiers belong to no patch of the current chain (another
  document, an older document) changes nothing.

The edit lock is untouched: `applyContentPatch` closes the page's editors before it applies the
patch and reports ready with `blockEditOpen` as today. An editor the user opens after that ready
report, even one that came more than 2 s after the post, is no longer destroyed by a reload, since no
2 s timer is left to fire; the host holds later renders for it (STAB-03) as for any open editor.

### 4. Both hosts

The change lives in `src/core/protocol`, `src/page` and `src/session`, which the VS Code host
(`src/host-vscode/`) and the web host (`src/host-web/`, CR-596) share. No host-specific code is
expected; if the web host's frame transport filters page message types by a list of its own, the two
types are added to it.

### 5. Measuring with `just perf-campaign` (CR-593)

Extending CR-593's command in this CR is accepted by the Chief of Staff.

- Reload count: for every journey of the campaign, `just perf-campaign` reports the number of full
  page document assignments during the journey (the `htmlAssignments` count of the preview probe,
  `src/session/previewSession.ts`, read through `src/host-vscode/testHooks.ts` before and after each
  measured gesture, the assignment of the journey's own opening excluded), in the JSON and the
  Markdown reports, next to the timings. A count above zero is information, never a failure
  (02-answers: no new blocking threshold).
- Receipt timing, for E0: the probe records, per content patch, the host time at which the patch was
  posted, the receipt arrived and the ready report arrived (only while the test hooks are on, as the
  rest of the probe). `just perf-campaign` reports, for the block commit and source-editor live
  keystroke journeys, per patch the three gaps "post to receipt", "delivery" (from the start of the
  patch's delivery wait as section 3 defines it, that is its post, or the ready report of the patch
  before it in a chain when that report came later, to its receipt) and "receipt to ready", how many
  patches had their receipt arrive at the host before their ready report, and how many had a
  delivery gap over 2 000 ms.
- Launch condition of section E5: if `just perf-campaign` can only wait for the page at rest before
  each edit, this CR adds a parameter (off by default) that issues each edit as soon as the previous
  one has shown, one of the two conditions of the study's first three 2 MB launches (the other,
  the load, is not reproduced on purpose).

### 6. Requirements and documents

- SwRS-MDOKFSTUDIO-LIFE-071 (`requirements/tiers/swrs/lifecycle-sync/`): scenario S6 is renamed (for
  example "The wait of 2 seconds for a patch to reach the page") and its rows become:
  - a posted patch the page never acknowledges, 2000 ms pass: the page document is assigned;
  - a page that acknowledges the patch in time and reports ready later, within 30 seconds of the
    receipt: the page keeps its document;
  - a page that acknowledges the patch and reports neither ready nor failure within 30000 ms of the
    receipt: the page document is assigned;
  - a chain of patches: while the page is inside an acknowledged patch no 2 second wait runs; the
    2 second wait for the newest patch starts from the ready report of the patch before it;
  - a failure report for a patch of the chain: the page document is assigned at once;
  - a ready report that names the newest stage: the wait is cleared and the document is kept.
  Its verification notes name the new tests (E1, `@tests_req SwRS-MDOKFSTUDIO-LIFE-071#S6`). No new
  requirement id (`just requirements-ids-check`). The host handlers of the two messages
  (`src/session/pageMessages.ts`, `src/session/features/pageDocument.ts`) carry
  `@implements_req SwRS-MDOKFSTUDIO-LIFE-071`.
- SwRS-MDOKFSTUDIO-LIFE-069 (`requirements/tiers/swrs/lifecycle-sync/`) states the page's two
  reports, in scenario S5 "Ready report after a patch" (renamed, for example "Receipt and ready
  report after a patch"), whose GIVEN/WHEN/THEN becomes rows:
  - a patch moving the page from request 1 to request 2, accepted by the page: it posts
    `previewContentPatchReceived` for request 2 before any other work, then `previewReady` for
    request 2 with its reading state (and `blockEditOpen` false if a block editor was open when the
    patch arrived, as today);
  - an accepted patch whose application throws: it posts `previewContentPatchFailed` for request 2
    and no `previewReady`;
  - a patch the page's host message filter refuses: it posts neither.
  `applyContentPatch` (`src/page/features/contentPatch.ts`) carries
  `@implements_req SwRS-MDOKFSTUDIO-LIFE-069`; the test of E2 carries
  `@tests_req SwRS-MDOKFSTUDIO-LIFE-069#S5`, beside the existing S5 test of
  `test/page/runtimeContentPatch.test.ts`; the verification notes name it.
- StRS-MDOKFSTUDIO-LIFE-005 is not changed: "A page that does not answer an update in time gets the
  whole page" stays true.
- `requirements/tiers/log.md`: a dated entry; `just requirements-update`.
- `CHANGELOG.md`, "Unreleased": one `fix:` line in the file's wording (a large page is no longer
  reloaded in full when it takes more than 2 s to apply an update, so an editor opened after the
  update is no longer destroyed by the reload; a page that confirmed an update and gives no news for
  30 s is still reloaded), claiming nothing more about editors,
  naming the CR and the PR. Per the owner's rule on performance fixes, the release
  notes of the next version give it a highlight with the figures of E5.
- The `just perf-campaign` documentation CR-593 adds gets the reload count, the receipt gaps and
  the launch parameter of section 5, if any.
- The writing skill is not touched (no rendered syntax changes).

## Decisions of the grill (02-answers, 2026-12-11)

1. The owner approved this item in the performance rework group and let the Chief of Staff finalize
   and plan it. Applied: this specification.
2. Source of facts and figures: the accepted study report of CR-592. Applied: Goal and "Where the
   time goes", figures quoted from it.
3. No visible behaviour change other than speed and the end of unwanted page reloads; a change of
   what the user sees or can do is a question. Applied: sections 2 and 3 change no rendering, no
   message shown, no control; the only user-visible effect is the reload that no longer happens.
4. The target is the study's threshold for the journeys this item touches; where this item alone
   cannot reach it, the figure to improve and its before/after measure with `just perf-campaign`;
   no new blocking threshold in CI. Applied: section 5 and evidence E5, for the two journeys this
   item touches:
   - block commit (limit 500 ms): not reachable by this item alone (the commit itself costs 5.1 s
     median at 2 MB, findings 2 and 5 of the study); the figures to improve are the reload count and
     the commit p95 (35 493 ms in the study); the 500 ms limit is reported, not required;
   - source-editor live keystroke (limit 100 ms): not reachable by this item alone (2 983 ms median
     at 2 MB, finding 2); the figures to improve are the reload count and the journey completing in
     every launch (the study's first three 2 MB launches failed it); the 100 ms limit is reported,
     not required.
5. Runs after CR-594 to CR-597; names behaviour and seams, not line numbers; covers the web host as
   well as VS Code. Applied: "Dependencies", section 4, and this document cites functions and files
   only. The dependency on CR-593 is stated beside it (Chief of Staff, below).
6. Answer of the user (2026-12-11): a page that confirms receipt of a patch and then hangs without
   an error gets the full page again if neither a ready report nor a failure report comes within
   30 s of the receipt. Applied: Goal, section 3 (the apply guard), the LIFE-071 S6 rows of
   section 6, the `CHANGELOG.md` line, and evidence E1 (was Q2).

### Settled by the Chief of Staff under the delegation of the user (02-answers, 2026-12-11)

7. Mechanism: the page posts a receipt; the first evidence is a real-window measure on the 2 MB
   document, and the CR stops with the figures if a receipt does not arrive in time. Applied:
   "What changes" (order of work), sections 1 to 3, evidence E0 (in time: before the ready report
   and within the 2 s delivery wait).
8. No wait runs while the page is inside a patch it acknowledged. Applied: section 3 (in a chain,
   the 2 s wait of the newest patch runs only from the ready report of the patch before it).
9. CR-593 is a dependency, and this CR extends `just perf-campaign` with the reload count. Applied:
   "Dependencies", section 5.
10. Order: this CR runs before `make-a-source-editor-keystroke-cheap-on-` and
    `save-a-comment-without-rendering-the-who`. Applied: "Dependencies".

Further, from the Chief of Staff's spec-critic round (2026-12-11), as details of 7 to 9: the reload
count is reported for every journey of the campaign; E5 measures it before and after under a stated
launch condition; the live source-editor keystroke journey is part of decision 4 and E5.

## Out of scope

- Making the patch itself cheaper on a large page (host analysis, morph, measuring every block,
  restyle): study findings 2, 4, 5 and 7, their own inbox items.
- The slow edit-mode toggle after several commits (finding 8, its own item).
- A different value of `CONTENT_PATCH_ACK_TIMEOUT_MS` or of the 30 s apply guard, or a wait scaled with the page or patch size:
  if E0 fails, that is a new decision, not this CR's work.
- An immediate full reload when the page refuses a patch (it still waits 2 s, as today).
- A CI threshold on any of these figures.

## Evidence

- E0, first, real window, before the rest of the work: with sections 1, 2 and the receipt
  recording of section 3 in place, `just perf-campaign` on the Windows PC (screen unlocked, load
  under 20 % as the study did), the 2 MB mixed document, the block commit and source-editor live
  keystroke journeys, 3 launches each. For every content patch: the host times of post, receipt and
  ready report, and the gaps "post to receipt", "delivery" and "receipt to ready" (section 5). Holds
  when both are true:
  - for every patch whose ready report came more than 2 s after it was posted, the receipt reached
    the host before the ready report;
  - for every patch, the receipt came within the delivery wait as section 3 defines it: a delivery
    gap (from its post, or from the ready report of the patch before it in a chain when that came
    later, to its receipt) of at most 2 000 ms.
  If either fails for any patch (a receipt with or after its ready report: the page's message is
  held until the synchronous work ends; or a delivery gap over 2 000 ms: the 2 s wait would still
  reload), the CR stops: the coder reports the figures (median and maximum of the three gaps, the
  count of patches concerned for each condition) to the Chief of Staff and does no further work.
  The figures are quoted in the PR body either way.
- E1, host, fake timers (`test/host/previewTiming.test.ts`, beside the existing LIFE-071 S6 tests,
  carrying `@tests_req SwRS-MDOKFSTUDIO-LIFE-071#S6`):
  - a patched page that acknowledges the patch at 1 999 ms and reports ready at 10 000 ms keeps its
    document: no assignment (this test fails on the code before the change, constitution section 3);
  - a patch never acknowledged gets the full document at 2 000 ms and not at 1 999 ms (the existing
    test, unchanged);
  - a patch acknowledged at time R that gets neither a ready report nor a failure report gets the
    full document, with a fresh nonce, at R + 30 000 ms and not at R + 29 999 ms, and no later timer
    assigns it again; the same patch reporting ready at R + 29 999 ms keeps its document;
  - a chain of two patches: the page acknowledges the first, the second is posted, the page stays
    inside the first for 10 000 ms: no assignment; then the first reports ready at time T and the
    second is never acknowledged: the full document comes at T + 2 000 ms and not at T + 1 999 ms;
  - the same chain, the second acknowledged at T + 1 999 ms and ready 10 000 ms later: no
    assignment;
  - the same chain, the first acknowledged at R1 and the second acknowledged (with no ready report
    for the first) at R1 + 20 000 ms, then silence: the full document comes at R1 + 50 000 ms, not at
    R1 + 30 000 ms (the later receipt restarts the guard);
  - a failure report for the newest stage, and one for an earlier patch of the chain, each assign
    the full document at once, with a fresh nonce, and no later timer assigns it again;
  - a receipt for a stage outside the current chain (another document) changes nothing;
  - an editor opened after a late ready report: the page acknowledges a patch at 1 999 ms and
    reports ready at 3 000 ms (more than 2 s after the post), then opens a block editor (its block
    edit message, which takes the edit lock); 30 000 ms more pass: no assignment, the edit lock is
    still held (`pageEditorOpen` true), and a render that finishes meanwhile is held for it, not
    posted.
- E2, page (`test/page/runtimeContentPatch.test.ts`, carrying
  `@tests_req SwRS-MDOKFSTUDIO-LIFE-069#S5`): an accepted patch posts
  `previewContentPatchReceived` with the `next` identifiers before `previewReady`; a patch the filter
  refuses posts neither; a patch whose apply throws (a stubbed part that throws) posts
  `previewContentPatchFailed` and no `previewReady`.
- E3, protocol (`test/core/protocol/`, the existing page-to-host validator tests): both messages pass
  with valid identifiers and are refused with a malformed or oversized field; the gate table and, if
  present, the web host's write classification hold both types (their exhaustiveness checks compile).
- E4, web host: if CR-596 brings a host test harness for `src/host-web/`, one test there posts a
  patch to a page that acknowledges it and reports ready after more than 2 s, and asserts no
  document reload; otherwise E1 covers it, since the session code is shared (said in the PR body).
- E5, before and after, `just perf-campaign` on the Windows PC (screen unlocked, load under 20 %),
  the 2 MB mixed document, the block commit and source-editor live keystroke journeys, 3 launches
  each, in the launch condition below:
  - launch condition: each edit issued as soon as the previous one has shown, without waiting for
    the page at rest (one condition of the study's first three 2 MB launches; the study does not say
    whether this or the load of those launches caused their reloads), load under 20 %; section 5
    adds the parameter if CR-593's command lacks it;
  - before: the PR's base commit with only the measuring part of section 5 applied on top (reload
    count and, if added, the launch parameter; none of sections 1 to 3), so the reload count is
    measured the same way on both sides; median, p95 and sample count of both journeys, the reload
    count per launch, and whether each launch completed both journeys. The "before" run must show at
    least one reload; if it shows none in 3 launches, the condition does not reproduce finding 1, and
    the coder reports the figures to the Chief of Staff instead of claiming the fix;
  - after: the PR head, the same figures; required: a reload count of 0 in every launch and every
    launch completing both journeys. A reload by the 30 s apply guard counts as a reload: if one
    happens, the coder reports the "receipt to ready" gaps of the run to the Chief of Staff instead
    of claiming the fix;
  - reported, not required: the commit p95 against the "before" one and the study's 35 493 ms, the
    500 ms block commit limit and the 100 ms live keystroke limit;
  - both Markdown summaries quoted in the PR body, without home paths. The reload count of every
    other journey of the campaign is quoted too when the run covers it.
- E6, gates: `just check` passes, `just preflight` passes (on Windows its static and security
  stages; the CI runs the others), `just requirements-update` leaves no diff, okfreq validate with
  `--check-links` passes.

## Questions for the Chief of Staff

None.
