# CR-687 verification: VERIFIED

Head: ae90f3a4ed858f474e9dd288d5e7c1b1b6203bfb
Base: 5d285785f5c73432efd659745e62b7ec5e3ca7c2. Normal pass.
open: none
UNVERIFIABLE by design (not a specification claim): typing latency in a real VS Code window.

## Sources of proof

- Worktree at the head, clean, `tsc -p .` and `node esbuild.mjs` run here. Draft PR 817 `headRefOid` = head.
- CI run 51899306495: `headSha` = head, `success`; every non-skipped check passes (`gh pr checks 817`); real VS Code jobs skipped on a PR.
- Gate: `work/gates/check-ae90f3a.log`, first line `ae90f3a4ed858f474e9dd288d5e7c1b1b6203bfb`, ends `check: passed`, `EXIT 0`; `handoff CR-687` notes `before first push at ae90f3a: just check: pass`.
- Logs and before/after: `work/verifier/evidence/before-after.md`.

## Built bundles (out/bundle: extension.js, renderWorker.js, lazy/highlight.js), judged ae90f3a against 5d28578

`work/verifier/probe.cjs` activates the built extension with the tests' fake `vscode`, renders in the real worker thread
and counts computed cache entries. Command: `node --require probe-hook.cjs probe.cjs <root> 300 [cold]`.
300 sections, 600 Python code blocks (over 256 chunks and over 400 blocks). Per step: chunks rendered / blocks highlighted / chunks sanitized.

| Step | Head, chunked | Base, chunked | Head, with a footnote (rendered whole) | Base, with a footnote |
| --- | --- | --- | --- | --- |
| 1 cold open | 300 / 600 / 300 | 300 / 600 / 300 | 0 / 600 / 0 | 0 / 600 / 0 |
| 2 one-word edit (posted as `previewContentPatch`) | 1 / 0 / 1 | 300 / 600 / 300 | 0 / 0 / 0 | 0 / 600 / 0 |
| 3 edit undone | 0 / 0 / 0 | 300 / 600 / 300 | 0 / 0 / 0 | 0 / 600 / 0 |
| 4 second render (preview closed, opened again) | 0 / 0 / 0 | 300 / 600 / 300 | 0 / 0 / 0 | 0 / 600 / 0 |

Each step was one worker render; the host process rendered no chunk itself; `missing fake members: none`.

- Warm page equals cold page at the head: step 4's page against a fresh process (`... 300 cold`) at the same path: `cmp exit 0`, 651531 bytes each.
- Head page equals base page: the base's step 4 page, with the `/out/verify-base` path prefix removed, equals the head's (`651531 651531 True`), chunked document.

## Claims

C1: PASS at ae90f3a. Head: `✔ CR-687 C1: the second render of a document of more than 256 chunks renders no chunk`; the test asserts 270 chunks. Base: `270 !== 0`. Built bundle: step 4, 0 of 300.

C2: PASS at ae90f3a. Head: `✔ CR-687 C2: the second sanitize pass of more than 256 chunks sanitizes no chunk`. Base: `270 !== 0`. Built host: step 4, 0 of 300 sanitized.

C3: PASS at ae90f3a. Head: `✔ ... more than 400 code blocks runs no grammar` and `✔ ... a fence over the cost bound of the cache is tokenized once`. Base: `[420, 420]` for `[420, 0]`, `[1, 1]` for `[1, 0]`. Built bundle with a footnote: 0 of 600 blocks on the second render (base 600). The very large fence is done, not left out.

C4: PASS at ae90f3a. Head: `✔ CR-687 C4` (edit in the first, a middle and the last of 270 chunks, 1 rendered and 1 sanitized each). Base: `270 !== 1`. Built bundle: middle-chunk edit 1 / 0 / 1 (base 300 / 600 / 300).

C5: PASS at ae90f3a. The eight `CR-687 C5` tests pass: counts and costs of the three caches beyond the last render (257, 8,000,000; 257, 12,000,000; 401, 4,000,000), and a render that uses no entry evicts nothing. For the sanitize cache and the highlight cost bound, eviction is shown by the size, not by a re-render.

