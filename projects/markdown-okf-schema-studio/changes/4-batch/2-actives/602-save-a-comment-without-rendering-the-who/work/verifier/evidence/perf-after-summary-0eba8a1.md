# Performance campaign

Commit `0eba8a1fe983a08c4a89abf5e447f09784873690`, started 2026-12-12T12:24:11.036Z.

Machine: AMD Ryzen 7 7800X3D 8-Core Processor (16 logical processors), 31 GB, Windows 11 Home (10.0.26200).

Versions: VS Code 1.150.0, Electron 43.8.13, extension host Node 24.22.3, system Node 24.22.2, extension 1.16.0, PlantUML JAR false.

Thresholds are information: a figure over one never fails the command.

## Document 500k

507387 bytes, 3869 lines, 100 threads; 3 launch(es); SHA-256 86725b6a8ce9d87d.

| figure (ms) | threshold | median | p95 | samples | over |
|---|---|---|---|---|---|
| Comment button to compose box | 100 | 104 | 139.3 | 15 | yes |
| Save to highlight (comment creation) | 500 | 1317.2 | 2406.5 | 15 | yes |

Full page document assignments during each journey, per launch (information, never a failure).

| journey | per launch | total |
|---|---|---|
| comment | 0, 0, 0 | 0 |

Memory after opening (median of the launches); a threshold applies to growth only, see the session.

| extension host RSS (MB) | host heap (MB) | webview JS heap (MB) | webview elements | DOM nodes | renderer processes (MB) |
|---|---|---|---|---|---|
| 385.6 | 106.5 | 48.7 | 15728 | 46160 | 917 |

Child processes seen: conhost.exe, copilot-runtime.exe.

| journey | CPU while it runs (percent of one core) |
|---|---|
| comment | extension host 26.5, renderer 16, gpu 2.8, main 1.6, code other 1, utility 0.4 |

## Document 2m

2026526 bytes, 15415 lines, 400 threads; 3 launch(es); SHA-256 36efa232286750ea.

| figure (ms) | threshold | median | p95 | samples | over |
|---|---|---|---|---|---|
| Comment button to compose box | 100 | 411.3 | 507.2 | 15 | yes |
| Save to highlight (comment creation) | 500 | 4570.5 | 5740.9 | 15 | yes |

Full page document assignments during each journey, per launch (information, never a failure).

| journey | per launch | total |
|---|---|---|
| comment | 0, 0, 0 | 0 |

Memory after opening (median of the launches); a threshold applies to growth only, see the session.

| extension host RSS (MB) | host heap (MB) | webview JS heap (MB) | webview elements | DOM nodes | renderer processes (MB) |
|---|---|---|---|---|---|
| 431.3 | 130.4 | 66.1 | 62449 | 182265 | 1406.7 |

Child processes seen: conhost.exe, copilot-runtime.exe.

| journey | CPU while it runs (percent of one core) |
|---|---|
| comment | extension host 53.5, renderer 29.9, code other 3.1, gpu 1.8, main 1.1, utility 0.7 |

## Document comments

1992900 bytes, 15227 lines, 400 threads; 3 launch(es); SHA-256 4ba3bce9b2ffc413.

| figure (ms) | threshold | median | p95 | samples | over |
|---|---|---|---|---|---|
| Comment button to compose box | 100 | 131.4 | 154.8 | 15 | yes |
| Save to highlight (comment creation) | 500 | 3394.6 | 3856.7 | 15 | yes |

Full page document assignments during each journey, per launch (information, never a failure).

| journey | per launch | total |
|---|---|---|
| comment | 0, 0, 0 | 0 |

Memory after opening (median of the launches); a threshold applies to growth only, see the session.

| extension host RSS (MB) | host heap (MB) | webview JS heap (MB) | webview elements | DOM nodes | renderer processes (MB) |
|---|---|---|---|---|---|
| 411.2 | 127.2 | 9.1 | 24317 | 75947 | 1116 |

Child processes seen: conhost.exe, copilot-runtime.exe.

| journey | CPU while it runs (percent of one core) |
|---|---|
| comment | extension host 45.5, renderer 22.9, code other 2.2, gpu 1.6, main 1, utility 0.5 |

## Launches

| launch | exit | seconds | waited for a quiet machine (s) | load before (%) | load after (%) |
|---|---|---|---|---|---|
| 500k-1 | 0 | 47 | 31 | 4 | 4 |
| 500k-2 | 0 | 46 | 21 | 3 | 3 |
| 500k-3 | 0 | 46 | 21 | 13 | 3 |
| 2m-1 | 0 | 73 | 51 | 15 | 4 |
| 2m-2 | 0 | 73 | 21 | 2 | 4 |
| 2m-3 | 0 | 73 | 21 | 1 | 3 |
| comments-1 | 0 | 56 | 91 | 14 | 7 |
| comments-2 | 0 | 57 | 21 | 5 | 3 |
| comments-3 | 0 | 56 | 21 | 3 | 4 |
