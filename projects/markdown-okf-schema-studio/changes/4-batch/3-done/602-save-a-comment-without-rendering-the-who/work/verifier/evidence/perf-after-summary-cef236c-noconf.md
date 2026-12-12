# Performance campaign

Commit `cef236c70fe383f87b70a305d40f1c3a0953c59d` (with uncommitted changes), started 2026-12-12T14:33:47.745Z.

Machine: AMD Ryzen 7 7800X3D 8-Core Processor (16 logical processors), 31 GB, Windows 11 Home (10.0.26200).

Versions: VS Code 1.150.0, Electron 43.8.13, extension host Node 24.22.3, system Node 24.22.2, extension 1.16.0, PlantUML JAR false.

Thresholds are information: a figure over one never fails the command.

## Document 500k

507387 bytes, 3869 lines, 100 threads; 3 launch(es); SHA-256 86725b6a8ce9d87d.

| figure (ms) | threshold | median | p95 | samples | over |
|---|---|---|---|---|---|
| Comment button to compose box | 100 | 102.6 | 133.5 | 15 | yes |
| Save to highlight (comment creation) | 500 | 427.8 | 934.8 | 15 |  |

Full page document assignments during each journey, per launch (information, never a failure).

| journey | per launch | total |
|---|---|---|
| comment | 0, 0, 0 | 0 |

Memory after opening (median of the launches); a threshold applies to growth only, see the session.

| extension host RSS (MB) | host heap (MB) | webview JS heap (MB) | webview elements | DOM nodes | renderer processes (MB) |
|---|---|---|---|---|---|
| 377.8 | 106.5 | 48.7 | 15728 | 46160 | 917.6 |

Child processes seen: conhost.exe, copilot-runtime.exe.

| journey | CPU while it runs (percent of one core) |
|---|---|
| comment | extension host 20.7, renderer 14.4, gpu 3.2, main 1.6, code other 1.1, utility 0.8 |

## Document 2m

2026526 bytes, 15415 lines, 400 threads; 3 launch(es); SHA-256 36efa232286750ea.

| figure (ms) | threshold | median | p95 | samples | over |
|---|---|---|---|---|---|
| Comment button to compose box | 100 | 401.5 | 462.8 | 15 | yes |
| Save to highlight (comment creation) | 500 | 1577.7 | 3446.4 | 15 | yes |

Full page document assignments during each journey, per launch (information, never a failure).

| journey | per launch | total |
|---|---|---|
| comment | 0, 0, 0 | 0 |

Memory after opening (median of the launches); a threshold applies to growth only, see the session.

| extension host RSS (MB) | host heap (MB) | webview JS heap (MB) | webview elements | DOM nodes | renderer processes (MB) |
|---|---|---|---|---|---|
| 446.6 | 130.4 | 66.2 | 62449 | 182265 | 1397.3 |

Child processes seen: conhost.exe, copilot-runtime.exe.

| journey | CPU while it runs (percent of one core) |
|---|---|
| comment | extension host 46.3, renderer 24, code other 3.7, gpu 2.4, main 1, utility 0.4 |

## Document comments

1992900 bytes, 15227 lines, 400 threads; 3 launch(es); SHA-256 4ba3bce9b2ffc413.

| figure (ms) | threshold | median | p95 | samples | over |
|---|---|---|---|---|---|
| Comment button to compose box | 100 | 131 | 157.4 | 15 | yes |
| Save to highlight (comment creation) | 500 | 1168.3 | 2021.4 | 15 | yes |

Full page document assignments during each journey, per launch (information, never a failure).

| journey | per launch | total |
|---|---|---|
| comment | 0, 0, 0 | 0 |

Memory after opening (median of the launches); a threshold applies to growth only, see the session.

| extension host RSS (MB) | host heap (MB) | webview JS heap (MB) | webview elements | DOM nodes | renderer processes (MB) |
|---|---|---|---|---|---|
| 410 | 127.4 | 9.1 | 24317 | 75947 | 1092.1 |

Child processes seen: conhost.exe, copilot-runtime.exe.

| journey | CPU while it runs (percent of one core) |
|---|---|
| comment | extension host 39.9, renderer 17.4, code other 3.1, gpu 1.9, main 1.5, utility 0.7 |

## Launches

| launch | exit | seconds | waited for a quiet machine (s) | load before (%) | load after (%) |
|---|---|---|---|---|---|
| 500k-1 | 0 | 41 | 51 | 3 | 3 |
| 500k-2 | 0 | 41 | 21 | 6 | 16 |
| 500k-3 | 0 | 41 | 21 | 4 | 13 |
| 2m-1 | 0 | 60 | 21 | 4 | 3 |
| 2m-2 | 0 | 66 | 41 | 6 | 24 |
| 2m-3 | 0 | 59 | 81 | 4 | 19 |
| comments-1 | 0 | 46 | 51 | 4 | 4 |
| comments-2 | 0 | 46 | 21 | 6 | 8 |
| comments-3 | 0 | 46 | 21 | 5 | 6 |
