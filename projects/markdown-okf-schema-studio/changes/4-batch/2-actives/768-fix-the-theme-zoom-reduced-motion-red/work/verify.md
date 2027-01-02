# CR-768 verification: NOT VERIFIED

Head: 084ff2623519007db70490f6e387b8f2ac9687c3
Failed: "ends without a page (failed or dropped), the event renders after all" (PR body, WORK-011 S8): see "Claim 5"
UNVERIFIED: theme-zoom green over several heavy runs at the head (one run only): see "Claim 7"
Holds: firstRender 13/13 at head, 3 fix cases fail on base behaviour, theme-zoom and layout-width green: Claims 1 to 4

Base: 7f70039b034db755f5c0a4adafff86dfccead9e3. PR #942, posted body equal to work/pr-body.md (diff: trailing newline only).
Pass: full, plus the PR body claims the prompt asked for. Own run limited to test/host/firstRender.test.ts (and a probe on it); no VS Code window, no CI dispatch.
Outputs are in verifier/evidence/.

## Claim 1: firstRender.test.ts passes at the head (VERIFIED, 084ff26)
Command: `tsc -p .` (exit 0), then `node --import ./scripts/register-myst-patches.mjs --test out/test/host/firstRender.test.js`.
Output: tests 13, pass 13, fail 0 (head-firstRender.txt).

## Claim 2: the new cases fail with the base's src (holds for the 3 fix cases, not for all 7, 084ff26 against 7f70039)
Command: `git archive 7f70039` into the ignored out/verifier-base/ (removed after), head's test file copied in, same compile and run.
- Base src unchanged: tsc exit 2 (`themeChanges` does not exist, base-tsc.txt; JS still emitted); pass 8, fail 5 (base-firstRender.txt). Two of the 5 fail only because the counter is missing.
- Base src plus only the `themeChanges` counter (so failures are behaviour): tsc exit 0; pass 10, fail 3 (base-counter-firstRender.txt), each on `2 !== 1`:
  "a watcher event of the shown file during the first render assigns one page", "a color theme change during the first render assigns one page, in the new theme", "events between the first render and its page assign one page".
- The 4 other new cases pass on base behaviour: "a first page that cannot be shown is rendered again...", "a document switch before the first page...", "a watcher event during the first render still renders a buffer that holds new text", "...a render of another document still renders the shown one". They bound the guard (the base always renders again), so this is expected, not a fault.

## Claim 3: heavy run 53222882256, the two acceptance jobs (VERIFIED, 084ff26)
Command: `gh api .../actions/jobs/<id>` and `gh api --allow-escape-sequences .../jobs/<id>/logs`. Full excerpt: heavy-run-shown.txt.
- 164817536178 acceptance (theme-zoom): success, head_sha 084ff26; "ACCEPTANCE passed: theme-zoom.acceptance"; preview-007-s2-reduced-motion done (5473 ms).
  5 SHOWN lines, all `{"requestId":1,"htmlAssignments":2,"contentPatches":0,"activePathChanges":0,"themeChanges":0}`.
- 164817536225 acceptance (layout-width): success; "ACCEPTANCE passed: layout-width.acceptance". 7 SHOWN lines, all requestId 1, htmlAssignments 2, themeChanges 0; activePathChanges is 1 on one layout-reading.md line and on the first layout-first.md line, 0 on the others.
- htmlAssignments 2 is the pending page plus one full page.
- The run was still in progress when read: no failed job so far; integration (2), the four visual and the four equality jobs not finished.

## Claim 4: what the trace says about the trigger (VERIFIED as "not shown by this run", 084ff26)
theme-zoom: neither a file event nor a theme change reached any shown preview, so its green run exercised no trigger and says nothing about the guard.
Over the 15 completed acceptance job logs of the run: 121 SHOWN lines; themeChanges 0 on all; activePathChanges 1 on 20; none has a second render for a first show (the one requestId 26 line is a patched, edited page). 
Inference only: a watcher event is a real occurrence and theme never was in this run. The counters do not say whether the event came before the first page (guard) or after it was ready (the unchanged-save skip), so the trigger stays unknown, as the PR's Known gaps says.
Past failures: jobs 164648376450 and 164747207276 logs show frames of requestId "1" and "2" of theme-page.md, with "kept: hidden" and expected requestId 2, at preview-007-s2. The signature claim holds.

