# Performance campaign

Commit `c09fbf1fa6d6c79b376f358b43f037a11214cc54`, started 2026-12-11T15:14:15.283Z.

Machine: AMD Ryzen 7 7800X3D 8-Core Processor (16 logical processors), 31 GB, Windows 11 Home (10.0.26200).

Versions: VS Code 1.150.0, Electron 43.8.13, extension host Node 24.22.3, system Node 24.22.2, extension 1.16.0, PlantUML JAR false.

Thresholds are information: a figure over one never fails the command.

## Document 500k

507387 bytes, 3869 lines, 100 threads; 1 launch(es); SHA-256 86725b6a8ce9d87d.

| figure (ms) | threshold | median | p95 | samples | over |
|---|---|---|---|---|---|
| Comment button to compose box | 100 | 106 | 118.1 | 5 | yes |
| Save to highlight (comment creation) | 500 | 1720 | 2677.7 | 5 | yes |

Memory after opening (median of the launches); a threshold applies to growth only, see the session.

| extension host RSS (MB) | host heap (MB) | webview JS heap (MB) | webview elements | DOM nodes | renderer processes (MB) |
|---|---|---|---|---|---|
| 387.2 | 106.6 | 48.8 | 15728 | 46160 | 915.9 |

Child processes seen: conhost.exe, copilot-runtime.exe.

| journey | CPU while it runs (percent of one core) |
|---|---|
| comment | extension host 30.8, renderer 17.2, gpu 3, main 1.8, code other 1.4, utility 0.2 |

## CPU profiles of 500k

Self time of the hottest functions; the whole list is in the JSON.

- comment: host: post (node:inspector:115:7) 307 ms; y (extension.js:199:27943) 129 ms; (garbage collector) (native) 129 ms. Preview: (anonymous) (index.html:64:16) 1019 ms; getBoundingClientRect (native) 46 ms; hasClass (preview.js:90:4566) 28 ms.

## Launches

| launch | exit | seconds | waited for a quiet machine (s) | load before (%) | load after (%) |
|---|---|---|---|---|---|
| 500k-1 | 0 | 49 | 21 | 20 | 68 |
| profile-500k | 0 | 29 | 61 | 4 | 100 |
