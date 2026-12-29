# CR-726: per-step times, base 9f2810ef against head 5b10ba53

## Verdict on part 4

**Build neither half.** On a normally loaded machine no half saves 5 ms of host time per keystroke.

| Part 4 | Measured saving | If the host pays nothing to find the change |
| --- | --- | --- |
| Source sent as a change | 3.0 to 3.5 ms | about 4.1 to 4.7 ms |
| Changed chunks only | -0.1 to 0.6 ms | the same |
| Both halves | 3.3 to 3.7 ms | about 4.4 to 5.0 ms |

- The margin is small for the source half and for both halves together. The measured column includes
  a naive search for the replaced range (1.15 to 1.23 ms). The last column adds that time back, as a
  host using the editor's change events would avoid it. It is a sum of medians, not a measurement.
- On a loaded or slower machine the saving passes 5 ms: one run at 55 to 100 % load gave 7.9 ms
  (`chunks`) and 5.4 ms (`2m`) for both halves, at 2.5 and 1.2 times the usual keystroke cost.
- An earlier A/B in separate processes, without the search, gave a median of about 5.4 ms (`chunks`)
  and 4.5 ms (`2m`) for both halves over six rounds, two of them outliers.

## Steps of parts 2 and 3

Median ms per keystroke over 41 samples, `run 1 / run 2`. A one-word edit.

| Step | `chunks` base | `chunks` head | `2m` base | `2m` head |
| --- | --- | --- | --- | --- |
| Resource scan (host) | 8.23 / 8.65 | 0.33 / 0.35 | 10.21 / 10.24 | 0.22 / 0.21 |
| Document-level tag check (host) | 1.01 / 1.13 | 0.13 / 0.14 | 1.96 / 1.95 | 0.08 / 0.07 |
| Output send (worker) | 1.90 / 1.86 | 0.80 / 0.84 | 2.98 / 3.01 | 1.24 / 1.26 |
| Output receipt (host, stand-in) | 0.65 / 0.66 | 0.38 / 0.37 | 0.84 / 0.81 | 0.38 / 0.37 |
| Source post, `JSON.stringify` only (host) | 1.58 / 1.58 | 1.68 / 1.61 | 1.40 / 1.42 | 1.44 / 1.44 |
| Page build (host) | 17.5 / 17.7 | 8.7 / 8.9 | 26.9 / 26.9 | 15.5 / 14.9 |
| Page build and post (host) | 19.1 / 19.4 | 10.5 / 10.6 | 28.5 / 28.6 | 17.0 / 16.4 |
| Render (worker) | 22.2 / 21.4 | 22.4 / 21.3 | 44.9 / 45.5 | 44.8 / 44.9 |
| Keystroke wall time | 45.1 / 45.0 | 35.9 / 34.9 | 78.9 / 79.4 | 64.6 / 64.7 |
| GC, mean (main thread) | 0.48 / 0.44 | 0.50 / 0.50 | 0.51 / 0.56 | 0.94 / 0.97 |

- Steps overlap (page build contains the scan and the tag check), so rows do not add up.
- GC median is 0 everywhere. The higher GC mean of `2m` on head was seen twice; cause not looked for.
- Sent HTML is halved: 4.66 to 2.33 million characters (`chunks`), 7.87 to 3.94 million (`2m`).
- The source post in full, as VS Code 1.151 does it (`JSON.stringify` of the message, `JSON.stringify`
  of the RPC arguments, UTF-8 copy), costs 4.3 ms (`chunks`) and 4.1 to 4.2 ms (`2m`) in isolation,
  against 1.5 to 1.6 ms for the first call alone. The spec's post figure counts only that first call.

## Part 4 runs

Host thread busy time (`eventLoopUtilization().active`), median ms of 150 samples per variant, four
variants interleaved in blocks in one process.

| Run (load) | today | source change | changed chunks | both |
| --- | --- | --- | --- | --- |
| `chunks` 1 (100 to 23 %) | 13.04 | 10.09 | 12.79 | 9.59 |
| `chunks` 3 (45 to 68 %) | 13.52 | 10.04 | 13.63 | 9.78 |
| `chunks` 2, loaded (55 to 100 %) | 33.12 | 25.21 | 33.21 | 25.24 |
| `2m` 1 (20 to 58 %) | 10.87 | 7.91 | 10.65 | 7.59 |
| `2m` 3 (48 to 28 %) | 10.65 | 7.61 | 10.01 | 7.06 |
| `2m` 2, loaded (100 to 79 %) | 13.34 | 8.82 | 12.36 | 7.93 |

## Limits

- Outside VS Code, on Node v24.22.2, not Electron. The post and the output receipt are stand-ins; the
  pipe write is not counted.
- The machine was never idle: other `node` processes ran. Load was 5 to 49 % before the per-step
  runs (base and head alternated) and 2 to 14 % before the post runs.

## Scripts and results

In `work/scratch/measure/` of this CR folder, raw figures in `results/`:

- `build.mjs <worktree> <sourceRoot> <outDir>`: bundles one side with in-memory timers. The base
  sources came from `git archive 9f2810ef src tsconfig.json package.json`.
- `host.js <base|head> <chunks|2m> <documents> <result>` (built from `harness.ts`): the steps.
- `post-chain.mjs <document.md> <result>`: the VS Code post.
- `ab.js <chunks|2m> <documents> <result>` (built from `ab.ts`): the part 4 variants
  (`results/blocks-run*.json`; `ab-run*.json` are the earlier separate-process A/B).
- `change-cost.mjs <document.md>`: the search for the replaced range.

`results/load.log` belongs to a first pass that was overwritten; `load-rerun.log` is the one that
goes with the results.
