# Performance campaign

Commit `9f2810ef9dde101d3cbd64d84221cb98970eaab9`, started 2026-12-29T04:34:47.749Z.

Total time: 18 min 12 s. Waiting for a quiet machine: 8 min 24 s.

Launches not run: none.

## KPIs

| KPI | median (ms) | limit (ms) | over the limit | lowest launch median | highest launch median | repeat margin | samples | noisy |
|---|---|---|---|---|---|---|---|---|
| 2m, keystroke in source editor to preview | 771.2 | 100 | yes | 757.4 | 790.5 | 15 % | 24 | yes |

A difference smaller than the repeat margin is noise (margins set by the campaigns of 2026-12-22 23:25 UTC and 2026-12-22 23:55 UTC at 1a162bdc).

Machine: AMD Ryzen 7 7800X3D 8-Core Processor (16 logical processors), 31 GB, Windows 11 Home (10.0.26200).

Versions: VS Code 1.151.1, Electron 43.8.13, extension host Node 24.22.3, system Node 24.22.2, extension 1.18.0, PlantUML JAR false.

Thresholds are information: a figure over one never fails the command.

## Document chunks

1968876 bytes, 32083 lines, 0 threads; 3 launch(es); SHA-256 23841ba220d12706.

| figure (ms) | threshold | median | p95 | samples | over |
|---|---|---|---|---|---|
| keystroke in source editor to preview | 100 | 313.8 | 1080.1 | 24 | yes |

Full page document assignments during each journey, per launch (information, never a failure).

| journey | per launch | total |
|---|---|---|
| live | 0, 0, 0 | 0 |

Content patches: host gaps in ms, median / max (post to receipt; delivery, from the start of the delivery wait; receipt to ready).

| journey | patches | post to receipt | delivery | receipt to ready | receipt before ready | ready over 2 s without an earlier receipt | delivery over 2000 ms | no receipt | no ready |
|---|---|---|---|---|---|---|---|---|---|
| live | 24 | 1.2 / 187.3 | 1.2 / 187.3 | 10.6 / 147.6 | 24 | 0 | 0 | 0 | 0 |

Memory after opening (median of the launches); a threshold applies to growth only, see the session.

| extension host RSS (MB) | host heap (MB) | webview JS heap (MB) | webview elements | DOM nodes | renderer processes (MB) |
|---|---|---|---|---|---|
| 357 | 132.3 | 7 | 10310 | 30326 | 894.6 |

Child processes seen: conhost.exe, copilot-runtime.exe.

| journey | CPU while it runs (percent of one core) |
|---|---|
| live | renderer 14.1, extension host 14, main 6.7, code other 5.4, gpu 0.7, utility 0.5 |

## Document 2m

2026526 bytes, 15415 lines, 400 threads; 3 launch(es); SHA-256 36efa232286750ea.

| figure (ms) | threshold | median | p95 | samples | over |
|---|---|---|---|---|---|
| keystroke in source editor to preview | 100 | 771.2 | 909.8 | 24 | yes |

Full page document assignments during each journey, per launch (information, never a failure).

| journey | per launch | total |
|---|---|---|
| live | 0, 0, 0 | 0 |

Content patches: host gaps in ms, median / max (post to receipt; delivery, from the start of the delivery wait; receipt to ready).

| journey | patches | post to receipt | delivery | receipt to ready | receipt before ready | ready over 2 s without an earlier receipt | delivery over 2000 ms | no receipt | no ready |
|---|---|---|---|---|---|---|---|---|---|
| live | 24 | 1.3 / 120 | 1.3 / 120 | 14 / 166.7 | 24 | 0 | 0 | 0 | 0 |

Memory after opening (median of the launches); a threshold applies to growth only, see the session.

| extension host RSS (MB) | host heap (MB) | webview JS heap (MB) | webview elements | DOM nodes | renderer processes (MB) |
|---|---|---|---|---|---|
| 335.2 | 144.2 | 65.6 | 62449 | 180856 | 1099.1 |

Child processes seen: conhost.exe, copilot-runtime.exe.

| journey | CPU while it runs (percent of one core) |
|---|---|
| live | renderer 22.2, extension host 15.1, main 14.1, code other 5.1, gpu 0.8, utility 0.1 |

## Launches

| launch | exit | seconds | waited for a quiet machine (s) | load before (%) | load after (%) | noisy | cut by the budget |
|---|---|---|---|---|---|---|---|
| chunks-1 | 0 | 65 | 91 | 17 | 25 | no | no |
| chunks-2 | 0 | 99 | 120 | 100 | 100 | yes | no |
| chunks-3 | 0 | 64 | 120 | 100 | 46 | yes | no |
| 2m-1 | 0 | 114 | 111 | 32 | 21 | yes | no |
| 2m-2 | 0 | 117 | 31 | 26 | 45 | yes | no |
| 2m-3 | 0 | 114 | 31 | 15 | 21 | no | no |
