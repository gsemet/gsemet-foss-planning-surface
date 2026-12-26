# Long gate at 26ef49a, 2026-12-25: what ran beside it

Local time (UTC+1). Gate `just scenario` from 21:19 to 22:34, Windows, 8 cores and 16 threads.

## The killed units were still writing when they were killed

Start = creation of the unit's temporary workspace. Kill = start + the unit's hang limit.
Last write = newest file left in that workspace.

| unit | start | hang limit s | kill | last write |
| --- | --- | ---: | --- | --- |
| release | 21:19:21 | 2340 | 21:58:21 | 21:58:11 |
| gates | 21:19:23 | 2440 | 22:00:03 | 21:59:55 |
| stack | 21:19:24 | 3000 | 22:09:24 | 22:09:19 |
| surface-board | 21:19:26 | 3120 | 22:11:26 | 22:26:17 (board.json, written after the kill) |
| parallel | 21:58:25 | 1520 | 22:23:45 | 22:23:29 |
| series-deps | 22:00:05 | 1520 | 22:25:25 | 22:25:16 |
| qa-driver | 22:09:22 | 1020 | 22:26:22 | 22:26:20 |
| direct | 22:11:27 | 980 | 22:27:47 | 22:27:39 |

## Another batch added 8 busy processes during the whole run

Source: `series-results.jsonl` and `verify-series.cjs` (8 `while (Date.now() < end);` processes per
series), in `projects/markdown-okf-schema-studio`, CR-682, `work/scratch/`.

| series | busy processes from | to | runs ended | measured CPU load per run |
| --- | --- | --- | ---: | --- |
| g1 (first start) | 21:21:43 | no end line | - | - |
| g1 | 21:29:22 | 21:36:28 | 20 | 100 % |
| g2b | 21:36:33 | 22:19:15 | 20 | 100 % |
| g3 | 22:19:21 | 22:30:43 | 5 | 100 % |
| g5 | 22:30:55 | 22:42:19 | 4 at 22:39 | 100 % |
| g2 (after the gate) | 22:42:24 | running at 22:42 | - | ambient 99 % |

The load measured before each series added its processes ("ambient") was already 100 %.

CR-684 of the same project also ran forked sweeps (4 workers by default) with logs ending at
21:41, 21:49, 22:08 and 22:13.

## Same head, same run: the units that had time to finish passed every check

| unit | checks | seconds | seconds in CR-689's passing gate at da23d6f |
| --- | --- | ---: | ---: |
| remote-driver (holds the described-environments case) | 14/14 | 562.7 | 152.0 |
| gitlab | 48/48 | 352.5 | 126.0 |
