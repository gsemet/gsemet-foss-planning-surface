# Performance campaign

Commit `5b10ba533f687437d8799bb2514e1b3bc81b628f`, started 2026-12-29T05:08:12.407Z.

Total time: 9 min 34 s. Waiting for a quiet machine: 3 min 36 s.

Launches not run: none.

## KPIs

| KPI | median (ms) | limit (ms) | over the limit | lowest launch median | highest launch median | repeat margin | samples | noisy |
|---|---|---|---|---|---|---|---|---|
| 2m, keystroke in source editor to preview | 223.7 | 100 | yes | 217.1 | 224.4 | 15 % | 24 | no |

A difference smaller than the repeat margin is noise (margins set by the campaigns of 2026-12-22 23:25 UTC and 2026-12-22 23:55 UTC at 1a162bdc).

Machine: AMD Ryzen 7 7800X3D 8-Core Processor (16 logical processors), 31 GB, Windows 11 Home (10.0.26200).

Versions: VS Code 1.151.1, Electron 43.8.13, extension host Node 24.22.3, system Node 24.22.2, extension 1.18.0, PlantUML JAR false.

Thresholds are information: a figure over one never fails the command.

## Document chunks

1968876 bytes, 32083 lines, 0 threads; 3 launch(es); SHA-256 23841ba220d12706.

| figure (ms) | threshold | median | p95 | samples | over |
|---|---|---|---|---|---|
| keystroke in source editor to preview | 100 | 115.7 | 125.6 | 24 | yes |

Full page document assignments during each journey, per launch (information, never a failure).

| journey | per launch | total |
|---|---|---|
| live | 0, 0, 0 | 0 |

Content patches: host gaps in ms, median / max (post to receipt; delivery, from the start of the delivery wait; receipt to ready).

| journey | patches | post to receipt | delivery | receipt to ready | receipt before ready | ready over 2 s without an earlier receipt | delivery over 2000 ms | no receipt | no ready |
|---|---|---|---|---|---|---|---|---|---|
| live | 24 | 0.9 / 1.2 | 0.9 / 1.2 | 9.7 / 15.1 | 24 | 0 | 0 | 0 | 0 |

Memory after opening (median of the launches); a threshold applies to growth only, see the session.

| extension host RSS (MB) | host heap (MB) | webview JS heap (MB) | webview elements | DOM nodes | renderer processes (MB) |
|---|---|---|---|---|---|
| 352.5 | 130.2 | 6.9 | 10310 | 30326 | 1022.6 |

Child processes seen: conhost.exe, copilot-runtime.exe, git.exe.

| journey | CPU while it runs (percent of one core) |
|---|---|
| live | extension host 13.3, renderer 9, code other 4.6, utility 0.8, gpu 0.5, main 0.5 |

## Document 2m

2026526 bytes, 15415 lines, 400 threads; 3 launch(es); SHA-256 36efa232286750ea.

| figure (ms) | threshold | median | p95 | samples | over |
|---|---|---|---|---|---|
| keystroke in source editor to preview | 100 | 223.7 | 245.9 | 24 | yes |

Full page document assignments during each journey, per launch (information, never a failure).

| journey | per launch | total |
|---|---|---|
| live | 0, 0, 0 | 0 |

Content patches: host gaps in ms, median / max (post to receipt; delivery, from the start of the delivery wait; receipt to ready).

| journey | patches | post to receipt | delivery | receipt to ready | receipt before ready | ready over 2 s without an earlier receipt | delivery over 2000 ms | no receipt | no ready |
|---|---|---|---|---|---|---|---|---|---|
| live | 24 | 1.2 / 6.9 | 1.2 / 6.9 | 14.5 / 21.6 | 24 | 0 | 0 | 0 | 0 |

Memory after opening (median of the launches); a threshold applies to growth only, see the session.

| extension host RSS (MB) | host heap (MB) | webview JS heap (MB) | webview elements | DOM nodes | renderer processes (MB) |
|---|---|---|---|---|---|
| 448.5 | 140.4 | 65.6 | 62449 | 180856 | 1348 |

Child processes seen: conhost.exe, copilot-runtime.exe.

| journey | CPU while it runs (percent of one core) |
|---|---|
| live | extension host 15.3, renderer 13.7, code other 6.2, utility 0.9, main 0.6, gpu 0.5 |

## Launches

| launch | exit | seconds | waited for a quiet machine (s) | load before (%) | load after (%) | noisy | cut by the budget |
|---|---|---|---|---|---|---|---|
| chunks-1 | 0 | 54 | 21 | 3 | 2 | no | no |
| chunks-2 | 0 | 54 | 21 | 6 | 3 | no | no |
| chunks-3 | 0 | 54 | 51 | 4 | 3 | no | no |
| 2m-1 | 0 | 61 | 21 | 5 | 17 | no | no |
| 2m-2 | 0 | 61 | 21 | 4 | 4 | no | no |
| 2m-3 | 0 | 62 | 81 | 9 | 65 | no | no |
