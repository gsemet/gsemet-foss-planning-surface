# CR-729 verification: VERIFIED

Result: VERIFIED (C1 to C10)
Head: b00798bbcc1d360d19fa00fcc4bf08da188d85ff
open: none
Accepted deviation (C7): unclosed `<p>` and `<li>` lines never nest, so they get no marker; the PR body names it.
To know (C2): with the shipped style sheet and 30-cell tables the ratio is 0.262, not under a quarter.

## Conditions

All claims judged at `b00798bbcc1d360d19fa00fcc4bf08da188d85ff`. Before: `c83b8613` (origin/main), detached worktree
`out/verifier-base`; `1b846272` extracted in `out/verifier-1b8`. For `widthMode.ts`, `widthVerdicts.ts`,
`mystInlineTransforms.ts`, `myst-patches.mjs`, `headBaseline.ts` and `renderWorker.ts`,
`git diff 1b846272 c83b8613` is empty. Windows, Node 24.22.2, one busy machine, no VS Code window.
`npx tsc -p .` at head, then `node --import ./scripts/register-myst-patches.mjs verifier/<script> . out/verifier-base`.
Scripts and outputs: `verifier/` and `verifier/evidence/before-after.md`. No image captured; the PR body carries none.

## Claims

C1: PASS at b00798bb. Command: `c1-dollars.cjs`.
- Head ms at 100 KB then 200 KB: 2.2/4.42, 6.38/12.67, 4.49/7.07, 0.92/2.19 (ratios 2.01, 1.99, 1.57, 2.38; limit 3).
- At 200 KB, `1b846272` code takes 1279, 2161, 179, 343 ms.
- Outputs equal at 50, 100 and 200 KB; 300 000 random texts (143 079 rewritten) and 1308 repository `.md` files: 0 differences.
- Long backtick run: head 0.5/1.34/2.82 ms at 50/100/200 KB; before 5321 ms (50 KB), 18 564 ms (100 KB; the PR body says 40 s).

C2: PASS at b00798bb. Command: `c2b-width.cjs` (also `c2-width.cjs`, `c2c-width.cjs`), Chromium, 2000 tables, 3 runs, medians.
- The specification's method (30-cell tables, no style sheet): before 8397/7700/8579 ms, head 696/676/669 ms, ratio 0.081.
- Same tables with the shipped style sheet: before 5964/6446/7207, head 1691/1633/1724, ratio 0.262.
- PR body shape (3 columns, 2 or 3 rows), shipped style sheet: before about 9773, head 730 ms, ratio 0.075.
- Widths and marks: 0 differing tables out of 2000 in each run, including 1000 wide tables with the style sheet.

C3: PASS at b00798bb. Command: `c3-serialise.cjs`, Chromium, 8 eligible blocks, 82 elements.
- Pass with no change: before every element is serialised 2 times, head 1 time (two spacer passes).
- First measure: before 15 reads per element, head 8.

C4: PASS at b00798bb. Command: `c4-name.cjs` (real `StudioActivation` over a fake `vscode`, real `git config` in a scratch repository).
- Head: after the preview opens local=2; 5 edits local=2; settings change 3; state change 4; another preview opens 5.
- Before, the same steps: 2, 12, 22, 32, 43.
- Local name removed by `git config` alone: not seen until the next state change (the specification's known limit), then
  the global name "Probe Global" (answer "Oui" of `02-answers.md`). Before: the operating system user's name.
- Read in the installed VS Code Git extension: `config()` returns "" on failure, so an unset local name falls to global.

C5: PASS at b00798bb. Command: `c5-worker.cjs` (real activation and worker thread, 300 000 ms delay, mocked clock).
- Visible 10 min: same thread. Hidden 4 min: same. Hidden 6 min: new thread. One of two previews visible: same.
- Closing the last preview sends visible=false. Before: a new thread after each 6 or 10 min wait.
- `c5-figure.cjs`, 0.6 MB edit after the delay: head 35/32/31 ms, before 1089/993/1046 ms. After `dispose` the
  render falls back in process.
- `c5-memory.cjs`, resident memory after the delay: head 249/263/270 MB, before 188/198/199 MB, so about 65 MB
  kept here (the PR body says about 40 MB, the specification's rough figure).

C6: PASS at b00798bb. Command: `c6-notes.cjs`.
- Head median ms at 2000/4000/8000/16 000 notes: 540/813/1589/3772; 16 000 over 8000 = 2.37 (limit 3).
- Before 264/792/2972/8668 (2.92); `1b846272` 288/766/2335/8250 (3.53).
- HTML and diagnostic hashes identical for head, before and `1b846272` at the four sizes and on 1500 random footnote texts.
- `c6b-small.cjs` recheck of small sizes: 2000 notes head 202 and 130 ms, before 307 and 226 ms.

C7: PASS at b00798bb, with the deviation above. Command: `c7-deep.cjs`, `c7b-marker.cjs` (main thread, render and page build).
- `<div>`, `<span>`, `<details>` x 16 000: render in 1095/250/205 ms, 1 marker each, `truncated-depth`.
- `:::{note}` x 2000: renders in 621 ms, 2 markers, `truncated-depth`.
- `<p>` and `<li>` x 16 000: render, no marker, no diagnostic, the last line is shown (nothing lost).
- Before, all six: `RenderError Maximum call stack size exceeded`.
- `c7c-knowngap.cjs`, the named gap (heading after unclosed notes) is not new: 400 notes take 10 100 ms at head,
  10 121 ms before.

C8: PASS at b00798bb. Command: `c8-same.cjs` for head, before and `1b846272`, then `c8-compare.cjs`; 1832 documents,
1308 of them repository `.md` files.
- Head against before: 1814 same HTML and diagnostics; 15 differ only before sanitizing, all `<table><tr><td>` shapes
  past the sanitizer's 256 levels (`truncated-depth`), same sanitized page; 3 fail before and render at head.
- Head against `1b846272`: 21 more documents differ (`<kbd>` shapes, 8 repository files). None differs between head
  and before, so these come from other changes merged since `1b846272`, not from this one.

C9: PASS at b00798bb. Commands: `npm run bundle`, `npm run bundle:web-host`, `node scripts/copilot-canvas.mjs`,
then `c9-bundle.cjs`.
- 9 built files hold the footnote plugin (extension, render worker, test renderer, web host, embed worker, canvas):
  each has 1 append loop and 0 `tokens.concat` copy.
- A scratch copy of the package built with the plugin: version 4.0.1 fails ("Review the MyST source patch for
  markdown-it-footnote@4.0.1 (reviewed: 4.0.0)"); other content fails ("index.mjs has unexpected content").

C10: PASS at b00798bb. Not rerun.
- `just check`: facts note "before first push at b00798bb: just check: pass"; `work/just-check.log` first line
  "check: format passed (1.5 s)", last line "check: passed". `handoff CR-729` shows the same note.
- `gh pr checks 877`, head `b00798bbcc1d360d19fa00fcc4bf08da188d85ff` (`gh pr view`): checks, embed, equality 1 to 4,
  report, security, static, static-unit, static-windows, static-windows-unit, viewer-graph, visual 1 to 4,
  visual-scope: pass. Real VS Code jobs, pages and release jobs: skipping, as on every pull request.
  Run: https://github.com/gsemet/markdown-okf-schema-studio/actions/runs/52426460638
