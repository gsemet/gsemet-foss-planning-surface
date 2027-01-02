# CR-653 investigation: first-word comment starts on the selected word
Smallest change: one pure resolver of the start (`src/core/comments/`), one catalogue module that writes R0-R4 (replacing the
`inlinePlaces()` fallback), the same catalogue reused by the old-form repair, and the page checks adapted. No new setting or message.
- Risk (size): `inFilePlacement.ts` is 688 of 800 lines (the limit of `just check-limits`): the catalogue and the resolver go to new files.
- Risk (design): `planTextMove` takes `placed.edits` as two markers (`slice(0, 2)`, `[first, last]`); R3 (text moves to the next line)
  and R1 table pipes add edits, so the move planner and `markersOnly` must carry them. Moving away from R3 needs the join in `planDelete`.
- Risk (spec claim to test first): the page highlight is DOM-based (text between the two marker elements, `commentPlan.ts`). It may
  already start at the right place for an old form; `convertThreadMarkers` may need no resolver. Measure in Chromium before coding it.
- Risk (cost): a new real-window scenario enters the stress plan and must pass the `stress` CI job (CONTRIBUTING, CI rule 12).
- Risk (stack): CR-652 is already in the base (HEAD `e4516b2a`); no conflict found, `sameOtherThreads` collapses white space only.
- Rounds proposed: 3 (below). Questions for the user: none. The three readings the spec flags stay the owner's to confirm.
open: none

## Files and entry points (read in the worktree at `e4516b2a`; no `node_modules` there, so nothing was run)

Write side
- `src/core/comments/inFilePlacement.ts`: `inlinePlaces()` (L350-409, falls back to the end of the previous text line and climbs out of
  every nested opening: the cause), `attempts()` (L445, widens to the top-level block), `plainPage()` (L530, the plain-reader check),
  `planNewThread()` (L549, the loop over attempts with the checks), `LINE_LEAD` (L123), header comment L1-13 (states the old rule).
  The refusal "right after `:::`" comes from `previousText()` / `closed` returning no inline place and `blockLines`; R2 removes it.
- `src/core/comments/inFileThreads.ts`: `MarkerPlace` (L386, only `inline` with `lead` and top-level `block`), `planCreate()` (L426),
  `planDelete()` (L316, removes an own-line marker with its line; has no R3 join), `blockEdit()`/`blockOffset()` (thread block position).
- `src/core/comments/inFileSameThreads.ts`: collapses white space, so R2 and R3 line splits do not trip it; added table pipes would
  differ in another thread's text inside the same table (rare, falls back to the wide place).
- `src/core/mapping/rawCopyScan.ts`: `scanSource` gives lines with `kind`, `chain` (prefix of each container: `>`, indentation, list),
  nodes (`fence` for `:::`, `alert`, `item`, `footnote`, `table`, `atx`, `def`, `setext`) with `openLines`, `closeLine`, `options`.
  This is the tool for the own-line prefix (R2) and for the item content indentation (R3). `LineInfo.textFrom` is the content start.
- `src/core/comments/inFileSource.ts`: `textBetween()` (L306, takes the first non-space character after the start marker; the
  place for the resolver), `findRetargetable()` (L283, gives `retarget: "text"` = the grips), `topLevelBlocks()` (L396).
Reading consumers
- `inFileTextMove.ts`: `planTextMove()` and `START_LEAD` (L25, a lead of `[\s>#*+\-\d.)|:\\]`; it refuses an own-line marker above an
  option line or a title, so it must use the resolver: "start resolved from the written text equals the wanted start").
- `src/session/features/textComments.ts` (`planTextRetarget`) and `documentComments.ts` (L106-167, posts `retarget`): unchanged if the
  core keeps its signatures.
- `src/core/render/commentMarkers.ts`: `convertThreadMarkers()` (L318) makes each marker a hidden `span`/`div` (`noSourceLine`);
  `markersOnly()` (L244) handles an own-line marker in a list item. Called from the stage "comment thread markers" of
  `src/core/render/mystRenderer.ts` (L349, `state.source` is available there).
