# Performance campaign

Commit `50b826b567b9c4b2c20839a417cbfafa92bee225`, started 2026-12-22T22:14:29.049Z.

Machine: AMD Ryzen 7 7800X3D 8-Core Processor (16 logical processors), 31 GB, Windows 11 Home (10.0.26200).

Versions: VS Code 1.151.1, Electron 43.8.13, extension host Node 24.22.3, system Node 24.24.0, extension 1.18.0, PlantUML JAR false.

Thresholds are information: a figure over one never fails the command.

## Document 2m

2026526 bytes, 15415 lines, 400 threads; 3 launch(es); SHA-256 36efa232286750ea.

| figure (ms) | threshold | median | p95 | samples | over |
|---|---|---|---|---|---|
| Comment button to compose box | 100 | 20.9 | 24.7 | 15 |  |
| Save to highlight (comment creation) | 500 | 936.4 | 2036.7 | 15 | yes |
| thread first action (move into the document) to the reply shown | 500 | 2726.7 | 2972.5 | 9 | yes |
| thread Reply to the reply shown | 500 | 625.2 | 786.5 | 9 | yes |
| thread Resolve to the resolved state shown | 500 | 299.5 | 405.1 | 9 |  |
| thread Reopen to the open state shown | 500 | 80 | 89.8 | 9 |  |
| thread Delete to the thread gone | 500 | 1459.2 | 1857.4 | 9 | yes |

Full page document assignments during each journey, per launch (information, never a failure).

| journey | per launch | total |
|---|---|---|
| comment | 0, 0, 0 | 0 |
| thread | 0, 0, 0 | 0 |

Thread updates that fell back to a render during each journey, per launch (information, never a failure).

| journey | per launch | total |
|---|---|---|
| comment | 0, 0, 0 | 0 |

Memory after opening (median of the launches); a threshold applies to growth only, see the session.

| extension host RSS (MB) | host heap (MB) | webview JS heap (MB) | webview elements | DOM nodes | renderer processes (MB) |
|---|---|---|---|---|---|
| 333.3 | 143.6 | 66.5 | 62449 | 182265 | 1167.6 |

Child processes seen: conhost.exe, copilot-runtime.exe.

| journey | CPU while it runs (percent of one core) |
|---|---|
| comment | extension host 31, renderer 21.7, code other 3.8, gpu 2.4, main 1.4 |

## Document 500k

507387 bytes, 3869 lines, 100 threads; 3 launch(es); SHA-256 86725b6a8ce9d87d.

| figure (ms) | threshold | median | p95 | samples | over |
|---|---|---|---|---|---|
| Comment button to compose box | 100 | 7.9 | 16 | 15 |  |
| Save to highlight (comment creation) | 500 | 262.7 | 813.8 | 15 |  |
| thread first action (move into the document) to the reply shown | 500 | 471.9 | 820 | 9 |  |
| thread Reply to the reply shown | 500 | 152.9 | 198.7 | 9 |  |
| thread Resolve to the resolved state shown | 500 | 82.8 | 100.2 | 9 |  |
| thread Reopen to the open state shown | 500 | 25.2 | 26.3 | 9 |  |
| thread Delete to the thread gone | 500 | 358.8 | 469.3 | 9 |  |

Full page document assignments during each journey, per launch (information, never a failure).

| journey | per launch | total |
|---|---|---|
| comment | 0, 0, 0 | 0 |
| thread | 0, 0, 0 | 0 |

Thread updates that fell back to a render during each journey, per launch (information, never a failure).

| journey | per launch | total |
|---|---|---|
| comment | 0, 0, 0 | 0 |

Memory after opening (median of the launches); a threshold applies to growth only, see the session.

| extension host RSS (MB) | host heap (MB) | webview JS heap (MB) | webview elements | DOM nodes | renderer processes (MB) |
|---|---|---|---|---|---|
| 377.4 | 110.7 | 48.9 | 15728 | 46160 | 953 |

Child processes seen: conhost.exe, copilot-runtime.exe.

| journey | CPU while it runs (percent of one core) |
|---|---|
| comment | extension host 14.9, renderer 11.4, gpu 3.1, main 1.9, code other 1.4, utility 0.9 |

## Launches

| launch | exit | seconds | waited for a quiet machine (s) | load before (%) | load after (%) |
|---|---|---|---|---|---|
| 2m-1 | 0 | 206 | 21 | 3 | 21 |
| 2m-2 | 0 | 181 | 21 | 2 | 14 |
| 2m-3 | 0 | 194 | 51 | 2 | 15 |
| 500k-1 | 0 | 104 | 51 | 7 | 14 |
| 500k-2 | 0 | 104 | 21 | 3 | 19 |
| 500k-3 | 0 | 104 | 21 | 3 | 14 |
