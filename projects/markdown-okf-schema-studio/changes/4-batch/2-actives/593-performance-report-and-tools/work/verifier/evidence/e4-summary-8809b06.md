# Performance campaign

Commit `8809b0677f5eef8beee7aa74fefa1506272c8503`, started 2026-12-11T13:43:44.487Z.

Machine: AMD Ryzen 7 7800X3D 8-Core Processor (16 logical processors), 31 GB, Windows 11 Home (10.0.26200).

Versions: VS Code 1.150.0, Electron 43.8.13, extension host Node 24.22.3, system Node 24.22.2, extension 1.16.0, PlantUML JAR false.

Thresholds are information: a figure over one never fails the command.

## Document 500k

507387 bytes, 3869 lines, 100 threads; 3 launch(es); SHA-256 86725b6a8ce9d87d.

| figure (ms) | threshold | median | p95 | samples | over |
|---|---|---|---|---|---|
| Comment button to compose box | 100 | 114.9 | 198 | 15 | yes |
| Save to highlight (comment creation) | 500 | 1715.4 | 2820.2 | 15 | yes |

Memory after opening (median of the launches); a threshold applies to growth only, see the session.

| extension host RSS (MB) | host heap (MB) | webview JS heap (MB) | webview elements | DOM nodes | renderer processes (MB) |
|---|---|---|---|---|---|
| 380.2 | 106.6 | 48.7 | 15728 | 46160 | 916.2 |

Child processes seen: conhost.exe, copilot-runtime.exe.

| journey | CPU while it runs (percent of one core) |
|---|---|
| comment | extension host 29.9, renderer 17.3, gpu 2.3, main 1.5, code other 0.9, utility 0.4 |

## Launches

| launch | exit | seconds | waited for a quiet machine (s) | load before (%) | load after (%) |
|---|---|---|---|---|---|
| 500k-1 | 0 | 60 | 480 | 11 | 10 |
| 500k-2 | 0 | 48 | 71 | 8 | 8 |
| 500k-3 | 0 | 50 | 21 | 13 | 8 |