## Claim 5: "If that first render ends without a page (failed or dropped), the event renders after all." (FAILED, 084ff26)
False for an event received while the first render is queued or building. `renderUnlessFirstPageComes` (src/session/features/rendering.ts) returns at `if (!showing) return;` and keeps no catch-up; only an event received during the show is replayed.
Command: verifier/probes/event-while-building.js appended to a copy of the compiled test file, `--test-name-pattern=PROBE`, at head and on the base copy. A watcher event is fired while the first render is building.
- Head, the show then fails: `renders=1 fullPages=0 pendingPage=true` (head-probe.txt): the preview stays on the pending page.
- Base, same: `renders=2 fullPages=1 pendingPage=false` (base-probe.txt).
- Build then fails: head `renders=1 lastIsError=true`, base `renders=2 lastIsError=false`.
The same sentence is in SwRS-MDOKFSTUDIO-WORK-011 S8, added by this CR: GIVEN "waiting, running, or being turned into a page", "AND when that render ends without a page, because the page cannot be built, the document is rendered again for the event". No test covers the waiting or running case of that AND.
Known gaps declares the build failure ("If the first render fails, a file event received during it no longer queues a retry"), which contradicts the Deliverables sentence.
Way out: either replay the held event also for a queued or building render whose show fails (with a test), or narrow S8 and the Deliverables sentence to an event received during the show, and declare the failed-show case in Known gaps.

## Claim 6: the other claims of the PR body (084ff26)
- Summary and diagram, "before: a second render, sent as a second full page; now: no second render": holds on the host (Claim 2). That VS Code keeps that page hidden was not run here; the past-failure frames (Claim 4) fit it.
- Changes: guard in queued, building and shown states for a file or theme event (code read, Claim 1); host test holds the first render (test file); SHOWN trace logs assignments and both counters (Claim 3).
- Impacts "No visual change": visual 1 to 4 success in PR run 53222826803 at the head.
- Blast radius: guard runs only while `session.stage` is unset (code); one commit over the base, so a revert is plain.
- Known gaps 1 and 2: code read (with a stage set the event renders at once; the dependency branch is untouched). Gap 3: probe, Claim 5. Gap 4: consistent with Claim 4.
- Requirements box: diff has PREVIEW-027 S10, WORK-011 S8, log entry, markers; PR run `static` success.
- Changelog box: one line under `## Unreleased` in the diff; it claims nothing Claim 1 does not show.
- Local gates box: Driver's logs work/gates/just-check-r2-b.txt ("check: passed") and just-unit-r2.txt (tests 10135, fail 0); CI unit at the head: job 164817535704 "check: unit passed".
- Review box: `log CR-768` 2027-01-02T00:26:45Z "r2 approved at 9f30781c8, committed as 084ff2623".

## Claim 7: the specification's proof (084ff26)
- "the 80 host tests green": VERIFIED, unit jobs success at the head (164817535704; PR run 53222826803 static-unit and static-windows-unit).
- "diagnosis in the CR folder": VERIFIED, work/debugger/diagnosis.md.
- "acceptance (theme-zoom) green over several heavy runs at the head": UNVERIFIED. `gh api .../actions/runs?head_sha=084ff26` lists one heavy run (53222882256) and the pull_request run, where acceptance is skipped. One green theme-zoom run, and the failure is intermittent.

## Wording (PR body)
Wording: Test plan: "New or changed tests (they fail on the previous code)" -> "New or changed tests (the three fix cases fail on the previous code; the four that bound the guard pass on it)"
Wording: Test plan: "- [ ] CI green" -> "- [x] CI green (pull request run 53222826803 at 084ff26)"
Wording: Changes: "The real-window tests now log" -> "The acceptance tests now log"

No screenshot or image is attached to the PR or captured. No background task started.
