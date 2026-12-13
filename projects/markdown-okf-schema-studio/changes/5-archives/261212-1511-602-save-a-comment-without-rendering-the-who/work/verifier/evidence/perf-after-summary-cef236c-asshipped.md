# Performance campaign

Commit `cef236c70fe383f87b70a305d40f1c3a0953c59d`, started 2026-12-12T14:17:22.937Z.

Machine: AMD Ryzen 7 7800X3D 8-Core Processor (16 logical processors), 31 GB, Windows 11 Home (10.0.26200).

Versions: VS Code 1.150.0, Electron 43.8.13, extension host Node 24.22.3, system Node 24.22.2, extension 1.16.0, PlantUML JAR false.

Thresholds are information: a figure over one never fails the command.

## Document 500k

507387 bytes, 3869 lines, 100 threads; 3 launch(es); SHA-256 86725b6a8ce9d87d.

| figure (ms) | threshold | median | p95 | samples | over |
|---|---|---|---|---|---|
| Comment button to compose box | 100 | 101.6 | 149.4 | 15 | yes |
| Save to highlight (comment creation) | 500 | 875.1 | 1467.2 | 15 | yes |

Full page document assignments during each journey, per launch (information, never a failure).

| journey | per launch | total |
|---|---|---|
| comment | 0, 0, 0 | 0 |

Memory after opening (median of the launches); a threshold applies to growth only, see the session.

| extension host RSS (MB) | host heap (MB) | webview JS heap (MB) | webview elements | DOM nodes | renderer processes (MB) |
|---|---|---|---|---|---|
| 394 | 106.5 | 48.8 | 15728 | 46160 | 921.3 |

Child processes seen: conhost.exe, copilot-runtime.exe.

| journey | CPU while it runs (percent of one core) |
|---|---|
| comment | extension host 27, renderer 16.3, gpu 2.8, main 1.5, code other 1.3, utility 0.7 |

## Document 2m

2026526 bytes, 15415 lines, 400 threads; 3 launch(es); SHA-256 36efa232286750ea.

| figure (ms) | threshold | median | p95 | samples | over |
|---|---|---|---|---|---|
| Comment button to compose box | 100 | 420.4 | 542 | 15 | yes |
| Save to highlight (comment creation) | 500 | 4110.6 | 6979.8 | 15 | yes |

Full page document assignments during each journey, per launch (information, never a failure).

| journey | per launch | total |
|---|---|---|
| comment | 0, 0, 0 | 0 |

Memory after opening (median of the launches); a threshold applies to growth only, see the session.

| extension host RSS (MB) | host heap (MB) | webview JS heap (MB) | webview elements | DOM nodes | renderer processes (MB) |
|---|---|---|---|---|---|
| 439.1 | 130.5 | 66.4 | 62449 | 182265 | 1379.9 |

Child processes seen: conhost.exe, copilot-runtime.exe.

| journey | CPU while it runs (percent of one core) |
|---|---|
| comment | extension host 55.5, renderer 32.3, main 17.9, code other 2.8, gpu 1.6, utility 0.4 |

## Document comments

1992900 bytes, 15227 lines, 400 threads; 3 launch(es); SHA-256 4ba3bce9b2ffc413.

| figure (ms) | threshold | median | p95 | samples | over |
|---|---|---|---|---|---|
| Comment button to compose box | 100 | 132.1 | 181.5 | 15 | yes |
| Save to highlight (comment creation) | 500 | 2962.4 | 3751.5 | 15 | yes |

Full page document assignments during each journey, per launch (information, never a failure).

| journey | per launch | total |
|---|---|---|
| comment | 0, 0, 0 | 0 |

Memory after opening (median of the launches); a threshold applies to growth only, see the session.

| extension host RSS (MB) | host heap (MB) | webview JS heap (MB) | webview elements | DOM nodes | renderer processes (MB) |
|---|---|---|---|---|---|
| 410.1 | 127.2 | 9 | 24317 | 75947 | 1118.5 |

Child processes seen: conhost.exe, copilot-runtime.exe.

| journey | CPU while it runs (percent of one core) |
|---|---|
| comment | extension host 48.1, renderer 26.5, code other 2.8, gpu 1.7, main 1.1, utility 0.6 |

## Launches

| launch | exit | seconds | waited for a quiet machine (s) | load before (%) | load after (%) |
|---|---|---|---|---|---|
| 500k-1 | 0 | 43 | 31 | 2 | 3 |
| 500k-2 | 0 | 43 | 21 | 3 | 3 |
| 500k-3 | 0 | 43 | 21 | 3 | 4 |
| 2m-1 | 0 | 74 | 41 | 13 | 3 |
| 2m-2 | 0 | 69 | 21 | 2 | 31 |
| 2m-3 | 0 | 141 | 21 | 4 | 3 |
| comments-1 | 0 | 55 | 141 | 8 | 28 |
| comments-2 | 0 | 55 | 21 | 5 | 4 |
| comments-3 | 0 | 54 | 41 | 5 | 8 |
