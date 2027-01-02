# Performance campaign

Commit `b25bc32e246e87be9db095bb6e24e6c27063eb17`, started 2026-12-22T19:17:31.024Z.

Machine: AMD Ryzen 7 7800X3D 8-Core Processor (16 logical processors), 31 GB, Windows 11 Home (10.0.26200).

Versions: VS Code 1.151.1, Electron 43.8.13, extension host Node 24.22.3, system Node 24.22.2, extension 1.18.0, PlantUML JAR false.

Thresholds are information: a figure over one never fails the command.

## Document 2m

2026526 bytes, 15415 lines, 400 threads; 3 launch(es); SHA-256 36efa232286750ea.

| figure (ms) | threshold | median | p95 | samples | over |
|---|---|---|---|---|---|
| Comment button to compose box | 100 | 213 | 241.4 | 15 | yes |
| Save to highlight (comment creation) | 500 | 1730.2 | 2295.7 | 15 | yes |
| thread first action (move into the document) to the reply shown | 500 | 2849.4 | 5187.6 | 9 | yes |
| thread Reply to the reply shown | 500 | 677.7 | 1478.3 | 9 | yes |
| thread Resolve to the resolved state shown | 500 | 362.7 | 849.4 | 9 |  |
| thread Reopen to the open state shown | 500 | 102.2 | 244.9 | 9 |  |
| thread Delete to the thread gone | 500 | 1741.9 | 2584.3 | 9 | yes |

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
| 335.1 | 143.7 | 66.6 | 62449 | 182265 | 1168.7 |

Child processes seen: conhost.exe, copilot-runtime.exe.

| journey | CPU while it runs (percent of one core) |
|---|---|
| comment | renderer 32.8, extension host 28.4, code other 4, gpu 2.5, main 1.7, utility 0.1 |

## Document 500k

507387 bytes, 3869 lines, 100 threads; 3 launch(es); SHA-256 86725b6a8ce9d87d.

| figure (ms) | threshold | median | p95 | samples | over |
|---|---|---|---|---|---|
| Comment button to compose box | 100 | 57.2 | 98.6 | 15 |  |
| Save to highlight (comment creation) | 500 | 321.8 | 788.2 | 15 |  |
| thread first action (move into the document) to the reply shown | 500 | 771.3 | 1432.6 | 9 | yes |
| thread Reply to the reply shown | 500 | 162.5 | 351.6 | 9 |  |
| thread Resolve to the resolved state shown | 500 | 96.3 | 138.6 | 9 |  |
| thread Reopen to the open state shown | 500 | 26.5 | 35.9 | 9 |  |
| thread Delete to the thread gone | 500 | 410.1 | 569.4 | 9 |  |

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
| 374.3 | 110.6 | 49 | 15728 | 46160 | 927.1 |

Child processes seen: conhost.exe, copilot-runtime.exe.

| journey | CPU while it runs (percent of one core) |
|---|---|
| comment | renderer 18, extension host 15.6, gpu 3.6, main 2, code other 1.4, utility 0.6 |

## Launches

| launch | exit | seconds | waited for a quiet machine (s) | load before (%) | load after (%) |
|---|---|---|---|---|---|
| 2m-1 | 0 | 195 | 21 | 3 | 11 |
| 2m-2 | 0 | 205 | 21 | 2 | 23 |
| 2m-3 | 0 | 199 | 818 | 17 | 25 |
| 500k-1 | 0 | 107 | 111 | 20 | 15 |
| 500k-2 | 0 | 108 | 564 | 22 | 51 |
| 500k-3 | 0 | 120 | 131 | 12 | 38 |
