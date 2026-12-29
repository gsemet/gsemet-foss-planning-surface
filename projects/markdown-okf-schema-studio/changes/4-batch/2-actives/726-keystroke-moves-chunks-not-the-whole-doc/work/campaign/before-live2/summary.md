# Performance campaign

Commit `9f2810ef9dde101d3cbd64d84221cb98970eaab9`, started 2026-12-29T05:32:10.914Z.

Total time: 16 min 44 s. Waiting for a quiet machine: 7 min 33 s.

Launches not run: none.

## KPIs

| KPI | median (ms) | limit (ms) | over the limit | lowest launch median | highest launch median | repeat margin | samples | noisy |
|---|---|---|---|---|---|---|---|---|
| 2m, keystroke in source editor to preview | 850.9 | 100 | yes | 809.9 | 886.7 | 15 % | 24 | yes |

A difference smaller than the repeat margin is noise (margins set by the campaigns of 2026-12-22 23:25 UTC and 2026-12-22 23:55 UTC at 1a162bdc).

Machine: AMD Ryzen 7 7800X3D 8-Core Processor (16 logical processors), 31 GB, Windows 11 Home (10.0.26200).

Versions: VS Code 1.151.1, Electron 43.8.13, extension host Node 24.22.3, system Node 24.22.2, extension 1.18.0, PlantUML JAR false.

Thresholds are information: a figure over one never fails the command.

## Document chunks

1968876 bytes, 32083 lines, 0 threads; 3 launch(es); SHA-256 23841ba220d12706.

| figure (ms) | threshold | median | p95 | samples | over |
|---|---|---|---|---|---|
| keystroke in source editor to preview | 100 | 276.6 | 399.3 | 24 | yes |

Full page document assignments during each journey, per launch (information, never a failure).

| journey | per launch | total |
|---|---|---|
| live | 0, 0, 0 | 0 |

Content patches: host gaps in ms, median / max (post to receipt; delivery, from the start of the delivery wait; receipt to ready).

| journey | patches | post to receipt | delivery | receipt to ready | receipt before ready | ready over 2 s without an earlier receipt | delivery over 2000 ms | no receipt | no ready |
|---|---|---|---|---|---|---|---|---|---|
| live | 24 | 1 / 1.6 | 1 / 1.6 | 10 / 23.1 | 24 | 0 | 0 | 0 | 0 |

Memory after opening (median of the launches); a threshold applies to growth only, see the session.

| extension host RSS (MB) | host heap (MB) | webview JS heap (MB) | webview elements | DOM nodes | renderer processes (MB) |
|---|---|---|---|---|---|
| 360.6 | 132.3 | 7 | 10310 | 30326 | 1027.5 |

Child processes seen: conhost.exe, copilot-runtime.exe.

| journey | CPU while it runs (percent of one core) |
|---|---|
| live | extension host 13.5, renderer 13.1, main 6, code other 4.6, gpu 0.9, utility 0.6 |

## Document 2m

2026526 bytes, 15415 lines, 400 threads; 3 launch(es); SHA-256 36efa232286750ea.

| figure (ms) | threshold | median | p95 | samples | over |
|---|---|---|---|---|---|
| keystroke in source editor to preview | 100 | 850.9 | 1042.5 | 24 | yes |

Full page document assignments during each journey, per launch (information, never a failure).

| journey | per launch | total |
|---|---|---|
| live | 0, 0, 0 | 0 |

Content patches: host gaps in ms, median / max (post to receipt; delivery, from the start of the delivery wait; receipt to ready).

| journey | patches | post to receipt | delivery | receipt to ready | receipt before ready | ready over 2 s without an earlier receipt | delivery over 2000 ms | no receipt | no ready |
|---|---|---|---|---|---|---|---|---|---|
| live | 24 | 1.6 / 141 | 1.6 / 141 | 15 / 157 | 24 | 0 | 0 | 0 | 0 |

Memory after opening (median of the launches); a threshold applies to growth only, see the session.

| extension host RSS (MB) | host heap (MB) | webview JS heap (MB) | webview elements | DOM nodes | renderer processes (MB) |
|---|---|---|---|---|---|
| 335.4 | 144.2 | 65.7 | 62449 | 180856 | 1116.8 |

Child processes seen: conhost.exe, copilot-runtime.exe.

| journey | CPU while it runs (percent of one core) |
|---|---|
| live | renderer 25.8, extension host 16.9, main 15.4, code other 5.6, gpu 0.5, utility 0.3 |

## Launches

| launch | exit | seconds | waited for a quiet machine (s) | load before (%) | load after (%) | noisy | cut by the budget |
|---|---|---|---|---|---|---|---|
| chunks-1 | 0 | 57 | 21 | 18 | 50 | no | no |
| chunks-2 | 0 | 59 | 21 | 18 | 100 | no | no |
| chunks-3 | 0 | 59 | 51 | 2 | 99 | no | no |
| 2m-1 | 0 | 129 | 120 | 49 | 50 | yes | no |
| 2m-2 | 0 | 118 | 120 | 43 | 67 | yes | no |
| 2m-3 | 0 | 115 | 120 | 20 | 43 | no | no |