- Page: `src/page/modules/commentPlan.ts` (highlight = text between the marker elements, `SKIP` skips generated titles),
  `textRetarget.ts` (grips), `firstBlockMark.ts`, `firstClearance.ts` (read the start marker element).
Repair
- `src/core/comments/inFileRepair.ts` (90 lines): `planMarkerRepair()` handles only a start at the end of a text line before an ATX
  heading; called by `onDocumentWillSave` in `src/session/hostEvents.ts` (L385-403: setting `showComments`, no trust check, never blocks).
Renderer checks named by the spec: `src/core/render/mystGithubAlerts.ts` (alert marker line, L29-115) and the alert pattern in
`rawCopyScan.ts` (`ALERT`, L~95); `src/core/render/mystGridToctree.ts` (card and tab titles; tab items are `noSourceLine`, L478-496).
Tests present: `test/core/comments/inFilePlacement.test.ts` (971 lines; limit 1500 for tests), `inFileRepair.test.ts` (137),
`inFileTextMove.test.ts` (326), `consecutiveThreads.test.ts`, `test/session/commentRepairOnSave.test.ts`,
`test/page/commentInContainerInChromium.test.ts` (533, uses the host's `planNewThread` and `postedDocumentThreads`),
`textGripDragInChromium.test.ts`, `test/integration/consecutiveComments.test.ts` (CR-652's real-window scenario: the template).
Texts: `docs/cfm/0.1/index.md` L242 ("Where the markers go"), `test/core/render/cfm-spec-examples/0.1.json`, `docs/user/review-comments.md`,
`skills/writing-for-markdown-okf-schema-studio/` (+ `test/core/render/writingSkill.test.ts`), requirements REVIEW-045, -046, -049, -055,
-064, -082, -083 in `requirements/tiers/swrs/review/`, `requirements/tiers/log.md`, `CHANGELOG.md`.
Matrix part 2 has no precedent: `sphinx/tests/` holds one test file and `fixtures/`; the prototypes (`prototypes/01`, `02` in the CR
folder: `js.mjs`, `py.py`, `cmp.py`, `gen*.py`) are the working base for both parts; the lock files already hold the readers
(spec: no new package).

## Risks

1. File size. `inFilePlacement.ts` (688) cannot take the catalogue. New files, for example `inFileStart.ts` (resolver, sync, pure,
   reads `scanSource`) and `inFileCatalogue.ts` (the place of a start for a word: R0-R4 and the exception, with prefix and item
   indentation), both imported by the planner, the repair and `inFileTextMove.ts`. `inFileSource.ts` (426) and `inFileThreads.ts` (468)
   can grow by about 100 lines each. Import boundaries (`just check`) stay inside `core`.
2. The list of edits is no longer "two markers and a block". `planNewThread` with `markersOnly` keeps `created.slice(0, 2)` and
   `planTextMove` reads `[first, last]` from `placed.edits`. R3 adds an edit (the text moves to its own line, indented), R1 on a
   table without outer pipes adds one edit per row. A move to or from such a place must carry all of them; moving away from R3 needs the
   join back (`planDelete(keepBlock)` is what `planTextMove` uses for its removals). Pipes are never removed (spec).
3. Reading ties the places together. `textBetween` feeds `retarget: "text"` (grips); the planner's new check "start read from the
   written text is the first selected character" runs on the whole loop, so a wrong resolver makes every attempt fail and falls back to the
   whole block silently. Test the resolver alone first, on the table of "Reading", with other threads' markers and blocks between.
4. Page highlight. Per `commentPlan.ts` the highlight is everything between the two marker elements minus `SKIP` (generated titles). For an
   old form `Intro.[S]` / `:::{admonition} Title two` / `Inner[E]` the DOM already starts at the title, which is also what the resolver
   says (then Q11 widens). The spec's sentence "the page highlight (`convertThreadMarkers`) uses the resolver" may therefore be
   unneeded, or needed only where a marker element sits in a title or in a hidden part. Decide by a Chromium measurement on the
   reproduction rows (before any code), and report the result; do not add a tree-side start move if the DOM is already right.
5. Plain-reader check. R2 in a `:::` or alert body splits one paragraph for markdown-it. Simplest exact check: the marker text removed
   by `MARKERS` leaves an empty line, so `plainPage(after)` must equal `plainPage(source with a blank line at that place)`; any
   other difference still fails. Keep `plainBefore` cached.
6. Tests that state the old rule. `inFilePlacement.test.ts`, `consecutiveThreads.test.ts`, `commentInContainerInChromium.test.ts`,
   `inFileTextMove.test.ts` assert glued forms and the "after `:::`" refusal; they change on purpose (grep for `Intro.${S}`-like
   strings, `CANNOT_PLACE_COMMENT` expectations). Each changed expectation goes in the report, one line with its reason.
7. Quote and list-item shapes. R2 inside `> ` and in list items needs the prefix of the word's line from `scan.lines[i].chain`
   (segments `from..to`); a later paragraph of an item uses the item's indentation. R3 for a numbered item needs the width of
   `2. ` for the next line's indent; a tab or an uneven indent falls back to the wide place (state it, do not guess).
8. Consecutive comments (CR-652). Two threads on the same first word give `[S1]` / `[S2]` / `Inner[E1][E2]`; the resolver skips other
   threads' markers (rule), the planner must insert the new marker line after the earlier one. Put it in the matrix.
9. CRLF. Own-line markers and R3 use `lineEnding(source)`; the matrix and the reproduction rows run LF and CRLF (spec).
10. Front matter. `parserText` offsets lines by the front matter; R2 "first in the document" with a marker at line 0 must not land
    inside it (`topLevelBlocks` already offsets).
11. Matrix cost. Python part needs one Sphinx build for all cases and the `docs` group (`uv run --no-sync --group docs`); `just
    sphinx-check` has no JUnit for the new file yet (the `justfile` target names one test file: add the new file there and in CI's
    contract artifacts if listed). About a minute each, per spec.
12. Real window. A new scenario goes into `STRESS_SCENARIOS_BY_HOST` (`test/shared/stressPlan.ts`) and the capture registry
    (`test/shared/captureRegistry.ts`, `e2eGroups.ts`, `trustedParts.ts`, as CR-652's commit shows), and it must pass the `stress` CI job.
    Windows runs only the static and security stages of `just preflight`: real-window proof is the heavy CI or a local
    `npm run test:integration`.
13. CFM in place. The examples test (`cfm-spec-examples/0.1.json`) must agree with the edited text; the PR states the departure from
    CONTRIBUTING's version rule (owner's word, spec section 7).

## Questions only the user can answer

None. The spec's three Chief-of-Staff readings (rewrite at the next save; a container title word is R1; widening beyond the container) are
already flagged for the owner and change no step of the plan below if reversed (only the trigger or the table row moves).

## Proposed split into three coder rounds

Round 1: the core, write and read (evidence 1, 2, 3, 5, 9; the JS half of 6).
- New `inFileStart.ts` (resolver) with its own unit tests on the "Reading" table; `textBetween` and `planTextMove` use it, `START_LEAD` goes.
- New `inFileCatalogue.ts`; `MarkerPlace` learns own-line (prefix) and R3; `inlinePlaces()` / `attempts()` / header comment rewritten;
  R1 table pipes; R4 for Q11 on a nested container; the exception (continuation line); the `:::` refusal goes.
- Checks: `plainPage` tolerance, the resolved-start check, `markersOnly` and move planner carrying extra edits, `planDelete` R3 join.
- Renderer checks that the planner's own page check forces (alert under `> [!NOTE]`, card and tab titles, R3 item, footnote start).
- Tests: the reproduction rows failing first (LF and CRLF), the catalogue examples exact, reading, deletion, moves; the case list
  `placementMatrix.cases.json` and `placementMatrix.test.ts` (JS readers) written early and run as the loop's guide.
- Measure the page highlight (risk 4) in `commentInContainerInChromium.test.ts` rows, decide about `convertThreadMarkers`.
Round 2: old forms and the proofs that need a browser or Python (evidence 4, 6 Python half, 8).
- `planMarkerRepair` grows to every rule of "Old forms" (reuses the catalogue module; heading case kept), its tests in
  `inFileRepair.test.ts` and the session test (opening writes nothing, save writes the catalogue form).
- `sphinx/tests/test_comment_placement_matrix.py` on the same JSON (one Sphinx build), the `justfile` / CI wiring.
- `commentInContainerInChromium.test.ts` rows: nested admonition, titled body, second card, tab, list item, alert, footnote, title
  word, each with both grips; fix what they show (renderer or page).
- Show the matrix failing when one place is made unsafe (evidence 6): run once with a deliberate unsafe place, keep the output in the report.
- `@implements_req` / `@tests_req` markers move with the code as it lands.
Round 3: texts, real window, gates (evidence 7, 10, 11).
- Requirements text (045, 046, 055, 049, 064, 082, 083), `just requirements-update`, log entry; CFM 0.1 in place and its examples JSON;
  `docs/user/review-comments.md`; the skill and its test; CHANGELOG `fix:` line.
- Real-window scenario (before/after, see below), stress-plan and capture-registry registration.
- GitHub renderer check of the final examples, one request at a time (report the result).
- `just check`, `just preflight` stages, the heavy CI run on the branch; fix what they find.
Why this order: round 2 depends on the catalogue module and the resolver of round 1; round 3 describes what rounds 1 and 2 settled;
the matrix JSON written in round 1 stops round 2 from reopening the placement code for a case nobody listed.
Risk of the split: the matrix and the browser rows can show a placement bug in round 2; leave room there (the Python half and the
Chromium rows are the likely place for a back-fix). The three-round cap means a failed round 3 has no fourth: do the heavy CI run at the
end of round 2 on the branch once, so round 3 only fixes the residue.

## Evidence plan

Kind: a fix with a visible effect (source text written, highlight, grips) in the preview and in the Markdown source; plus a CFM text change.
Rules that rank above this plan: the Verifier takes before (detached worktree of the base) and after (pushed head) screenshots from a targeted
run, into `work/verifier/evidence/`; the PR's Impacts holds them (pull-request.guidelines.md "Screenshots in the PR"); real-window
captures need a registered id in `test/shared/captureRegistry.ts` (CONTRIBUTING "Real-window captures"); no image shows the username or the
home folder. Where silent, below.
- Before and after, text: for each reproduction row, the saved source and the resolved start, as the failing test output on the base
  and the passing one on the head (the tests of round 1 are written failing first).
- Before and after, picture: Chromium test (`commentInContainerInChromium.test.ts`, host planner in the loop, as today) and a screenshot of
  the preview with the highlight and both grips for the owner's case (first word of a nested admonition, of a card), a list item and a paragraph.
  Technique: Playwright Chromium page captures from the same test on base and head (cheap, deterministic, no window chrome, no home folder).
- Real Studio window, before and after: one scenario on the CR-652 pattern (`test/integration/consecutiveComments.test.ts`): select the first
  word of a nested admonition and of a card, comment, report the saved source, the highlight text and the grips; run on a detached worktree of
  the base (fails) and on the head (passes). Capture cropped to the preview frame (`clip: "preview"`), so no title bar path shows.
  Locally on Windows if the integration run works there, else the heavy CI artifacts (`gh workflow run ci.yml --ref <branch> -f heavy=true`).
- Matrix: both parts' output (the run summary), and the deliberate-unsafe-place run showing a failure with case, reader and both pages.
- GitHub: the final examples (neutral text) to GitHub's renderer, one request at a time; the response summary in the report. No token or personal text.
- Gates: `just check`, `just ci-static` stages `just preflight` runs on Windows, heavy CI green at the head.
Cannot be shown: the GitHub and Sphinx look of a marker-free page by a human (only the page comparison is shown); mystmd and other
readers' look for the accepted costs (the matrix lists them as allowed differences); the list height cost (54 to 86 px) in a published Sphinx
theme (measured in the prototype, `results-list-themes.txt`, not rerun); a real VS Code window on a locked or absent screen (CI is then the proof).
