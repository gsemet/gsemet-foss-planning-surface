# CR-768 verification: VERIFIED

Head: 0533429f4d41119fbd6d6665e56eda8add3eed57
Failed: none (the earlier Claim 5 failure is fixed)
UNVERIFIED: theme-zoom green over several heavy runs at the head (runs not finished, the Driver judges them): see "Claim 7"
Holds: firstRender 22/22 at head, the probe renders again, 7 of the 9 new tests fail on 084ff26, changed PR body claims: Claims 1, 2, 5, 6

Base: 7f70039b034db755f5c0a4adafff86dfccead9e3. PR #942 (draft), posted body equal to work/pr-body.md (diff: trailing newline only).
Pass: delta, 084ff26..0533429. Own runs limited to test/host/firstRender.test.ts and a probe on it; no VS Code window, no CI dispatch.
Outputs are in verifier/evidence/ (delta-*), home paths replaced by <home>.

## Claim 1: firstRender.test.ts passes at the head (VERIFIED, 0533429)
Command: `tsc -p .` (exit 0), then `node --import ./scripts/register-myst-patches.mjs --test out/test/host/firstRender.test.js`.
Output: tests 22, pass 22, fail 0 (delta-head-firstRender.txt).

## Claim 2: the new tests fail without the fix (VERIFIED, 0533429)
Command: `git archive <sha>` into the ignored out/verifier-base/ (removed after), head's test file copied in, same compile and run.
- Src of 084ff26 (without the round's fix), tsc exit 0: pass 15, fail 7 (delta-prev-firstRender.txt). Failing: the four "events while the first render is debouncing/building render again once when its build/show fails", "...a newer one supersedes...", "...source was deleted...", "...a newer render waits to be shown...". Assertions: `1 !== 2`, `3 !== 2`, "one more render for the events", /source was deleted/ not matched.
- The 2 new tests that pass on 084ff26 ("a document the preview left", "a preview that was closed") bound the replay.
- Src of 7f70039 as is: tsc exit 2 (`themeChanges` missing), pass 8, fail 14 (delta-base-firstRender.txt).
- Src of 7f70039 plus only the `themeChanges` counter, tsc exit 0: pass 16, fail 6 (delta-base-counter-firstRender.txt): the three one-page cases (`2 !== 1`), the two "debouncing" cases (timed out waiting for the first render) and "a newer one supersedes" (`1 !== 2`).

## Claim 3: heavy run 53222882256, the two acceptance jobs (VERIFIED, 084ff26)
carried from 084ff26: the delta does not touch the trace; the claim is about that run. theme-zoom and layout-width success (heavy-run-shown.txt).

## Claim 4: what that run says about the trigger (VERIFIED as "not shown by this run", 084ff26)
carried from 084ff26: same reason. The PR's Known gaps still says the trigger is unverified.

## Claim 5: "If that first render fails, or its page cannot be shown, the event is kept and renders after all." (VERIFIED, 0533429)
Command: verifier/probes/event-while-building.js appended to a copy of the compiled test file, `--test-name-pattern=PROBE` (a file event while the first render is building).
- Show then fails: `renders=2 fullPages=1 pendingPage=false` (delta-head-probe.txt); at 084ff26 it was `renders=1 fullPages=0 pendingPage=true`.
- Build then fails: `renders=2 lastIsError=false`; at 084ff26 `renders=1 lastIsError=true`.
- Queued and building, build and show: the four tests of Claim 2, pass at head. An event during the show: "a first page that cannot be shown is rendered again...", pass.
- SwRS WORK-011 S8 now says "while that one is on its way", "built or shown", "no newer render", and none after a switch, lost source or close: each has a test of Claim 1. PREVIEW-027 S10 points to it.
- Limit, code read only: a show that throws after `preview.stage = result.stage` (at the webview assignment) keeps the held event unrun. No path for that on a live panel was found; not run.

## Claim 6: the PR body (0533429)
- The build-failure Known gap is removed: true (Claim 5).
- Deliverables diagram and sentence, Changes bullet 1: code read of rendering.ts `renderUnlessFirstPageComes`/`runHeldRender`, and Claims 1 and 5.
- Changes: "The acceptance tests now log": testHooks counter and trace unchanged in the delta; carried from 084ff26.
- Test plan, tests box: holds as in Claim 2 for the one-page cases and the bounds that pass on base; see Wording for the queued ones.
- Requirements box: delta has WORK-011 S8, PREVIEW-027 S10, log entry, markers; work/gates/just-check-r3.txt "requirements-lint passed"; coder/r3.md records `just requirements-update`.
- Changelog box: one line under `## Unreleased`; its new parenthesis is Claim 5.
- Local gates box: work/gates/just-check-r3.txt "unit passed", "check: passed"; out/reports/check/unit.log of that run (02:20 local): tests 10144, pass 10004, fail 0, skipped 139, todo 1.
- Review box: `log CR-768` "r3 approved at 084ff2623, committed as 0533429f4" and "move 084ff26..0533429 (commit) inspector approved at 0533429f4d41...".
- "CI green" unchecked: PR run 53229005539, headSha 0533429, success; three heavy runs still running.
- Summary, Impacts, Blast radius, other Known gaps: carried from 084ff26: the delta holds an event only before the first page, as before. Visual 1 to 4 pass in run 53229005539.

## Claim 7: the specification's proof (0533429)
- "the 80 host tests green": VERIFIED, `gh pr checks 942` at the head: static-unit (job 164837348481, "check: unit passed") and static-windows-unit pass.
- "diagnosis in the CR folder": VERIFIED, carried from 084ff26: work/debugger/diagnosis.md unchanged.
- "acceptance (theme-zoom) green over several heavy runs at the head": UNVERIFIED. Heavy runs 53229054880, 53230078961 and 53230081693 were reported running; not read, the Driver judges them.

## Wording (PR body)
Wording: Test plan: "those that bound the guard pass on it" -> "most of those that bound the guard pass on it (the queued-render cases do not)"
Wording: Test plan: "- [x] Local gates: `just check` pass (10144 unit tests, 0 failed)" -> "- [x] Local gates: `just check` pass (10144 unit tests, 0 failed), before the commit 0533429f4"
Wording: Test plan: "- [ ] CI green" -> "- [x] CI green (pull request run 53229005539 at 0533429f4)"

No screenshot or image is attached to the PR or captured. No background task started.
