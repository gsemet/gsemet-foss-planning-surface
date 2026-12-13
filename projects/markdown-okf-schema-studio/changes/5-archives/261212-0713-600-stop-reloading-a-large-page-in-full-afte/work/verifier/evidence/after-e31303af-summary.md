# Performance campaign

Commit `e31303af7722a79030453bc97ad10236a72d07ac`, started 2026-12-12T03:44:48.235Z.

Machine: AMD Ryzen 7 7800X3D 8-Core Processor (16 logical processors), 31 GB, Windows 11 Home (10.0.26200).

Versions: VS Code 1.150.0, Electron 43.8.13, extension host Node 24.22.3, system Node 24.22.2, extension 1.16.0, PlantUML JAR false.

Thresholds are information: a figure over one never fails the command.

## Document 2m

2026526 bytes, 15415 lines, 400 threads; 3 launch(es); SHA-256 36efa232286750ea.

| figure (ms) | threshold | median | p95 | samples | over |
|---|---|---|---|---|---|
| edit-mode toggle | 100 | 672.5 | 699 | 6 | yes |
| block open (click to editor) | 100 | 1100.3 | 1466.1 | 9 | yes |
| keystroke in preview editor | 100 | 70.4 | 88.4 | 135 |  |
| block commit to re-rendered | 500 | 5182.5 | 6718.4 | 9 | yes |
| keystroke in source editor to preview | 100 | 2836.4 | 3024.2 | 24 | yes |

Full page document assignments during each journey, per launch (information, never a failure).

| journey | per launch | total |
|---|---|---|
| type | 0, 0, 0 | 0 |
| live | 0, 0, 0 | 0 |

Content patches: host gaps in ms, median / max (post to receipt; delivery, from the start of the delivery wait; receipt to ready).

| journey | patches | post to receipt | delivery | receipt to ready | receipt before ready | ready over 2 s without an earlier receipt | delivery over 2000 ms | no receipt | no ready |
|---|---|---|---|---|---|---|---|---|---|
| type | 9 | 64.5 / 84.3 | 64.5 / 84.3 | 3182.7 / 4789.4 | 9 | 0 | 0 | 0 | 0 |
| live | 24 | 61 / 87 | 61 / 87 | 400.2 / 541.6 | 24 | 0 | 0 | 0 | 0 |

Memory after opening (median of the launches); a threshold applies to growth only, see the session.

| extension host RSS (MB) | host heap (MB) | webview JS heap (MB) | webview elements | DOM nodes | renderer processes (MB) |
|---|---|---|---|---|---|
| 433.7 | 130.2 | 66.1 | 62449 | 182265 | 1364.6 |

Child processes seen: conhost.exe, copilot-runtime.exe.

| journey | CPU while it runs (percent of one core) |
|---|---|
| type | renderer 30.4, extension host 10.9, code other 7.8 |
| live | extension host 48.8, renderer 22.5, code other 3, gpu 0.7, main 0.1, utility 0.1 |

## Launches

| launch | exit | seconds | waited for a quiet machine (s) | load before (%) | load after (%) |
|---|---|---|---|---|---|
| 2m-1 | 0 | 120 | 21 | 3 | 6 |
| 2m-2 | 0 | 120 | 21 | 2 | 4 |
| 2m-3 | 0 | 118 | 21 | 2 | 3 |
