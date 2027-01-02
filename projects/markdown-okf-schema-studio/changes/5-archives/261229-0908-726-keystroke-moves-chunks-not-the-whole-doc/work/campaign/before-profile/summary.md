# Performance campaign

Commit `9f2810ef9dde101d3cbd64d84221cb98970eaab9`, started 2026-12-29T04:53:10.024Z.

Total time: 14 min 55 s. Waiting for a quiet machine: 7 min 28 s.

Launches not run: none.

## KPIs

| KPI | median (ms) | limit (ms) | over the limit | lowest launch median | highest launch median | repeat margin | samples | noisy |
|---|---|---|---|---|---|---|---|---|
| 2m, keystroke in source editor to preview | 240.8 | 100 | yes | 230.5 | 254.6 | 15 % | 24 | yes |

A difference smaller than the repeat margin is noise (margins set by the campaigns of 2026-12-22 23:25 UTC and 2026-12-22 23:55 UTC at 1a162bdc).

Machine: AMD Ryzen 7 7800X3D 8-Core Processor (16 logical processors), 31 GB, Windows 11 Home (10.0.26200).

Versions: VS Code 1.151.1, Electron 43.8.13, extension host Node 24.22.3, system Node 24.22.2, extension 1.18.0, PlantUML JAR false.

Thresholds are information: a figure over one never fails the command.

## Document chunks

1968876 bytes, 32083 lines, 0 threads; 3 launch(es); SHA-256 23841ba220d12706.

| figure (ms) | threshold | median | p95 | samples | over |
|---|---|---|---|---|---|
| keystroke in source editor to preview | 100 | 128.8 | 151.4 | 24 | yes |

Full page document assignments during each journey, per launch (information, never a failure).

| journey | per launch | total |
|---|---|---|
| live | 0, 0, 0 | 0 |

Content patches: host gaps in ms, median / max (post to receipt; delivery, from the start of the delivery wait; receipt to ready).

| journey | patches | post to receipt | delivery | receipt to ready | receipt before ready | ready over 2 s without an earlier receipt | delivery over 2000 ms | no receipt | no ready |
|---|---|---|---|---|---|---|---|---|---|
| live | 24 | 1 / 1.3 | 1 / 1.3 | 9.6 / 16.1 | 24 | 0 | 0 | 0 | 0 |

Memory after opening (median of the launches); a threshold applies to growth only, see the session.

| extension host RSS (MB) | host heap (MB) | webview JS heap (MB) | webview elements | DOM nodes | renderer processes (MB) |
|---|---|---|---|---|---|
| 358.7 | 132.2 | 7 | 10310 | 30326 | 1023.7 |

Child processes seen: conhost.exe, copilot-runtime.exe.

| journey | CPU while it runs (percent of one core) |
|---|---|
| live | extension host 14.3, renderer 9, code other 4.9, gpu 0.7, utility 0.6, main 0.2 |

## Document 2m

2026526 bytes, 15415 lines, 400 threads; 3 launch(es); SHA-256 36efa232286750ea.

| figure (ms) | threshold | median | p95 | samples | over |
|---|---|---|---|---|---|
| keystroke in source editor to preview | 100 | 240.8 | 277.8 | 24 | yes |

Full page document assignments during each journey, per launch (information, never a failure).

| journey | per launch | total |
|---|---|---|
| live | 0, 0, 0 | 0 |

Content patches: host gaps in ms, median / max (post to receipt; delivery, from the start of the delivery wait; receipt to ready).

| journey | patches | post to receipt | delivery | receipt to ready | receipt before ready | ready over 2 s without an earlier receipt | delivery over 2000 ms | no receipt | no ready |
|---|---|---|---|---|---|---|---|---|---|
| live | 24 | 1.3 / 7 | 1.3 / 7 | 14.6 / 23.5 | 24 | 0 | 0 | 0 | 0 |

Memory after opening (median of the launches); a threshold applies to growth only, see the session.

| extension host RSS (MB) | host heap (MB) | webview JS heap (MB) | webview elements | DOM nodes | renderer processes (MB) |
|---|---|---|---|---|---|
| 458.9 | 144.1 | 65.6 | 62449 | 180856 | 1361.7 |

Child processes seen: conhost.exe, copilot-runtime.exe.

| journey | CPU while it runs (percent of one core) |
|---|---|
| live | extension host 18.1, renderer 13.3, code other 6, gpu 0.5, utility 0.5, main 0.3 |

## CPU profiles of chunks

Self time of the hottest functions; the whole list is in the JSON.

- live: host: writeChannelMessage (serialization:121:22) 338 ms; post (node:inspector:115:7) 240 ms; writeUtf8String (native) 238 ms. Preview: E (preview.js:94:22876) 12 ms; (garbage collector) (native) 10 ms; getAttribute (native) 7 ms.

## CPU profiles of 2m

Self time of the hottest functions; the whole list is in the JSON.

- live: host: writeChannelMessage (serialization:121:22) 414 ms; writeUtf8String (native) 273 ms; post (node:inspector:115:7) 247 ms. Preview: (anonymous) (index.html:64:16) 652 ms; (garbage collector) (native) 116 ms; querySelectorAll (native) 33 ms.

## Launches

| launch | exit | seconds | waited for a quiet machine (s) | load before (%) | load after (%) | noisy | cut by the budget |
|---|---|---|---|---|---|---|---|
| chunks-1 | 0 | 54 | 61 | 29 | 14 | yes | no |
| chunks-2 | 0 | 55 | 21 | 21 | 21 | no | no |
| chunks-3 | 0 | 55 | 111 | 13 | 42 | no | no |
| 2m-1 | 0 | 63 | 81 | 9 | 25 | no | no |
| 2m-2 | 0 | 65 | 41 | 23 | 4 | no | no |
| 2m-3 | 0 | 64 | 71 | 38 | 8 | yes | no |
| profile-chunks | 0 | 33 | 41 | 32 | 11 | yes | no |
| profile-2m | 0 | 39 | 21 | 6 | 3 | no | no |
