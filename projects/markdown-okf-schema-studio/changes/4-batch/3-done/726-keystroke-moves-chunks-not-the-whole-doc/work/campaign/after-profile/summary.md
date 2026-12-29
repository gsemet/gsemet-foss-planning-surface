# Performance campaign

Commit `5b10ba533f687437d8799bb2514e1b3bc81b628f`, started 2026-12-29T05:17:54.873Z.

Total time: 13 min 40 s. Waiting for a quiet machine: 6 min 17 s.

Launches not run: none.

## KPIs

| KPI | median (ms) | limit (ms) | over the limit | lowest launch median | highest launch median | repeat margin | samples | noisy |
|---|---|---|---|---|---|---|---|---|
| 2m, keystroke in source editor to preview | 224.4 | 100 | yes | 222.1 | 231.1 | 15 % | 24 | no |

A difference smaller than the repeat margin is noise (margins set by the campaigns of 2026-12-22 23:25 UTC and 2026-12-22 23:55 UTC at 1a162bdc).

Machine: AMD Ryzen 7 7800X3D 8-Core Processor (16 logical processors), 31 GB, Windows 11 Home (10.0.26200).

Versions: VS Code 1.151.1, Electron 43.8.13, extension host Node 24.22.3, system Node 24.22.2, extension 1.18.0, PlantUML JAR false.

Thresholds are information: a figure over one never fails the command.

## Document chunks

1968876 bytes, 32083 lines, 0 threads; 3 launch(es); SHA-256 23841ba220d12706.

| figure (ms) | threshold | median | p95 | samples | over |
|---|---|---|---|---|---|
| keystroke in source editor to preview | 100 | 115 | 140.3 | 24 | yes |

Full page document assignments during each journey, per launch (information, never a failure).

| journey | per launch | total |
|---|---|---|
| live | 0, 0, 0 | 0 |

Content patches: host gaps in ms, median / max (post to receipt; delivery, from the start of the delivery wait; receipt to ready).

| journey | patches | post to receipt | delivery | receipt to ready | receipt before ready | ready over 2 s without an earlier receipt | delivery over 2000 ms | no receipt | no ready |
|---|---|---|---|---|---|---|---|---|---|
| live | 24 | 1 / 1.3 | 1 / 1.3 | 11 / 16.4 | 24 | 0 | 0 | 0 | 0 |

Memory after opening (median of the launches); a threshold applies to growth only, see the session.

| extension host RSS (MB) | host heap (MB) | webview JS heap (MB) | webview elements | DOM nodes | renderer processes (MB) |
|---|---|---|---|---|---|
| 353.6 | 130.2 | 7 | 10310 | 30326 | 1015 |

Child processes seen: conhost.exe, copilot-runtime.exe.

| journey | CPU while it runs (percent of one core) |
|---|---|
| live | extension host 13.4, renderer 8.5, code other 4.7, utility 0.7, gpu 0.6, main 0.5 |

## Document 2m

2026526 bytes, 15415 lines, 400 threads; 3 launch(es); SHA-256 36efa232286750ea.

| figure (ms) | threshold | median | p95 | samples | over |
|---|---|---|---|---|---|
| keystroke in source editor to preview | 100 | 224.4 | 245 | 24 | yes |

Full page document assignments during each journey, per launch (information, never a failure).

| journey | per launch | total |
|---|---|---|
| live | 0, 0, 0 | 0 |

Content patches: host gaps in ms, median / max (post to receipt; delivery, from the start of the delivery wait; receipt to ready).

| journey | patches | post to receipt | delivery | receipt to ready | receipt before ready | ready over 2 s without an earlier receipt | delivery over 2000 ms | no receipt | no ready |
|---|---|---|---|---|---|---|---|---|---|
| live | 24 | 1.2 / 1.7 | 1.2 / 1.7 | 14.7 / 17.4 | 24 | 0 | 0 | 0 | 0 |

Memory after opening (median of the launches); a threshold applies to growth only, see the session.

| extension host RSS (MB) | host heap (MB) | webview JS heap (MB) | webview elements | DOM nodes | renderer processes (MB) |
|---|---|---|---|---|---|
| 448.1 | 140.3 | 65.6 | 62449 | 180856 | 1353.1 |

Child processes seen: conhost.exe, copilot-runtime.exe.

| journey | CPU while it runs (percent of one core) |
|---|---|
| live | extension host 17.4, renderer 14.5, code other 6.1, utility 0.7, gpu 0.5, main 0.5 |

## CPU profiles of chunks

Self time of the hottest functions; the whole list is in the JSON.

- live: host: writeChannelMessage (serialization:121:22) 308 ms; post (node:inspector:115:7) 221 ms; writeUtf8String (native) 107 ms. Preview: (garbage collector) (native) 17 ms; E (preview.js:94:22876) 14 ms; querySelectorAll (native) 6 ms.

## CPU profiles of 2m

Self time of the hottest functions; the whole list is in the JSON.

- live: host: writeChannelMessage (serialization:121:22) 439 ms; writeUtf8String (native) 236 ms; post (node:inspector:115:7) 220 ms. Preview: (anonymous) (index.html:64:16) 685 ms; (garbage collector) (native) 128 ms; querySelectorAll (native) 34 ms.

## Launches

| launch | exit | seconds | waited for a quiet machine (s) | load before (%) | load after (%) | noisy | cut by the budget |
|---|---|---|---|---|---|---|---|
| chunks-1 | 0 | 55 | 21 | 3 | 38 | no | no |
| chunks-2 | 0 | 54 | 31 | 7 | 10 | no | no |
| chunks-3 | 0 | 54 | 21 | 9 | 20 | no | no |
| 2m-1 | 0 | 62 | 91 | 4 | 13 | no | no |
| 2m-2 | 0 | 62 | 21 | 8 | 37 | no | no |
| 2m-3 | 0 | 63 | 120 | 16 | 10 | no | no |
| profile-chunks | 0 | 34 | 51 | 15 | 5 | no | no |
| profile-2m | 0 | 40 | 21 | 18 | 12 | no | no |
