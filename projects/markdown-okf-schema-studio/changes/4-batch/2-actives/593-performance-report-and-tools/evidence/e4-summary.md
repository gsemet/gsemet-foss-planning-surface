# Performance campaign

Commit `c09fbf1fa6d6c79b376f358b43f037a11214cc54`, started 2026-12-11T15:05:13.424Z.

Machine: AMD Ryzen 7 7800X3D 8-Core Processor (16 logical processors), 31 GB, Windows 11 Home (10.0.26200).

Versions: VS Code 1.150.0, Electron 43.8.13, extension host Node 24.22.3, system Node 24.22.2, extension 1.16.0, PlantUML JAR false.

Thresholds are information: a figure over one never fails the command.

## Document 500k

507387 bytes, 3869 lines, 100 threads; 3 launch(es); SHA-256 86725b6a8ce9d87d.

| figure (ms) | threshold | median | p95 | samples | over |
|---|---|---|---|---|---|
| Comment button to compose box | 100 | 117.5 | 191.4 | 15 | yes |
| Save to highlight (comment creation) | 500 | 1687.9 | 2735.2 | 15 | yes |

Memory after opening (median of the launches); a threshold applies to growth only, see the session.

| extension host RSS (MB) | host heap (MB) | webview JS heap (MB) | webview elements | DOM nodes | renderer processes (MB) |
|---|---|---|---|---|---|
| 379 | 106.7 | 48.7 | 15728 | 46160 | 916.7 |

Child processes seen: conhost.exe, copilot-runtime.exe.

| journey | CPU while it runs (percent of one core) |
|---|---|
| comment | extension host 30.1, renderer 17.7, gpu 2.4, main 1.6, code other 0.9, utility 0.7 |

## Launches

| launch | exit | seconds | waited for a quiet machine (s) | load before (%) | load after (%) |
|---|---|---|---|---|---|
| 500k-1 | 0 | 56 | 204 | 9 | 21 |
| 500k-2 | 0 | 49 | 131 | 12 | 9 |
| 500k-3 | 0 | 51 | 21 | 31 | 10 |
