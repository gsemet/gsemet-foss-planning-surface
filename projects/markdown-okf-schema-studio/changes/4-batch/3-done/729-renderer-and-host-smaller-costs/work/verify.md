# CR-729 verification: VERIFIED

Result: VERIFIED (C1 to C10), delta pass after the restack
Head: b7b4044019e1f5b3b8cb493e17e9d3fce2a9135f
open: none
Accepted deviation (C7), unchanged: unclosed `<p>` and `<li>` lines never nest, so they get no marker; the PR body names it.
To know (C2), carried: with the shipped style sheet and 30-cell tables the ratio is 0.262, not under a quarter.
Follow-ups: 1 named by the reworded test comment (the unclosed-fence pass).

## Conditions

Judged at `b7b4044019e1f5b3b8cb493e17e9d3fce2a9135f` (PR 877 head, `gh pr view`), against its new base `9f2810ef`.
`npx tsc -p .` at head; the base copied with `git archive` into the worktree's `out/`, built, run with its own
patch script, then removed. Windows, one busy machine, about 14 GB free at the start, no VS Code window.
Scripts: `verifier/`; outputs of this pass: `verifier/delta/`. No image captured.

The move (`git range-diff` c83b8613..b00798bb against 9f2810ef..b7b40440): for this change, the comment-job port and
tests merged beside its own in `previewRenderer.ts` and `renderWorker.test.ts`, requirement scenarios renumbered, one
test comment. `git diff b00798bb b7b40440` is empty for `mystRenderer.ts`, `mystInlineTransforms.ts`,
`mystFootnotes.ts`, `headBaseline.ts`, `previewManager.ts`, `widthMode.ts`, `widthVerdicts.ts`, the preview styles and
`scripts/*.mjs`; in `renderDepth.test.ts` only the comment differs.

## Claims

C1: PASS at b7b4044. Command: `verifier/c1-dollars.cjs . out/<base>`.
- Ratio 200 KB over 100 KB on the four inputs of the specification: 1.69, 2.11, 1.18, 2.00 (limit 3).
- Output equal to the base's at each size; 300 000 random texts (143 079 rewritten) and 1308 `.md` files: 0 differences.
- `mystInlineTransforms.ts` in the base is the one of `1b846272` (the move's base commits do not touch it).

C2: PASS at b7b4044. carried from b00798b: the width mode sources and the preview styles are the same at both heads and
the new base commits do not touch them. Judged values: ratio 0.081 (specification's method), 0 of 2000 tables differ.

C3: PASS at b7b4044. carried from b00798b: same reason. Judged value: 1 serialisation per element, 2 before.

C4: PASS at b7b4044. Command: `verifier/c4-name.cjs` (real activation, real `git config`, made-up names).
- `getConfig` calls: 2 after the preview opens, 2 after 5 edits, 3 after a settings change, 4 after a state change,
  5 after another preview opens; the same counts as at b00798b. Name then "Probe Local".
- Local name removed by `git config` alone: seen at the next state change, then "Probe Global".

C5: PASS at b7b4044. Commands: `verifier/c5-worker.cjs`, `verifier/c5-comments.cjs` (real activation and worker thread,
5 minute delay, mocked clock).
- Renders: visible 10 min same thread; hidden 4 min same; hidden 6 min new thread; one of two previews visible same.
- Comment jobs: visible 10 min, the next job, edit and listing use the same thread (also after an aborted job and after
  three queued jobs). Hidden 4 min same; hidden or closed 6 min new thread. A job running over a show leaves the thread
  kept; one running over a hide starts the delay when it ends. No in-process fallback.
- Comment work reaches the same renderer as renders (`commentWork.ts`: `host.previewRenderer?.comments`), and each
  finished job goes through `release` then `startIdleTime`, which starts no timer while a preview is visible.

C6: PASS at b7b4044. Command: `verifier/c6-notes.cjs` for head and base.
- Head median ms at 2000/4000/8000/16 000 notes: 160/259/567/1293; 16 000 over 8000 = 2.28 (limit 3). Base 3.35.
- HTML and diagnostic hashes equal for head, the base and the earlier pass's `1b846272` run at the four sizes and on
  1500 random footnote texts.

C7: PASS at b7b4044, with the deviation above. Commands: `verifier/c7-deep.cjs`, `verifier/c7b-marker.cjs`.
- The six inputs of the specification's point 6 test render on the main thread. Four hold the marker and
  `truncated-depth` after the sanitizer; the `<p>` and `<li>` ones have neither and show their last line, as before.

C8: PASS at b7b4044. Command: `verifier/c8-same.cjs` for head and base, then `c8-compare.cjs` limited to the base
(1832 documents, 1308 of them `.md` files).
- Same HTML and diagnostics: 1814. Differ only before sanitizing, same sanitized page: 15. Different sanitized page: 0.
  Fail on the base and render at head: 3. The same counts and names as at b00798b against its base.
- Against `1b846272`: the new base commits change rendering on their own (`mystBoxLines.ts`, `mystGithubAlerts.ts`), so
  the isolation of this change is head against base.

C9: PASS at b7b4044. carried from b00798b: `scripts/myst-patches.mjs` and the bundle scripts are the same at both
heads; of `package.json` the base commits change one test script only. CI built the bundles at this head (see C10).

C10: PASS at b7b4044. Not rerun.
- Facts note "before first push at b7b4044: just check: pass"; `work/just-check-3.log` first line
  "check: format passed (0.7 s)", last line "check: passed". `handoff CR-729` shows the same note.
- `gh pr checks 877` at this head: checks, embed, equality 1 to 4, report, security, static, static-unit,
  static-windows, static-windows-unit, viewer-graph, visual 1 to 4, visual-scope: pass. Real VS Code jobs, gallery,
  pages and release jobs: skipping. Run: https://github.com/gsemet/markdown-okf-schema-studio/actions/runs/52444297293

## Render-worker tests

Run here because this change adds to what they cover and the move merged them with the comment jobs:
`node --import ./scripts/register-myst-patches.mjs --test --test-concurrency=1` on `renderWorker.test.js`,
`previewVisibility.test.js`, `commentWorkerHosts.test.js`, `commentHostThread.test.js` (under `out/test/`):
tests 49, pass 49, fail 0, at b7b4044.
