# Performance campaign

Commit `e3fcc3cf38f3fb865b2f50a15ef28d231120912c`, started 2026-12-12T07:55:40.959Z.

Machine: AMD Ryzen 7 7800X3D 8-Core Processor (16 logical processors), 31 GB, Windows 11 Home (10.0.26200).

Versions: VS Code 1.150.0, Electron 43.8.13, extension host Node 24.22.3, system Node 24.22.2, extension 1.16.0, PlantUML JAR false.

Thresholds are information: a figure over one never fails the command.

## Document 2m

2026526 bytes, 15415 lines, 400 threads; 1 launch(es); SHA-256 36efa232286750ea.

| figure (ms) | threshold | median | p95 | samples | over |
|---|---|---|---|---|---|
| keystroke in source editor to preview | 100 | 2820.1 | 3102.7 | 8 | yes |

Full page document assignments during each journey, per launch (information, never a failure).

| journey | per launch | total |
|---|---|---|
| live | 0 | 0 |

Content patches: host gaps in ms, median / max (post to receipt; delivery, from the start of the delivery wait; receipt to ready).

| journey | patches | post to receipt | delivery | receipt to ready | receipt before ready | ready over 2 s without an earlier receipt | delivery over 2000 ms | no receipt | no ready |
|---|---|---|---|---|---|---|---|---|---|
| live | 8 | 63.5 / 75.5 | 63.5 / 75.5 | 380.1 / 438.2 | 8 | 0 | 0 | 0 | 0 |

Memory after opening (median of the launches); a threshold applies to growth only, see the session.

| extension host RSS (MB) | host heap (MB) | webview JS heap (MB) | webview elements | DOM nodes | renderer processes (MB) |
|---|---|---|---|---|---|
| 433.2 | 130.3 | 66 | 62449 | 182265 | 1339.4 |

Child processes seen: conhost.exe, copilot-runtime.exe.

| journey | CPU while it runs (percent of one core) |
|---|---|
| live | extension host 50.7, renderer 19.7, code other 3.4, gpu 0.3, utility 0.2 |

## CPU profiles of 2m

Self time of the hottest functions; the whole list is in the JSON.

- live: host: (garbage collector) (native) 591 ms; _callState (extension.js:148:3534) 547 ms; advance (extension.js:144:51459) 456 ms. Preview: (anonymous) (index.html:64:16) 764 ms; replace (preview.js:108:770) 244 ms; getBoundingClientRect (native) 148 ms.

## Launches

| launch | exit | seconds | waited for a quiet machine (s) | load before (%) | load after (%) |
|---|---|---|---|---|---|
| 2m-1 | 0 | 88 | 71 | 18 | 3 |
| profile-2m | 0 | 51 | 21 | 1 | 24 |