C6: PASS at ae90f3a. `✔ CR-687 C6` x4: chunk render that throws or falls back, sanitize pass that throws or falls back, overlapping renders, whole render counted from its start and ended on a throw.

C7: PASS at ae90f3a. `✔ CR-687 C7` (270 chunks, edit and undo, warm = empty caches). The named equality tests are unchanged (`git diff --stat 5d285785..HEAD` on them, `test/core/security`, `test/page`, `test/host-web`: empty) and pass in CI at the head (`static-unit`, `equality (1..4)`), not rerun here. Built pages: see above.

C8: PASS at ae90f3a. The 5 tests of `contentCaches.test.ts` pass, file unchanged; `bundleSplit.test.ts` passes (5 tests), its new assertion `a document without a code block does not load Shiki` included, and the second render of 420 blocks through the lazy file runs no grammar.

C9: PASS at ae90f3a. `coder/c9-measure.mjs` rerun here at both SHAs (`evidence/c9-before.txt`, `c9-after.txt`). It measures what the body says: 7 one-word edits with warm caches at 200 and 400 chunks for render and sanitize, 5 second renders of 1,600 code blocks with a footnote, and `totalCost` of each cache after one render of the document. It runs in Node on `out/src`, as the body says. The PR body as posted equals `work/pr-body.md`; its tables equal the Coder's raw output.

| Case | Body before / after | Rerun before / after |
| --- | --- | --- |
| 200 chunks, render / sanitize (ms) | 27.5 / 14.7, then 40.8 / 12.4 | 15.8 / 7.1, then 15.9 / 8.3 |
| 400 chunks, render / sanitize (ms) | 2049.7 / 440.9, then 44.9 / 22.9 | 1108.2 / 229.2, then 29 / 15.9 |
| 1,600 code blocks, second render | 135.8 ms, 1600 runs, then 43.3 ms, 0 | 76.1 ms, 1600 runs, then 25.8 ms, 0 |
| Characters held, rendered chunks | 2,196,488 (256), then 3,415,278 (400) | identical |
| Characters held, sanitized chunks | 5,049,293 (256), then 7,857,829 (400) | identical |
| Characters held, highlighted code | 121,560 (400), then 121,560 (400) | identical |

Times are about twice as fast on the rerun for both SHAs (machine load); the ratios and the counts hold.

C10: not a claim of this specification: the campaign document went to another change.

C11: PASS at ae90f3a. Gate log and CI above. `git diff 5d285785..ae90f3a`: WORK-015 S19 (next free number) with the memory rule in its verification notes; GFM-007 internal cache note rewritten; `@implements_req` WORK-015 on `renderChunkedDocument` and `rewriteSphinxHtmlChunks` (beside TRUST-022), WORK-015 and GFM-007 on `BoundedCache.endRenders`; `@tests_req` on the new tests; `requirements/tiers/log.md` entry 2026-12-26; one `perf:` line under `## Unreleased` with before and after figures; TRUST-022, `skills/` and `docs/cfm/` unchanged.

C12: PASS at ae90f3a. PR body as posted (`gh pr view 817`, equal to `work/pr-body.md`): Known gaps name the 5-minute idle stop, the whole document sent from worker to host, the stopped render, and the campaign left to a separate change; Impacts name the two-preview consequence and the side-by-side view of the HEAD text.

## Spec rules 1 to 6, judged at ae90f3a (read in `boundedCache.ts`, proven by the tests above)

1. Nothing evicted while a render runs: `set` returns before eviction and refuses no cost when `renders > 0` (C5 first test, C6 overlap).
2. What the render read or wrote stays: `used`, skipped by both eviction loops (C3 fence, C4, C5).
3. Others evicted least recently used until they alone fit the unchanged bounds (C5). An unused entry over the cost bound goes first.
4. Overlapping renders count as one: eviction when `renders` returns to 0 (C6).
5. Failure and fallback end the render: `finally` in the three wrappers (C6).
6. A render that uses no entry evicts nothing: `used.size === 0` returns (C5).

In a chunked document only the chunks rendered again read their highlighted code, so past 400 blocks the other blocks count among "the others"; the body (Impacts) and the requirement say so.
