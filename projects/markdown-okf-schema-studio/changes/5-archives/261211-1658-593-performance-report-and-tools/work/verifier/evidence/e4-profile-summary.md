# Performance campaign

Commit `c2f9f0e8ab7bcc10360e0481455fe2f17970a368`, started 2026-12-11T12:50:15.315Z.

Machine: AMD Ryzen 7 7800X3D 8-Core Processor (16 logical processors), 31 GB, Windows 11 Home (10.0.26200).

Versions: VS Code 1.150.0, Electron 43.8.13, extension host Node 24.22.3, system Node 24.22.2, extension 1.16.0, PlantUML JAR false.

Thresholds are information: a figure over one never fails the command.

## Document 500k

507387 bytes, 3869 lines, 100 threads; 1 launch(es); SHA-256 86725b6a8ce9d87d.

| figure (ms) | threshold | median | p95 | samples | over |
|---|---|---|---|---|---|
| Comment button to compose box | 100 | 105.6 | 114 | 5 | yes |
| Save to highlight (comment creation) | 500 | 1664.6 | 2487 | 5 | yes |

Memory after opening (median of the launches); a threshold applies to growth only, see the session.

| extension host RSS (MB) | host heap (MB) | webview JS heap (MB) | webview elements | DOM nodes | renderer processes (MB) |
|---|---|---|---|---|---|
| 376.2 | 106.6 | 48.6 | 15728 | 46160 | 926.4 |

Child processes seen: conhost.exe, copilot-runtime.exe.

| journey | CPU while it runs (percent of one core) |
|---|---|
| comment | extension host 28.7, renderer 15, gpu 2.4, main 1.2, code other 1.2, utility 0.2 |

## CPU profiles of 500k

Self time of the hottest functions; the whole list is in the JSON.

- comment: host: post (node:inspector:115:7) 193 ms; y (extension.js:199:27943) 135 ms; (garbage collector) (native) 97 ms. Preview: (anonymous) (index.html:64:16) 691 ms; getBoundingClientRect (native) 45 ms; Go (preview.js:107:647) 28 ms.

## Launches

| launch | exit | seconds | waited for a quiet machine (s) | load before (%) | load after (%) |
|---|---|---|---|---|---|
| 500k-1 | 0 | 49 | 21 | 26 | 16 |
| profile-500k | 0 | 24 | 31 | 3 | 9 |
