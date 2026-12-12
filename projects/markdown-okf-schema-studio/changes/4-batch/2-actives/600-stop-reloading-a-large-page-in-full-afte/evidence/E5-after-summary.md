# Performance campaign

Commit `2e9abc3e5ec2b6c9218de69f9f260eca011d115f` (with uncommitted changes), started 2026-12-12T03:17:17.937Z.

Machine: AMD Ryzen 7 7800X3D 8-Core Processor (16 logical processors), 31 GB, Windows 11 Home (10.0.26200).

Versions: VS Code 1.150.0, Electron 43.8.13, extension host Node 24.22.3, system Node 24.22.2, extension 1.16.0, PlantUML JAR false.

Thresholds are information: a figure over one never fails the command.

## Document 2m

2026526 bytes, 15415 lines, 400 threads; 3 launch(es); SHA-256 36efa232286750ea.

| figure (ms) | threshold | median | p95 | samples | over |
|---|---|---|---|---|---|
| edit-mode toggle | 100 | 708 | 1887 | 6 | yes |
| block open (click to editor) | 100 | 1038.9 | 1185.7 | 9 | yes |
| keystroke in preview editor | 100 | 70.3 | 87.6 | 135 |  |
| block commit to re-rendered | 500 | 6371.2 | 7187.2 | 9 | yes |
| keystroke in source editor to preview | 100 | 2751.6 | 2853.8 | 24 | yes |

Full page document assignments during each journey, per launch (information, never a failure).

| journey | per launch | total |
|---|---|---|
| type | 0, 0, 0 | 0 |
| live | 0, 0, 0 | 0 |

Content patches: host gaps in ms, median / max (post to receipt; delivery, from the start of the delivery wait; receipt to ready).

| journey | patches | post to receipt | delivery | receipt to ready | receipt before ready | ready over 2 s without an earlier receipt | delivery over 2000 ms | no receipt | no ready |
|---|---|---|---|---|---|---|---|---|---|
| type | 9 | 65.8 / 468.6 | 65.8 / 468.6 | 4120 / 5262.6 | 9 | 0 | 0 | 0 | 0 |
| live | 24 | 61.2 / 437.5 | 61.2 / 437.5 | 378.5 / 566.5 | 24 | 0 | 0 | 0 | 0 |

Memory after opening (median of the launches); a threshold applies to growth only, see the session.

| extension host RSS (MB) | host heap (MB) | webview JS heap (MB) | webview elements | DOM nodes | renderer processes (MB) |
|---|---|---|---|---|---|
| 436.7 | 134.2 | 66.1 | 62449 | 182265 | 1398.8 |

Child processes seen: conhost.exe, copilot-runtime.exe.

| journey | CPU while it runs (percent of one core) |
|---|---|
| type | renderer 47.7, extension host 15.3, code other 7.2, gpu 0.9, main 0.6 |
| live | extension host 51.8, renderer 23.2, code other 3.1, gpu 0.5, main 0.1 |

## Launches

| launch | exit | seconds | waited for a quiet machine (s) | load before (%) | load after (%) |
|---|---|---|---|---|---|
| 2m-1 | 0 | 124 | 21 | 2 | 2 |
| 2m-2 | 0 | 128 | 21 | 3 | 2 |
| 2m-3 | 0 | 121 | 21 | 7 | 3 |
