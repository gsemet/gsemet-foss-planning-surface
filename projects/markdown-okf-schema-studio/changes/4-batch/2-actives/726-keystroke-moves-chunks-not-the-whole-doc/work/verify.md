# CR-726 verification

Result: VERIFIED
Head: 5b10ba533f687437d8799bb2514e1b3bc81b628f
open: none
C1 to C9 proved; C10 and C11 do not apply (part 4 not built).

## Setting

- `<worktree>` is the CR's worktree, `<work>` this work folder, `<base>` a throwaway copy of `git archive 9f2810ef` inside `<worktree>/.artifacts/` (removed after the runs).
- `git rev-parse HEAD` in `<worktree>`: `5b10ba533f687437d8799bb2514e1b3bc81b628f`; `git status --short`: empty, at the start and at the end. PR 885 `headRefOid` is the same SHA.
- Tests compiled with `npx tsc -p .` (exit 0), each run with `node --import ./scripts/register-myst-patches.mjs --test <file>`.
- Gate: no long gate is configured (`$CHANTIER handoff CR-726`: "none in chantier.yaml"). Note "before first push at 5b10ba5: just check: pass"; `<work>/just-check.log`, first line "check: format passed (0.4 s)", ends "check: passed".

## Claims

C1: met (5b10ba53). `<work>/campaign/run.log`: live and `--profile` runs at base `9f2810ef` exit 0; `before-profile/summary.md`: `chunks` 128.8 ms, `2m` 240.8 ms. `<work>/investigator/measure.md` gives per keystroke, base and head: resource scan, tag check, output send, output receipt, source post and GC mean. The step times are from Node with stand-ins for VS Code, not from the profile; the PR says so.

C2: met (5b10ba53). `out/test/session/webview.keystrokeCost.test.js`: pass 1/1 at head; the test reads the same counts at 120 and at 1200 sections. Same test on `<base>`: FAILS, actual `{resourceScan: 53427, tagCheck: 53413}`, expected `{resourceScan: 3558, tagCheck: 3599}`.

C3: met (5b10ba53). `out/test/session/webview.chunkedContent.test.js`: 6/6 pass, among them the comparison of per-chunk requests with whole-HTML requests on the chunked render fixtures.

C4: met (5b10ba53). Same run: the image added then removed on disk under an unchanged chunk case passes. Also in the desktop flow below, files are added and removed and the content equals a whole render at every step.

C5: met (5b10ba53). `renderWorker.test.js --test-name-pattern="CR-726|renders in a worker thread|worker renders as"` 2/2; `browserRenderWorker.test.js` 4/4; the shared render and session cases of `webview.chunkedContent.test.js` pass. On `<base>` (head's two worker tests and the `chunkedContent.ts` helper copied in) both fail with "no second copy of the HTML": web worker, and Node worker.

C6: met (5b10ba53). `webview.chunkedContent.test.js`: whole-page fallback and PlantUML JAR cases pass; `baselineDiff.test.js --test-name-pattern="CR-726|CR632"` 3/3. Only two callers of `buildPreviewWebviewHtml` exist (`rendering.ts`, `baselineDiff.ts`) and both pass no joined HTML for a chunked output.

C7: met (5b10ba53). `git diff 9f2810ef HEAD -- test`: the 11 removed assertion lines all reappear identical but for `html!`; the other changes to existing tests are local async wrappers for the lazy `html`. CI `checks`, `static-unit`, `static-windows-unit`, `equality (1-4)` pass at the head.

C8: met (5b10ba53). `run.log`: same commands, same machine, exit 0 at base and head; `after-profile/summary.md`: `chunks` 115 ms, `2m` 224.4 ms, not worse. `measure.md`, base to head, two runs: scan `chunks` 8.23/8.65 to 0.33/0.35, `2m` 10.21/10.24 to 0.22/0.21; tag check 1.01/1.13 to 0.13/0.14, 1.96/1.95 to 0.08/0.07; receipt 0.65/0.66 to 0.38/0.37, 0.84/0.81 to 0.38/0.37. Observed there: GC mean of `2m` rose (0.51/0.56 to 0.94/0.97 ms), cause not looked for.

C9: met (5b10ba53). `just-check.log`: "check: requirements-lint passed (364.0 s)", "check: passed" (note at 5b10ba5 above). `gh pr checks 885`: every job that runs on a pull request passes, `embed` and `static` included; `integration`, `acceptance`, `perf`, `stress`, `gallery`, `pages`, `release*`, `toc-loop` are skipped.

C10: not applicable (5b10ba53). Changed chunks only are not sent: `git diff --name-only 9f2810ef HEAD` has no protocol file, and `measure.md` puts that half at -0.1 to 0.6 ms, under the 5 ms rule.

C11: not applicable (5b10ba53). The source text is not sent as a change: same file list; `measure.md`: 3.0 to 3.5 ms on a normally loaded machine, under the 5 ms rule.

## What must not change

Desktop flow (5b10ba53): `<work>/verifier/node-flow.js`, Node render worker, real files, 301 chunks (more than the 256 cache entries), 10 steps of word edits, a block added and removed, pictures added and removed on disk. Content built from chunks with the kept answers against whole-page sanitizing of a whole render: content equal at all 10 steps, expected pictures shown at all 10. Output of base and head identical, diagnostics included (`evidence/node-flow-{base,head}.txt`).

Web flow (5b10ba53): `<work>/verifier/web-flow.js`, headless Chromium, web render worker, real session and page, 51 chunks, all patches "delta". `cmp` of base and head outputs: identical (same page hash at all 10 steps); word edits equal a fresh load (`evidence/web-flow-{base,head}.txt`).

No `package.json`, lock, boundary or workflow file in the diff; `check-boundaries` passed. Source text posting is untouched, so Copy as Markdown is as before.

## PR figures

`gh pr view 885`: the two tables match `measure.md` and the `before-profile` / `after-profile` summaries, base `9f2810e`, change `5b10ba5`. The body claims no gain on the whole keystroke.

## Seen, not this CR's (identical on the base)

- Web flow: after a picture file alone is added or removed, the patched page keeps the old block while its chunk is unchanged; a fresh load shows the new state (`DIFFERS` steps in `web-flow-*.txt`).
- Desktop flow: with missing pictures, the chunked path reports "The staged resource does not exist or is not a regular file." once more than the whole-page path (`DIFFERS` steps in `node-flow-*.txt`: diagnostics only).

## For the next commit

The `CHANGELOG.md` line opens "each keystroke now costs less to show". Specification section 5 asks the line to give no gain on the whole keystroke when the campaign shows none beyond 15 %. The figures are still to be added; settle the wording then. This verdict holds for 5b10ba5 only.
