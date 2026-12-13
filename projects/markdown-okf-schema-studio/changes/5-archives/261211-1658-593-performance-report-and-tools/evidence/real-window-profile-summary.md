# Performance campaign

Commit `170f3d3d7b088c82eb21a7023def3e3a4933ba70` (with uncommitted changes), started 2026-12-11T11:04:21.674Z.

Machine: AMD Ryzen 7 7800X3D 8-Core Processor (16 logical processors), 31 GB, Windows 11 Home (10.0.26200).

Versions: VS Code 1.150.0, Electron 43.8.13, extension host Node 24.22.3, system Node 24.22.2, extension 1.16.0, PlantUML JAR false.

Thresholds are information: a figure over one never fails the command.

## Document 500k

507387 bytes, 3869 lines, 100 threads; 1 launch(es); SHA-256 86725b6a8ce9d87d.

| figure (ms) | threshold | median | p95 | samples | over |
|---|---|---|---|---|---|
| Comment button to compose box | 100 | 170.6 | 199.8 | 5 | yes |
| Save to highlight (comment creation) | 500 | 1797 | 2910.8 | 5 | yes |

Memory after opening (median of the launches); a threshold applies to growth only, see the session.

| extension host RSS (MB) | host heap (MB) | webview JS heap (MB) | webview elements | DOM nodes | renderer processes (MB) |
|---|---|---|---|---|---|
| 373.8 | 106.4 | 48.7 | 15728 | 46160 | 874.6 |

Child processes seen: conhost.exe, copilot-runtime.exe.

| journey | CPU while it runs (percent of one core) |
|---|---|
| comment | extension host 28.5, renderer 20.3, gpu 2.2, main 1.3, code other 1, utility 0.5 |

## CPU profiles of 500k

Self time of the hottest functions; the whole list is in the JSON.

- comment: host: (garbage collector) (native) 552 ms; post (node:inspector:115:7) 479 ms; wrapSafe (loader:1826:18) 461 ms. Preview: (anonymous) (index.html:64:16) 1115 ms; (garbage collector) (native) 138 ms; getBoundingClientRect (native) 92 ms.

## Launches

| launch | exit | seconds | waited for a quiet machine (s) | load before (%) | load after (%) |
|---|---|---|---|---|---|
| 500k-1 | 0 | 52 | 60 | 30 | 16 |
| profile-500k | 0 | 64 | 60 | 100 | 100 |
