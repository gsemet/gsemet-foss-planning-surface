# CR-617 verification

Head: 8587488d05a4843df662fd3a1ae389ba8c42ee27

Logs: `work/verifier/` (head-unit.txt, base-red.txt, head-chromium.txt, defect-red.txt, req-lint.txt).

## Claims

1. No render, at 8587488. `node scripts/node-test.mjs unit out/test/session/threadChangeSession.test.js out/test/core/comments/placementCheckCost.test.js out/test/core/comments/threadChangeDiagnostics.test.js out/test/core/protocol/hostToPage.test.js`: pass 68, fail 0, todo 1 (head-unit.txt). The 37 `CR 617:` cases pass: the five actions, move and retarget, with and without a conf.py with extensions, plain and with a diagnostic above and below, each "renders the document 0 times"; Problems panel case; diagnostic inside written lines still renders. PROVEN.
2. Red on the base. Detached worktree of origin/main (230f888f), plus the head's threadChangeSession.test.ts and commentHarness.ts only: `node scripts/node-test.mjs unit out/test/session/threadChangeSession.test.js` -> fail 18, pass 29 (base-red.txt). Red: create and move under conf.py with extensions (0 render case), all 12 "diagnostic above and below" cases, Problems panel case, shiftedDiagnostics case, two new context cases. Green on the base (already in place, as the spec says): reply, resolve, reopen, delete, retarget under extensions, and all seven no-conf.py plain cases. Matches the spec section 6. The throwaway worktree is removed. PROVEN (also consistent with scratch/red-counter-r1.txt, r3.txt).
3. Same page as a full render, at 8587488. `node scripts/node-test.mjs breakout out/test/page/threadCreateInChromium.test.js out/test/page/threadChangeInChromium.test.js`: pass 35, fail 0 (head-chromium.txt), including create/move/code target under conf.py with extensions and the status region with a diagnostic above and below (reply, resolve, delete, edit mode off/on). PROVEN.
4. Deliberate defect (not committed, reverted with `git checkout`, `git status` clean): `text: moved ?? text` -> `text: text` in src/page/features/threadChange.ts; threadChangeInChromium: fail 4, pass 22, the four "a reply/delete with a diagnostic above and below ... status region equals a full load" cases red (defect-red.txt). PROVEN.
5. Requirements: `just requirements-lint` exit 0 (req-lint.txt). REVIEW-076 (S8, S9, text, known issues, methods), REVIEW-046, MYST-018, MYST-019 read against the diff: coherent with the code (placementContext.ts, threadChangeDiagnostics.ts, DiagnosticsController.republish). Log entry in requirements/tiers/log.md present. PROVEN.
6. Nothing else moved: `git diff origin/main...HEAD -- test/shared/perfKpi.ts` is empty (no PERF_KPIS change). Largest changed files: inFilePlacement.ts 636, comments.ts 772 (limit 800 src), threadChangeSession.test.ts 640 (limit 1500 test). PR run 49819690665 at 8587488d: success, `gh pr checks 716` all pass or skipping. Heavy run 49819778422 at 8587488d: success (integration 1 to 3, acceptance, perf, stress, visual, embed green); integration (1) rerun of a comment-write flaky, no cause in the diff (work/debugger/diagnosis.md, carried from the Driver's note, not re-run by me). The Driver's note "before first push at 8587488: just check: pass" is cited, not re-run. PROVEN.
7. Gate: the handoff shows the long gate unchecked and "no long gate passed at 8587488"; no long gate is named in chantier.yaml: not run by me.

## UNVERIFIED (named, not failed)

- Campaign figures (`just perf-campaign`, owner's machine): no baseline or after report; the stop rule, the 500 ms / 2853 ms targets and the CHANGELOG figures are not proven. The CHANGELOG line carries `TODO-FIGURES: <before> ms to <after> ms`.
- 250 vs 1,000 block cost test: `todo` in head-unit.txt (chunk stability not on main).
- Five actions in editEqualityCorpus (not a text edit).
- Web host cell for conf.py: src/host-web and src/host-memory read no conf.py (grep for conf.py / confLocator / enabledMystExtensions finds nothing there). The spec's web host equality cells (no conf.py, diagnostic below) have no test in this diff either.

## PR description (as posted, title "perf: save a comment without rendering under a conf.py or a diagnostic")

Renders, matches the diff (mystRenderContext.ts, placementContext.ts, threadChangeDiagnostics.ts, movedDiagnostics, republish). Fault: the Known gaps leave out the web host gap (no host-web equality test for the comment actions, host reads no conf.py), which the spec section 7 says the report must state. That is a gap left out.

Wording: Known gaps: (missing) -> "- **UNVERIFIED:** the web host has no equality test for these actions, and its host reads no `conf.py`; the web host cells of the hosts table are not proven."
Wording: Test plan: "- [ ] New or changed tests (they fail on the previous code) ..." -> "- [x] ..." (proof recorded, claims 1 to 4, at 8587488)
Wording: Test plan: "- [ ] Requirements: ..." -> "- [x] ..." (claim 5)
Wording: Test plan: "- [ ] CI green" -> "- [x] CI green" (claim 6)
Wording: CHANGELOG.md line: "(CR-617)" -> "" (internal reference); "TODO-FIGURES: <before> ms to <after> ms (just perf-campaign, 2 MB Save)" is a placeholder to fill before merge; the line names only the conf.py case and omits the diagnostic case it delivers -> add "or a diagnostic below the changed line".

NOT VERIFIED: the PR description leaves a gap out (web host), per the rules.
