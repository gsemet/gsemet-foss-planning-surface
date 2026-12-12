# Performance campaign

Commit `6d6a8df34dfc5a1561a56c4020134d1d48651783`, started 2026-12-12T08:43:32.761Z.

Machine: AMD Ryzen 7 7800X3D 8-Core Processor (16 logical processors), 31 GB, Windows 11 Home (10.0.26200).

Versions: VS Code 1.150.0, Electron 43.8.13, extension host Node 24.22.3, system Node 24.22.2, extension 1.16.0, PlantUML JAR false.

Thresholds are information: a figure over one never fails the command.

## Document 500k

507387 bytes, 3869 lines, 100 threads; 3 launch(es); SHA-256 86725b6a8ce9d87d.

| figure (ms) | threshold | median | p95 | samples | over |
|---|---|---|---|---|---|
| keystroke in source editor to preview | 100 | 970.7 | 1050.3 | 24 | yes |

Full page document assignments during each journey, per launch (information, never a failure).

| journey | per launch | total |
|---|---|---|
| live | 0, 0, 0 | 0 |

Content patches: host gaps in ms, median / max (post to receipt; delivery, from the start of the delivery wait; receipt to ready).

| journey | patches | post to receipt | delivery | receipt to ready | receipt before ready | ready over 2 s without an earlier receipt | delivery over 2000 ms | no receipt | no ready |
|---|---|---|---|---|---|---|---|---|---|
| live | 24 | 57.7 / 77.8 | 57.7 / 77.8 | 114.9 / 253.1 | 24 | 0 | 0 | 0 | 0 |

Memory after opening (median of the launches); a threshold applies to growth only, see the session.

| extension host RSS (MB) | host heap (MB) | webview JS heap (MB) | webview elements | DOM nodes | renderer processes (MB) |
|---|---|---|---|---|---|
| 397.2 | 113.6 | 49 | 41930 | 81763 | 1055.7 |

Child processes seen: conhost.exe, copilot-runtime.exe.

| journey | CPU while it runs (percent of one core) |
|---|---|
| live | extension host 23.3, renderer 12.5, code other 1.6, utility 0.5, main 0.3, gpu 0.3 |

## Launches

| launch | exit | seconds | waited for a quiet machine (s) | load before (%) | load after (%) |
|---|---|---|---|---|---|
| 500k-1 | 0 | 65 | 31 | 6 | 3 |
| 500k-2 | 0 | 65 | 21 | 3 | 3 |
| 500k-3 | 0 | 65 | 21 | 6 | 3 |
