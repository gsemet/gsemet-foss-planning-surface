# Performance campaign

Commit `77a1f1ea0d14bc0e7ecadc218ce6d40e2a46de63`, started 2026-12-19T01:05:58.590Z.

Machine: AMD Ryzen 7 7800X3D 8-Core Processor (16 logical processors), 31 GB, Windows 11 Home (10.0.26200).

Versions: VS Code 1.151.0, Electron 43.8.13, extension host Node 24.22.3, system Node 24.22.2, extension 1.17.0, PlantUML JAR false.

Thresholds are information: a figure over one never fails the command.

## Document 2m

2026526 bytes, 15415 lines, 400 threads; 1 launch(es); SHA-256 36efa232286750ea.

| figure (ms) | threshold | median | p95 | samples | over |
|---|---|---|---|---|---|
| Comment button to compose box | 100 | 503.2 | 523 | 5 | yes |
| Save to highlight (comment creation) | 500 | 3006.8 | 3499 | 5 | yes |

Full page document assignments during each journey, per launch (information, never a failure).

| journey | per launch | total |
|---|---|---|
| comment | 2 | 2 |

Memory after opening (median of the launches); a threshold applies to growth only, see the session.

| extension host RSS (MB) | host heap (MB) | webview JS heap (MB) | webview elements | DOM nodes | renderer processes (MB) |
|---|---|---|---|---|---|
| 461.9 | 143.3 | 66.5 | 62449 | 182265 | 1303.4 |

Child processes seen: conhost.exe, copilot-runtime.exe.

| journey | CPU while it runs (percent of one core) |
|---|---|
| comment | renderer 67.1, extension host 25.3, code other 3.3, main 3, gpu 2.4, utility 0.9 |

## CPU profiles of 2m

Self time of the hottest functions; the whole list is in the JSON.

- comment: host: b (extension.js:192:27942) 229 ms; post (node:inspector:115:7) 202 ms; eDe (extension.js:7053:3684) 191 ms. Preview: querySelectorAll (native) 784 ms; (anonymous) (index.html:64:16) 756 ms; getAttribute (native) 360 ms.

## Launches

| launch | exit | seconds | waited for a quiet machine (s) | load before (%) | load after (%) |
|---|---|---|---|---|---|
| 2m-1 | 0 | 77 | 41 | 29 | 13 |
| profile-2m | 0 | 34 | 21 | 16 | 17 |
