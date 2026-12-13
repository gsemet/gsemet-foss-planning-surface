# Performance campaign

Commit `36a98abc039754a8731010edcef2fa1dd28e9437`, started 2026-12-12T12:05:13.729Z.

Machine: AMD Ryzen 7 7800X3D 8-Core Processor (16 logical processors), 31 GB, Windows 11 Home (10.0.26200).

Versions: VS Code 1.150.0, Electron 43.8.13, extension host Node 24.22.3, system Node 24.22.2, extension 1.16.0, PlantUML JAR false.

Thresholds are information: a figure over one never fails the command.

## Document 500k

507387 bytes, 3869 lines, 100 threads; 3 launch(es); SHA-256 86725b6a8ce9d87d.

| figure (ms) | threshold | median | p95 | samples | over |
|---|---|---|---|---|---|
| Comment button to compose box | 100 | 113.7 | 181.7 | 15 | yes |
| Save to highlight (comment creation) | 500 | 1579.6 | 2526.9 | 15 | yes |

Full page document assignments during each journey, per launch (information, never a failure).

| journey | per launch | total |
|---|---|---|
| comment | 0, 0, 0 | 0 |

Memory after opening (median of the launches); a threshold applies to growth only, see the session.

| extension host RSS (MB) | host heap (MB) | webview JS heap (MB) | webview elements | DOM nodes | renderer processes (MB) |
|---|---|---|---|---|---|
| 385.6 | 107.5 | 48.7 | 15728 | 46160 | 912.2 |

Child processes seen: conhost.exe, copilot-runtime.exe.

| journey | CPU while it runs (percent of one core) |
|---|---|
| comment | extension host 28.7, renderer 17.2, gpu 2.5, main 1.6, code other 0.8, utility 0.4 |

## Document 2m

2026526 bytes, 15415 lines, 400 threads; 3 launch(es); SHA-256 36efa232286750ea.

| figure (ms) | threshold | median | p95 | samples | over |
|---|---|---|---|---|---|
| Comment button to compose box | 100 | 410.9 | 527.5 | 15 | yes |
| Save to highlight (comment creation) | 500 | 5382.2 | 6324.3 | 15 | yes |

Full page document assignments during each journey, per launch (information, never a failure).

| journey | per launch | total |
|---|---|---|
| comment | 0, 0, 0 | 0 |

Memory after opening (median of the launches); a threshold applies to growth only, see the session.

| extension host RSS (MB) | host heap (MB) | webview JS heap (MB) | webview elements | DOM nodes | renderer processes (MB) |
|---|---|---|---|---|---|
| 442.6 | 132.7 | 66.1 | 62449 | 182265 | 1384 |

Child processes seen: conhost.exe, copilot-runtime.exe.

| journey | CPU while it runs (percent of one core) |
|---|---|
| comment | extension host 58.9, renderer 31.9, code other 2.8, gpu 1.8, main 0.9, utility 0.4 |

## Document comments

1992900 bytes, 15227 lines, 400 threads; 3 launch(es); SHA-256 4ba3bce9b2ffc413.

| figure (ms) | threshold | median | p95 | samples | over |
|---|---|---|---|---|---|
| Comment button to compose box | 100 | 130.9 | 142.8 | 15 | yes |
| Save to highlight (comment creation) | 500 | 3952.5 | 4340.7 | 15 | yes |

Full page document assignments during each journey, per launch (information, never a failure).

| journey | per launch | total |
|---|---|---|
| comment | 0, 0, 0 | 0 |

Memory after opening (median of the launches); a threshold applies to growth only, see the session.

| extension host RSS (MB) | host heap (MB) | webview JS heap (MB) | webview elements | DOM nodes | renderer processes (MB) |
|---|---|---|---|---|---|
| 412.7 | 130.1 | 9.1 | 24317 | 75947 | 1118.7 |

Child processes seen: conhost.exe, copilot-runtime.exe.

| journey | CPU while it runs (percent of one core) |
|---|---|
| comment | extension host 49.2, renderer 23.6, code other 2.6, gpu 1.3, main 0.9, utility 0.5 |

## Launches

| launch | exit | seconds | waited for a quiet machine (s) | load before (%) | load after (%) |
|---|---|---|---|---|---|
| 500k-1 | 0 | 55 | 21 | 3 | 9 |
| 500k-2 | 0 | 47 | 21 | 2 | 10 |
| 500k-3 | 0 | 47 | 21 | 7 | 12 |
| 2m-1 | 0 | 77 | 21 | 2 | 9 |
| 2m-2 | 0 | 78 | 21 | 13 | 6 |
| 2m-3 | 0 | 77 | 41 | 8 | 11 |
| comments-1 | 0 | 59 | 51 | 10 | 10 |
| comments-2 | 0 | 59 | 31 | 13 | 9 |
| comments-3 | 0 | 59 | 21 | 3 | 9 |
