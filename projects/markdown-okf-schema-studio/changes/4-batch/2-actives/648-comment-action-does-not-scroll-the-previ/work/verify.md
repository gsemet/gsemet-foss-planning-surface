# Verify CR-648 (PR #754)
Result: VERIFIED for everything this pass owns; the real-window campaign is the Foreman's.
Head: a4b55b750351be74ad07f9c0f9412f82cc3d64d1
UNVERIFIED: Evidence 3 (`just perf-campaign --document 500k|2m --journey thread` in a real window): the Foreman's serialised run, not run here; the PR's Known gaps says so.
Out of scope: Evidence 5 (preflight): forge checks green at the head (Driver note).
open: none (besides the UNVERIFIED above)

## Evidence 1: new session test passes at head, fails on base (judged a4b55b7)
- `npx tsc -p .` then `node scripts/node-test.mjs unit out/test/session/commentScrollGuard.requirements.test.js`: 2 tests, pass 2, fail 0.
- Base: detached worktree of origin/main (9fd595f5, which is the branch's merge base), plus the two test files copied in, `tsc`, same command: 1 pass (the no-write test), 1 fail: `reply in the document: no sourceScroll during the write  2 !== 0`. The failure is the guard's absence. The base worktree was removed afterwards; the CR worktree was not edited.
- Source reading: `documentComments.ts` `editDocument` sets `ownEditUntil = Infinity` just before `applyWrittenEdits`, and `Date.now() + OWN_EDIT_ECHO_MS` in the `finally` before `release?.()`; early returns precede it (test 2 shows `ownEditUntil` stays undefined on a refusal). The test sets no `ownEditUntil` on the guarded path; it covers reply, resolve and the comments-file move.

## Evidence 2: requirements (judged a4b55b7)
- `okfreq validate --check-links --project-root .`: exit 0 (warnings only on GFM-019, MDEXT-002, MYST-001, PREVIEW-056, REVIEW-046: not touched by this CR, none on REVIEW-048).
- `okfreq trace --json .`: REVIEW-048 implemented by `src/session/features/documentComments.ts`; test marker `REVIEW-048#S6` at `test/session/commentScrollGuard.requirements.test.ts` line 65.
- `just requirements-update`: "0 indexes updated, 0 requirement OKF projections updated"; `git status --short` empty afterwards.
- Q1 option (b) as decided: scenario S6 added to REVIEW-048, dated entry in `requirements/tiers/log.md` (2026-12-19).

## 3B and 4B (judged a4b55b7, by reading and `node scripts/node-test.mjs unit out/test/build/perfCampaign.test.js`: 14 pass, 0 fail)
- `thread()` sends a first reply reported as "first action (move)" (`firstActions`, report key `firstAction`) and a second as "reply"; the thread is chosen by id once per round (`threadChoice`, then `threadTarget({ id })`), the `commentOnce` fallback stays; log `thread round <i>: <id>`.
- `METRICS` in `perfCampaignReport.ts` gains `firstAction` ("thread first action (move into the document) to the reply shown", 500 ms, thresholds unchanged); the unit test expects five thread figures with count 6 each.
- 4B: `report.open.firstContentSource = { paint, probeRead }`; the figure's computation is unchanged. Small, in scope.
- CHANGELOG: one `fix:` line under Unreleased naming CR-648 and PR #754.

## PR description (read from the forge, head a4b55b7, draft)
Claims match the diff (guard, journey, 4B, S6, test); Known gaps states the real-window run is not done and the 2 MB move and Delete stay over the limit; no internal reference outside the bodies' allowed places, boxes for Review and CI left unchecked, no image. No `NOT VERIFIED` item.
Wording: none.

## Background tasks
None started.
