# Verify CR-613 (PR #709, draft)

Head: 8f988a7ecf12b13af825a74b4106c176e58ead51

Judged at 8f988a7 (worktree HEAD = pushed head; `git diff 1daad9f8 HEAD` is the CHANGELOG line only). Compiled with `npm run compile` (exit 0). Tests run one file at a time with `node --import ./scripts/register-myst-patches.mjs --test out/test/<file>.test.js`.

## Claims

1. Incremental = full sanitization, incremental path taken: PASS at 8f988a7.
   `incrementalSanitizeCorpus` 27/27, `incrementalSanitizeAttacks` 33/33, `incrementalSanitizeKey` 26/26 (policy, nonce, navigation covered), 0 fail, 0 skipped.
2. Corpus test can fail: PASS. `evidence/mutation2-*.log`: Corpus 0/27 pass, Attacks 3/33 pass, Key 17/26 pass (defect `blocks: 0`). Committed tree: `src/core/security/incrementalSanitize.ts:93` is `shiftAttributes(html, { lines: lineDelta, blocks: blockOffset })`, `git status` clean, no mutation. (chunkedRenderEqualsWhole stays green under that mutation, as the coder said: it renders cold; the sanitizer suites carry the claim.)
3. Security scan: PASS. `gh pr checks 709` at 8f988a7: `security` pass (run 49601459258), and heavy run 49601467846 `security` success.
4. Chunked = full render incl. `data-line="5"` case: PASS. `chunkedRenderEqualsWhole` 17/17.
4a. New writer = stock writer: PASS. `fastMystToHtml` 1/1 (+ `attributeShift` 4/4).
4b. Full sanitizer = sanitizer of `main`: PASS. `work/scratch/oldVsNewSanitizer.cjs` reads `git show abe058dd:src/core/security/html-sanitizer.ts`, transpiles it and loads it as the old sanitizer. I re-ran it at 8f988a7: `old sanitizer (abe058dd) vs new full sanitizer: 72/72 byte-identical (page html and diagnostics)`. Matches `evidence/4b-sanitizer-main-vs-head.txt`.
5. Delta = full patch, refused delta recovers: PASS. `contentPatchDeltaInChromium` 6/6 (insertion, deletion, replacement, last third, end section; refused delta keeps content and posts `previewContentPatchFailed`); `host/contentPatchDelta` 1/1 follows the refusal to the host loading the whole new content; `hostToPage` 16/16 (malformed delta); `linkEnrichment` 10/10.
6. Each defect fixed with a test red on ad9405e4: PASS (coder's red logs, authorised by the brief; not re-run on a detached base, the logs were read). `work/scratch/base/out_*.log`: attributeShift red (module absent), chunkedRenderEqualsWhole 6 of 17 red, fastMystToHtml red (`data-footnote-ref=""` vs bare), incrementalSanitizeKey 20 of 26 red (navigation on hit, look-alike text, depth, 17 unbalanced shapes), linkEnrichment red ("the record holds the table the page now shows"), PlantUML old test red (race). Honest non-red guards named in r1.md: Corpus, Attacks, contentPatchDelta, hostToPage, diagramQueue (green on base).
7. No feature lost in real VS Code: PASS on the forge. Heavy run 49601467846 at 8f988a7ecf12: integration (1), (2), (3) success; `acceptance (trust-security)` success. Only one acceptance group ran: the matrix of `.github/workflows/ci.yml` line 622 is `group: [trust-security]`, commented "Every group with an acceptance file", so it is every acceptance group the repository has. Fits the spec.
8. Flakes: PASS. `stress (1)` and `stress (2)` success in the same run.
9. Visual: PASS. `visual`, `visual-2`, `visual-3`, `visual-4` success (also on the PR run 49601459258). No reference image in the diff (not listed among changed files).
10. Perf gate: PASS for the maximums, with a regression the body does not report. `perf` success, "perf KPI: all 2 KPIs within their maximums". Medians of the three samples (`work/scratch/ci-49601467846.log` vs `ci-49086722846.log`):
    - comment-selection (selectionRelease): head 17.2 / 16.1 / 16.85 (median 16.85), main 17.2 / 17.75 / 17.55 (median 17.55): no regression.
    - comment-create: head 397.8 / 338.9 / 364.9 (median 364.9), main 303.9 / 318.4 / 303.2 (median 303.9): +20 %. Every head sample is above every main sample (338.9 > 318.4), so this is not within the run-to-run spread of the three main samples. Within the 30 % the Driver proposed; the Driver's note quotes 357 / 310.3, which I cannot reproduce from the logs.
    - Also in the same logs, unmentioned anywhere: `commentCreateRestyledElements` 2086 on every head sample vs 58 on every main sample; drag/release longest tasks about 3.2-5.1 ms vs about 2.0-2.6 ms; `reanchorThreads` 2.03 / 10.6 vs 1.74 / 8.44.
11. Large-document speed and memory: UNVERIFIED, campaign not run (slot withdrawn). Changelog line at 8f988a7: "large Markdown documents render, sanitize and patch faster on edits with lower memory usage ... (CR-613 pr-706, PR #709)", no figure, no "over 90%". Body marks it UNVERIFIED. Spec accepts this, the merge request must say so: it does. (Remark: the line still states "faster ... lower memory" qualitatively, the spec only forbids a speed or memory *claim*; the owner may want it softened. Not a fault by the spec's letter, which forbids "figures".)
12. Project gates: PASS by the forge: `gh pr checks 709` at 8f988a7: static, static-windows, security, embed, viewer-graph, visual*, report, checks pass; integration/acceptance/perf/stress skipped on the PR run, green in the heavy run. Local `just check` pass reported by the Driver at 1daad9f (identical tree for the code; log `work/check-ad9405e4.log`, `work/coder/r1-gates.log`). `$CHANTIER handoff`: no long gate passed at 8f988a7 (ship note: "no long gate passed at 8f988a7"); the project has no long gate in `chantier.yaml`, so not mine to run.
13. Requirements: PASS. `just requirements-lint` exit 0 at 8f988a7 ("use case diagrams: 100 StRS checked, all parse"). Markers: TRUST-104 in `attributeShift.ts`, `fragmentDepth.ts`, `incrementalSanitize.ts` (src) and the three sanitizer suites, `attributeShift`, `chunkedRenderEqualsWhole`; LIFE-069 in `contentPatchDelta.ts`, `contentPatch.ts`, `contentMorph.ts`, `rendering.ts`, `page/features/contentPatch.ts`, with `@tests_req LIFE-069#S12` in the host and Chromium delta tests; DIAG-009 in `diagramQueue.ts`, `mermaidPreview.ts`, `mermaidCache.ts` and `diagramQueue.test.ts`. No requirement set to approved (log.md entry says so).

## Review box
Body says "Review: approved at `1daad9f`" checked. `$CHANTIER log CR-613`: "r1 approved at ad9405e4 (+LIFE-069 S1 wording from r1b), committed as 1daad9f8" at 17:21:07Z. Recorded. OK.

## PR description (as posted, compared with pr-body.md: identical except trailing blank line)
Renders (sections, mermaid fenced, tables). Fits the diff (66 files; fixes, tests, requirements, changelog). Faults:
- STALE: Known gaps, second bullet "**UNVERIFIED:** the heavy CI (integration, acceptance, stress, perf) has not run at this head." False at 8f988a7: run 49601467846 succeeded on those jobs. A stated fact contradicted by the record.
- Gap left out: the body does not report the `perf` comparison with `main` (run 49086722846) although the spec (4.6 and 5) asks the figures beside the reference; and the comment-create +20 % (364.9 vs 303.9 ms) and 58 -> 2086 restyled elements are not disclosed, nor the 30 % tolerance and its reason. "Perf gate" claim 10 in the body's Test plan is absent.

Wording: Known gaps: "- **UNVERIFIED:** the heavy CI (integration, acceptance, stress, perf) has not run at this head." -> "- The heavy CI ran at 8f988a7 (integration, acceptance, stress, visual, perf: success). The `perf` medians stay within the maximums; `comment-create` is 364.9 ms against 303.9 ms on `main` (+20 %, within the 30 % tolerance), with 2086 restyled elements against 58, not explained."
Wording: Test plan: "- [ ] CI green at `<sha7>`" -> "- [x] CI green at `8f988a7`" (once the failures above are settled; the forge shows pass)
Wording: Test plan: "- [ ] Verified at `<sha7>`" -> unchanged until a VERIFIED pass.
Wording: Blast radius: add a Performance line: "" -> "Performance: `comment-create` median 364.9 ms vs 303.9 ms on `main` (run 49086722846), `comment-selection` 16.85 vs 17.55 ms."

## Background tasks
None started.

NOT VERIFIED

- Failed: PR description: "UNVERIFIED heavy CI has not run at this head" is false at 8f988a7.
- Failed: PR description / claim 10: the perf comparison (+20 % on comment-create, every head sample above every main sample, restyled elements 58 -> 2086) is not reported in the body.
