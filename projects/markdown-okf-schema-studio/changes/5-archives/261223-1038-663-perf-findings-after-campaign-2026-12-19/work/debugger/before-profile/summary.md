# Performance campaign

Commit `b25bc32e246e87be9db095bb6e24e6c27063eb17`, started 2026-12-22T18:30:13.259Z.

Machine: AMD Ryzen 7 7800X3D 8-Core Processor (16 logical processors), 31 GB, Windows 11 Home (10.0.26200).

Versions: VS Code 1.151.1, Electron 43.8.13, extension host Node 24.22.3, system Node 24.22.2, extension 1.18.0, PlantUML JAR false.

Thresholds are information: a figure over one never fails the command.

## Document 2m

2026526 bytes, 15415 lines, 400 threads; 3 launch(es); SHA-256 36efa232286750ea.

| figure (ms) | threshold | median | p95 | samples | over |
|---|---|---|---|---|---|
| Comment button to compose box | 100 | 219.4 | 243.1 | 15 | yes |
| Save to highlight (comment creation) | 500 | 1689.5 | 2801.1 | 15 | yes |
| thread first action (move into the document) to the reply shown | 500 | 2855.2 | 11367.7 | 9 | yes |
| thread Reply to the reply shown | 500 | 664.1 | 1956.7 | 9 | yes |
| thread Resolve to the resolved state shown | 500 | 318.3 | 1181.1 | 9 |  |
| thread Reopen to the open state shown | 500 | 93 | 163.9 | 9 |  |
| thread Delete to the thread gone | 500 | 1482.1 | 13101.5 | 9 | yes |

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
| 333.7 | 143.6 | 66.6 | 62449 | 182265 | 1138.2 |

Child processes seen: conhost.exe, copilot-runtime.exe.

| journey | CPU while it runs (percent of one core) |
|---|---|
| comment | renderer 33.9, extension host 28.5, code other 4.2, gpu 2.3, main 1.5 |

## Document 500k

507387 bytes, 3869 lines, 100 threads; 3 launch(es); SHA-256 86725b6a8ce9d87d.

| figure (ms) | threshold | median | p95 | samples | over |
|---|---|---|---|---|---|
| Comment button to compose box | 100 | 62.1 | 121.8 | 15 |  |
| Save to highlight (comment creation) | 500 | 369.1 | 1811.8 | 15 |  |
| thread first action (move into the document) to the reply shown | 500 | 749 | 3158 | 9 | yes |
| thread Reply to the reply shown | 500 | 164.5 | 1609.5 | 9 |  |
| thread Resolve to the resolved state shown | 500 | 94.6 | 556.7 | 9 |  |
| thread Reopen to the open state shown | 500 | 26.1 | 61.4 | 9 |  |
| thread Delete to the thread gone | 500 | 404.3 | 1172.3 | 9 |  |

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
| 371.8 | 110.7 | 48.9 | 15728 | 46160 | 972.4 |

Child processes seen: conhost.exe, copilot-runtime.exe.

| journey | CPU while it runs (percent of one core) |
|---|---|
| comment | extension host 16.5, renderer 15.8, gpu 3.6, main 1.8, code other 1.1, utility 0.5 |

## CPU profiles of 2m

Self time of the hottest functions; the whole list is in the JSON.

- comment: host: post (node:inspector:115:7) 791 ms; writeChannelMessage (serialization:121:22) 678 ms; b (extension.js:192:27941) 522 ms. Preview: (anonymous) (index.html:64:16) 1160 ms; compareDocumentPosition (native) 317 ms; (garbage collector) (native) 145 ms.
- thread: host: writeChannelMessage (serialization:121:22) 4861 ms; vDe (extension.js:7059:3684) 2208 ms; (garbage collector) (native) 1816 ms. Preview: (garbage collector) (native) 899 ms; d (preview.js:82:8758) 562 ms; getBoundingClientRect (native) 446 ms.

## CPU profiles of 500k

Self time of the hottest functions; the whole list is in the JSON.

- thread: host: post (node:inspector:115:7) 218 ms; writeChannelMessage (serialization:121:22) 204 ms; (garbage collector) (native) 141 ms. Preview: (anonymous) (index.html:64:16) 772 ms; (garbage collector) (native) 117 ms; getBoundingClientRect (native) 61 ms.

## Launches

| launch | exit | seconds | waited for a quiet machine (s) | load before (%) | load after (%) |
|---|---|---|---|---|---|
| 2m-1 | 0 | 268 | 61 | 9 | 100 |
| 2m-2 | 0 | 235 | 721 | 25 | 19 |
| 2m-3 | 0 | 194 | 51 | 5 | 14 |
| 500k-1 | 0 | 107 | 21 | 7 | 71 |
| 500k-2 | 0 | 150 | 81 | 19 | 100 |
| 500k-3 | 0 | 107 | 263 | 24 | 41 |
| profile-2m | 0 | 175 | 51 | 23 | 92 |
| profile-500k | 0 | 43 | 251 | 36 | 34 |
