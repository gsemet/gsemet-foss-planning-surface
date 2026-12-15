# Verify CR-613 (PR #709, draft), second pass

Head: d1e5b1311aaff7509dc9afa22492b372b2e7e188

Judged at d1e5b13 (worktree HEAD = PR head `gh pr view 709`, clean tree, contains origin/main). `npm run compile` exit 0. Tests run one file at a time: `node --import ./scripts/register-myst-patches.mjs --test out/test/<file>.test.js`. First pass kept in `work/scratch/verify-pass1-8f988a7.md`.

## Claims (all at d1e5b13 unless carried)

1. Incremental = full sanitization: PASS at d1e5b13. Corpus 27/27, Attacks 33/33, Key 26/26, 0 fail, 0 skipped.
2. Corpus test can fail: carried from 8f988a7: mutation logs `work/scratch/mutation2-*.log` (Corpus 0/27, Attacks 3/33, Key 17/26 under `blocks: 0`); `git diff 8f988a7 d1e5b13` does not touch `src/core/security/incrementalSanitize.ts` (delta fix is page side: contentMorph).
3. Security scan: PASS by the forge: `gh pr checks 709` at d1e5b13: `security` pass (run 49616345829); heavy run 49616332705 `security:success`.
4. Chunked = full render: `chunkedRenderEqualsWhole` 17/17. 4a. `fastMystToHtml` 1/1, `attributeShift` 4/4. 4b. `oldVsNewSanitizer.cjs` (with the myst-patch loader): "old sanitizer (abe058dd) vs new full sanitizer: 72/72 byte-identical (page html and diagnostics)". PASS.
5. Delta = full patch, refusal recovers: PASS. `contentPatchDeltaInChromium` 7/7 (insertion, deletion, replacement, last third, end section, "rebuilds only the changed blocks of its chunk and keeps the other ones in place", refused delta keeps content); `host/contentPatchDelta` 1/1; `hostToPage` 16/16; `linkEnrichment` 10/10.
6. Each defect fixed with a test red on the previous head: carried from 8f988a7 (red logs `work/scratch/base/out_*.log`, coder's, authorised). New test of the delta fix: `contentMorph` 15/15 incl. "applyDelta keeps the unchanged elements of the changed chunk and rebuilds only the changed one", "the insertion bars of kept blocks stay with them" (red-on-previous not re-run; the 2086-vs-44 perf figures below show the defect and its fix).
7. No feature lost in real VS Code: PASS by forge. Heavy run 49616332705, headSha d1e5b1311aaff7509dc9afa22492b372b2e7e188, conclusion success: integration (1)(2)(3), acceptance (trust-security) success (the only acceptance group, matrix `group: [trust-security]`).
8. Flakes: `stress (1)`, `stress (2)` success in the same run.
9. Visual: `visual`, `visual-2`, `visual-3`, `visual-4` success in the run and on the PR run 49616345829.
10. Perf, (a) the delta fix, PASS. Log `work/scratch/ci-49616332705.log`: "comment-selection: median 17.6 ms ... (met) [42 samples]", "comment-create: median 191 ms, maximum 1170 ms, ratio 0.16 (met) [27 samples]", "perf KPI: all 2 KPIs within their maximums". Base `ci-49086722846.log`: 17.55 and 310.3 ms. `commentCreateRestyledElements` samples 44 / 36 / 36 (median 36) vs base 62 / 57 / 58 (median 58); at 8f988a7 it was 2086. The +20 % regression is gone (191 < 310.3). Note: the body says "44", which is the first sample, not the median (36), against base 58 the median: see Wording.
11. Large-document speed and memory: UNVERIFIED, campaign not run (slot withdrawn). Body Known gaps carries "**UNVERIFIED:** ... the large-document campaign ... has not run; the speed and memory claims are unmeasured until it does". Changelog line carries no figure. Marked: OK.
12. Project gates: PASS by forge `gh pr checks 709` at d1e5b13: checks, embed, report, security, static, static-windows, viewer-graph, visual*, visual-scope pass; integration/acceptance/perf/stress skipped on the PR run, success in heavy run 49616332705. Driver note: "r2/r3 approved at 8f988a7, committed as d1e5b131; before push: just check pass (coder, identical tree), lint pass" and `work/coder/r2.md` "all 17 steps passed" (before first push, cited, not mine). `just requirements-lint` run at d1e5b13: "use case diagrams: 100 StRS checked, all parse". No long gate in the project (handoff: none passed at d1e5b13, not mine).
13. Requirements: PASS. lint as above; markers unchanged by the delta fix (LIFE-069 `@tests_req S12` in the Chromium and host tests).

## PR description (`gh pr view 709` body vs work/pr-body.md: identical except a trailing blank line)

(a) Perf comparison reported: yes, Impacts, "Performance gate, heavy run at `d1e5b13`": 191 vs 310.3, 17.6 vs 17.55, 44 vs 58, and the earlier 2086 / 364.9 at 8f988a7 (364.9 matches my pass-1 median). The 2086 and 364.9 are disclosed with their cause. No stale "heavy CI has not run" line: Known gaps bullet now says the heavy CI is read in the Test plan.
(b) SHA marks: every mark is `d1e5b13` or `8f988a7`; `d1e5b13` = pushed head, CI run headSha, review "approved at d1e5b13": log shows "approved at 8f988a7, committed as d1e5b131" (recorded, covered by "committed as"). "Local gates at d1e5b13: just check (17 steps), just security-scan": `just check` per Driver note and r2.md; security-scan has no local run in round 2, covered by the forge `security` job (which runs `just security-scan`) at d1e5b13. "Verified at" is unchecked, right until this verdict.
(c) Claim 11 marked UNVERIFIED in Known gaps: yes.
Fits the diff (delta fix, contentMorph, tests listed under Deliverables and Changes). Decisions: no invented decision; no `issue:` ticket needed. Renders: sections, mermaid fence, table, bullets.

Wording: Impacts: "elements restyled at comment creation 44 (base 58)" -> "elements restyled at comment creation 36 (median of 44, 36, 36; base 58)"
Wording: Changes: "`src/core/preview/contentPatchDelta.ts`, `src/session/features/frontmatter.ts` (host record of the properties table), `src/page/modules/diagramQueue.ts`." -> add "`src/page/modules/contentMorph.ts` (keyed morph of a delta)" (the Delta fix bullet names it only by effect)
Wording: Test plan: "- [x] Local gates at `d1e5b13`: `just check` (17 steps), `just security-scan`" -> "- [x] Local gates at `d1e5b13`: `just check` (17 steps); `security` job of CI for the scan"

## Background tasks
None started.

VERIFIED
