# CR-668 before and after

Before: `cba22efd426f9b84cb2c3964da29ed681ade2448` (origin/main), detached worktree. After: `b003be35e168b862bc674106358aab8924ad9167` (pushed head).
No screenshot: the change cannot be seen (same page, same threads, same bytes written).

## Save, 2 MB document, 400 threads in the Markdown

Replica of the page (headless Chromium) and the host (Node 24.22.2, store in memory), not a VS Code window.

Reproduce, in each compiled worktree (`npm run compile`):
`node --import ./scripts/register-myst-patches.mjs <planning>/changes/4-batch/3-done/663-perf-findings-after-campaign-2026-12-19/work/debugger/save-split.js . --saves 3 --markdown-threads`

Run order: before, after, before, after. Times in ms, Save to highlight (click + host + apply).

| Run | Three Saves | Median | Host, per Save | `readThreadSource` (4 calls), per Save | Load before / after |
| --- | --- | --- | --- | --- | --- |
| before 1 | 6118, 5033, 5058 | 5058 | 5909, 4806, 4826 | 4298, 4208, 4234 | 4 % / 27 % |
| after 1 | 2612, 1531, 1493 | 1531 | 2394, 1318, 1262 | 724, 714, 692 | 6 % / 3 % |
| before 2 | 6176, 5030, 4909 | 5030 | 5968, 4803, 4715 | 4329, 4211, 4138 | 7 % / 28 % |
| after 2 | 2534, 1530, 1526 | 1530 | 2317, 1330, 1293 | 702, 719, 698 | 13 % / 7 % |

Six Saves each side: median 5046 ms before, 1531 ms after. First Save of a session: 6118 and 6176 ms before, 2612 and 2534 ms after.

## Cost tests

Before: 2 of 3 fail (read: 40 scans, 41 listings for 40 threads against 2 and 3 for 2 threads; repair: 40 listings against 2). After: 3 of 3 pass.
Reproduce: copy `test/core/comments/inFileReadCost.test.ts` into the base worktree, `npm run compile`, then
`node --import ./scripts/register-myst-patches.mjs --test out/test/core/comments/inFileReadCost.test.js`.

## Probes (scripts beside this file)

- `same-results.js <head> <base> 6000`: run from the head worktree with `node --import ./scripts/register-myst-patches.mjs`.
- `counts.js <root>`: same way; scans and listings per placement, 2 against 40 threads.
