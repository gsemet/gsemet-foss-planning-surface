# Commenting on a 2 MB document: faster compose box and Save

Source: `intake/request.md` (three findings of the campaign of 2026-12-19, commit `77a1f1ea`) and
`02-answers.md`. Code read at `main` `66d7ea18`. A part marked (Q1), (Q2)... depends on the question
of that number at the end: it is written as recommended there and is not decided yet.

## Goal

On a large document that already holds many review threads, a reviewer who presses Comment waits for
the box, and waits again after Save for the highlight. Both waits must get shorter, with the cause of
each measured before it is fixed, and the result measured by the same campaign on an idle machine.

## What is left of the request

The request was filed before CR-648 (PR #754) and CR-649 (PR #755) were merged. Both are in 1.18.0.
The campaign of 2026-12-20 (`docs/performance/2026-12-20-performance-analysis.md`, commit `fd0a341a`)
measured the product with them. No later commit up to `66d7ea18` is a performance change.

| Finding of the request | State on 2026-12-20 | In this CR |
| --- | --- | --- |
| 1. `thread` journey not measured, "Resolve button outside the viewport" | Fixed by CR-648. The cause was a product bug: the preview followed the text editor's scroll after a comment action. The journey is measured in 15 of 15 launches | No code. Must stay measured |
| 2. Save reloads the page 2 or 3 times | Fixed by CR-649: 0 full page assignments, `threadChangeFallbacks` 0 on every document | No code for the reload. Must stay at 0 |
| 2. Save slow with threads | Still over: 2 MB mix, median 1739.5 ms, p95 2400 ms (was 2950 / 3682), limit 500 ms | Cause, then fix |
| 3. Compose box slow | Still over: 2 MB mix, median 227.2 ms, p95 284.5 ms (was 487 / 618), limit 100 ms | Fix, cause known |
| 3. First readable content p95 on 2 MB | Median 862.5 ms (limit 2000), p95 2441.6 ms, the largest of 9 samples. The report proposes no change and a watch on the next run | Out (Q4) |

The same campaign also found slow actions on existing threads, which the request does not name (Q1).

## What changes

### 1. Causes first: profiles on `main`, before any fix

No CPU profile exists for the code as it is after CR-648 and CR-649. On the base commit, clean tree,
idle machine:

`just perf-campaign --document 2m,500k --journey comment,thread --launches 3 --profile`

This gives the "before" figures and, for each journey over a limit, one more launch with the hottest
functions of the page and of the extension host (`report.json`, `profiles`). From it, the time of one
Save is split into three parts, each with its hottest functions:

- the host before it posts `previewThreadChange`: the plan of the new thread (`planNewThread`,
  `src/core/comments/inFilePlacement.ts`, called from `src/session/features/comments.ts`), the write
  of the document, and `threadsFor`;
- the page's apply: `applyThreadChange` (`src/page/features/threadChange.ts`) and the plan of the
  highlights (`src/page/modules/commentPlanMemory.ts`, `commentPlan.ts`, `commentPlacements.ts`);
- the remainder, up to the highlight.

The profile names functions, not these limits: where it cannot split them, temporary timing marks are
used and removed before the commit. The split goes in the PR body.

Leads from CR-649's design, measured before its fixes, to confirm or reject and not to assume: the host
took 0.7 to 1.5 s before the post; `planNewThread` alone took 389 to 1207 ms in Node; the page's work
grew with each Save of a session; a Save that adds lines plans again every thread below it, because
`signatureOf` in `commentPlanMemory.ts` includes the anchor lines.

### 2. Compose box: read the selection without numbering the document

Cause, confirmed in the code: opening the box calls `selectionOf` (`src/page/modules/commentCompose.ts`),
then `selectionBetween` (`src/page/modules/selectionBetween.ts`), which builds a `RawCopyTree`
(`src/core/mapping/rawCopyTree.ts`). Its constructor visits every node of the document, although only
the two ends of the selection are needed.

- `selectionBetween` reads the two ends from what surrounds them (their ancestors, the text of the
  mapped element that holds each, and their neighbours when an end is not in a text). It no longer
  visits the whole document for a selection inside mapped text.
- What the page sends does not change: same lines, text and offsets, and the same fallback to whole
  blocks when an end cannot be read (SwRS-MDOKFSTUDIO-REVIEW-014, S1 to S7).
- `selectionBetween` also serves the drag of a thread's edges (`src/page/modules/textRetarget.ts`),
  whose result must not change either.
- The raw copy (`src/page/features/rawCopy.ts`, SwRS-MDOKFSTUDIO-EDIT-059) uses the same class. What it
  puts on the clipboard does not change.
- The box is not shown before the selection is read: that would only move the wait to the first
  keystroke, and a render in between could lose the selection.
- The comment above `selectionOf` ("it numbers the nodes of the content") is corrected.

Tests:

- equality: for selections in paragraphs, lists, tables, admonitions, inline code and math, beside
  chrome, after a triple click and at both ends of the document, the new reading gives the same result
  as the numbering;
- cost: the number of nodes read for a selection in one paragraph does not grow with the number of
  other blocks. This test fails on the code before the change. It sits beside
  `test/core/mapping/rawCopyTreeCost.test.ts` or `test/page/modules/commentCompose.test.ts`.

### 3. Save: fix what the profile shows

The fix addresses the largest parts found in step 1 (Q2 for how far it goes). Whatever it is:

- the page after a Save equals the page a render gives (SwRS-MDOKFSTUDIO-REVIEW-076, S4), and the
  cases that render today still render (S5);
- the 30-second wait for the page's answer and the fallback stay as they are (S6, S13);
- the new thread is written at the same place in the document, with the same refusals;
- each fix has a test that counts the work saved (nodes, queries or threads planned again) and fails on
  the code before it. No test asserts a time in milliseconds.

### 4. Actions on existing threads (Q1)

With 400 threads on 2 MB, the first action on a thread of a comments file, which moves it into the
document (SwRS-MDOKFSTUDIO-REVIEW-049), takes 2174.7 ms (p95 2581), Reply 546.9 ms (p95 592.5) and
Delete 941.4 ms (p95 1140.4), for a limit of 500 ms. Resolve (296.5) and Reopen (95.8) are under it.
These actions use the same `planNewThread` and `applyThreadChange` paths as Save, at least in part.

- The `thread` profile of step 1 says how much of each action is work shared with Save.
- What is shared is fixed by part 3. A cause that is not shared is reported in the PR body with a
  proposed change, and not fixed here.

### 5. Requirements and changelog

- The behaviour does not change, so no SwRS text changes. The `@implements_req` and `@tests_req` markers
  follow the code and tests; `just requirements-update` runs, with a dated entry in
  `requirements/tiers/log.md` if the change is substantive. If a fix turns out to need another
  behaviour, the work stops and the question goes to the Chief of Staff.
- `CHANGELOG.md`, under `## Unreleased`: one `perf:` line with the medians before and after of the
  compose box and Save, on 2 MB and 500 kB, taken from the campaign.

## Decisions (from `02-answers.md`)

- Short name: `perf-findings-after-campaign-2026-12-19`.
- Destination: the running batch, batch-16.
- The owner said "lance juste les CR de perf ou optim" on 2026-12-21: the intent is the owner's own
  words, with no grill. The answers settle nothing else; every other choice is a question below.

From the request: the cause comes first, then the fix, measured again by the same campaign on an idle
machine.

## Out of scope

- The scroll guard of CR-648 and the wait and reload fixes of CR-649, already delivered.
- Opening time, first readable content included (Q4).
- The other figures over their limit on 2 MB (edit-mode toggle and leave, block open, keystroke in the
  source editor) and the 500 kB `type` and `live` figures to measure again (finding F of 2026-12-20).
- The campaign itself: its length, cases, limits and load wait belong to
  `perf-campaign-45-minutes-stable-kpis`. No limit of `METRICS` or `PERF_KPIS` changes.

## Evidence

1. The cost tests of parts 2 and 3 fail on the base source and pass at the head, with both outputs
   shown. The equality tests of part 2 pass at the head.
2. The existing tests of REVIEW-014, REVIEW-049, REVIEW-076 and EDIT-059 pass with their assertions
   unchanged, the Chromium ones included (`threadChangeInChromium`, `threadCreateInChromium`,
   `commentInContainerInChromium`).
3. The profile and the split of Save on the base commit (part 1) are in the PR body.
4. The campaign, at the pushed head with a clean tree, on the machine that made the "before" run, idle,
   with no other local test running:
   `just perf-campaign --document 2m,500k --journey comment,thread --launches 3`.
   The PR body gives both `summary.md` side by side, median and p95, with the machine load at each
   launch. A launch that started above the 20 % load limit is named as such.
   - Must hold, or the CR fails: every launch of both journeys is measured; `comment` has 0 full page
     assignments and 0 `threadChangeFallbacks`; the medians of the compose box and of Save on 2 MB are
     more than 10 % lower than before; no other median of the two journeys is more than 10 % higher.
   - Reported as measured: each figure against its limit (Q2 says whether missing one fails the CR).
5. `just check`, then `just preflight` pass (on Windows, its static and security stages). CI is green on
   the PR, visual jobs included, and the `perf` job is green on a run of the branch with `heavy=true`.

## Questions for the Chief of Staff

1. **Actions on existing threads.** Finding E of 2026-12-20 (first action 2.2 s, Reply, Delete) is newer
   than the request and has no CR in what I read. (a) Profile it here and fix only what it shares with
   Save; (b) fix it fully here; (c) leave it to its own CR.
   Recommendation: (a). It is the same code and the same campaign run.
2. **Target.** Must the CR reach the limits on 2 MB (box 100 ms, Save 500 ms)? The box may, but nobody
   has measured it. Save needs to be 3.5 times faster and its cause is not known.
   (a) Lower both by more than 10 %, report what remains and file it as a finding; (b) the limits are
   required; (c) the limit is required for the box only.
   Recommendation: (a).
3. **One CR or two.** The request allows "a study or a debugger" for the cause. (a) One CR: profile, then
   fix; (b) a study for Save first, and this CR keeps only the compose box.
   Recommendation: (a), with a stop and a question to you if the profile points to a change outside the
   files named in parts 1 to 3.
4. **First readable content on 2 MB.** The p95 is over 2000 ms on one sample of nine; the median is well
   under. Is watching it on the next campaign enough, as the report proposes?
   Recommendation: yes, no change here.
5. **Order with `perf-campaign-45-minutes-stable-kpis`.** Its request says its grill "merges or closes"
   this item, and it may change the campaign that this CR uses before and after. Keep both, and which
   first? Recommendation: keep both, this one first; if the other lands in between, both runs here use
   the same version of the campaign. The two must never measure at the same time.
