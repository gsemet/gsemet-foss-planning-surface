# Performance campaign

Commit `5b10ba533f687437d8799bb2514e1b3bc81b628f`, started 2026-12-29T05:49:03.256Z.

Total time: 14 min 40 s. Waiting for a quiet machine: 8 min 3 s.

Launches not run: none.

## KPIs

| KPI | median (ms) | limit (ms) | over the limit | lowest launch median | highest launch median | repeat margin | samples | noisy |
|---|---|---|---|---|---|---|---|---|
| 2m, keystroke in source editor to preview | 230.8 | 100 | yes | 221.4 | 235.8 | 15 % | 24 | no |

A difference smaller than the repeat margin is noise (margins set by the campaigns of 2026-12-22 23:25 UTC and 2026-12-22 23:55 UTC at 1a162bdc).

Machine: AMD Ryzen 7 7800X3D 8-Core Processor (16 logical processors), 31 GB, Windows 11 Home (10.0.26200).

Versions: VS Code 1.151.1, Electron 43.8.13, extension host Node 24.22.3, system Node 24.22.2, extension 1.18.0, PlantUML JAR false.

Thresholds are information: a figure over one never fails the command.

## Document chunks

1968876 bytes, 32083 lines, 0 threads; 3 launch(es); SHA-256 23841ba220d12706.

| figure (ms) | threshold | median | p95 | samples | over |
|---|---|---|---|---|---|
| keystroke in source editor to preview | 100 | 131.1 | 1244.4 | 24 | yes |

Full page document assignments during each journey, per launch (information, never a failure).

| journey | per launch | total |
|---|---|---|
| live | 0, 0, 0 | 0 |

Content patches: host gaps in ms, median / max (post to receipt; delivery, from the start of the delivery wait; receipt to ready).

| journey | patches | post to receipt | delivery | receipt to ready | receipt before ready | ready over 2 s without an earlier receipt | delivery over 2000 ms | no receipt | no ready |
|---|---|---|---|---|---|---|---|---|---|
| live | 24 | 1 / 20.6 | 1 / 20.6 | 10.6 / 83.6 | 24 | 0 | 0 | 0 | 0 |

Memory after opening (median of the launches); a threshold applies to growth only, see the session.

| extension host RSS (MB) | host heap (MB) | webview JS heap (MB) | webview elements | DOM nodes | renderer processes (MB) |
|---|---|---|---|---|---|
| 353.9 | 130.1 | 7 | 10310 | 30326 | 858.6 |

Child processes seen: conhost.exe, copilot-runtime.exe.

| journey | CPU while it runs (percent of one core) |
|---|---|
| live | extension host 13.9, renderer 8.5, code other 4.9, utility 0.6, gpu 0.5, main 0.5 |

## Document 2m

2026526 bytes, 15415 lines, 400 threads; 3 launch(es); SHA-256 36efa232286750ea.

| figure (ms) | threshold | median | p95 | samples | over |
|---|---|---|---|---|---|
| keystroke in source editor to preview | 100 | 230.8 | 403.3 | 24 | yes |

Full page document assignments during each journey, per launch (information, never a failure).

| journey | per launch | total |
|---|---|---|
| live | 0, 0, 0 | 0 |

Content patches: host gaps in ms, median / max (post to receipt; delivery, from the start of the delivery wait; receipt to ready).

| journey | patches | post to receipt | delivery | receipt to ready | receipt before ready | ready over 2 s without an earlier receipt | delivery over 2000 ms | no receipt | no ready |
|---|---|---|---|---|---|---|---|---|---|
| live | 24 | 1.2 / 2.5 | 1.2 / 2.5 | 14.8 / 152 | 24 | 0 | 0 | 0 | 0 |

Memory after opening (median of the launches); a threshold applies to growth only, see the session.

| extension host RSS (MB) | host heap (MB) | webview JS heap (MB) | webview elements | DOM nodes | renderer processes (MB) |
|---|---|---|---|---|---|
| 448.7 | 140.4 | 65.6 | 62449 | 180856 | 1330.6 |

Child processes seen: conhost.exe, copilot-runtime.exe.

| journey | CPU while it runs (percent of one core) |
|---|---|
| live | extension host 17.2, renderer 16.1, code other 5.4, gpu 0.7, main 0.6, utility 0.5 |

## Launches

| launch | exit | seconds | waited for a quiet machine (s) | load before (%) | load after (%) | noisy | cut by the budget |
|---|---|---|---|---|---|---|---|
| chunks-1 | 0 | 72 | 120 | 100 | 100 | yes | no |
| chunks-2 | 0 | 54 | 120 | 21 | 55 | no | no |
| chunks-3 | 0 | 60 | 120 | 99 | 25 | yes | no |
| 2m-1 | 0 | 63 | 21 | 3 | 14 | no | no |
| 2m-2 | 0 | 72 | 51 | 2 | 86 | no | no |
| 2m-3 | 0 | 63 | 51 | 1 | 18 | no | no |
