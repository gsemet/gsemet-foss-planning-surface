# Section 5 runs, 2026-12-23 (local time), commit 1a162bd

Raw reports: `scratch/section5/` (campaign1, kpi1, campaign2, kpi2, budget8, and the logs).

| Command | Start | End | Result |
|---|---|---|---|
| `just perf-campaign` (1) | 00:25:28 | 00:50:17 | exit 0, 24 min 36 s, 3 launches, none noisy |
| `just perf-kpi` (1) | 00:50:43 | 00:54:59 | exit 0 |
| `just perf-campaign` (2) | 00:55:25 | 01:20:16 | exit 0, 24 min 44 s, 3 launches, none noisy |
| `just perf-kpi` (2) | 01:20:42 | 01:24:51 | exit 0 |
| `just perf-campaign --budget-minutes 8` | 01:25:17 | 01:33:26 | exit 1: one launch cut after open, comment, type, live; two not run; `thread.firstAction` has no sample |
| `just perf-campaign --budget-minutes 0` | 01:33:52 | 01:33:59 | exit 2, "needs a number of at least 1" |

Each pair, compilation and waits included, takes under 30 min.

## Candidates on the 2 MB mix, difference = |a-b| / min(a,b)

| KPI | run 1 (ms) | run 2 (ms) | difference | verdict |
|---|---|---|---|---|
| open.firstContent | 954.2 | 1388.2 | 45.5 % | drop |
| open.complete | 40492.5 | 51148.2 | 26.3 % | drop |
| comment.buttonToBox | 200.3 | 201.2 | 0.4 % | keep |
| comment.saveToHighlight | 1586.8 | 1631.9 | 2.8 % | keep |
| type.blockOpen | 769 | 731.4 | 5.1 % | keep |
| type.commitToRender | 926.4 | 860.8 | 7.6 % | keep |
| live.keyToPreview | 762.3 | 761.7 | 0.1 % | keep |
| thread.firstAction | 2688.6 | 2675.1 | 0.5 % | keep |

perf-kpi (261 kB): comment-selection 8.9 and 9.35 ms; comment-create 107.9 and 107.6 ms.

## To tell the owner

Against the 2026-12-20 report (another commit, one run), several figures are much higher: complete preview
8.4 s to 40-51 s, block open 220 to 731-769 ms, source-editor keystroke 242 to 762 ms, block commit 319 to
861-926 ms, edit-mode toggle 310 to about 770 ms. The cause is not established (product change on main, or
the machine, or the shorter journey order).
