# Performance campaign

Commit `6d6a8df34dfc5a1561a56c4020134d1d48651783`, started 2026-12-12T08:48:06.866Z.

Machine: AMD Ryzen 7 7800X3D 8-Core Processor (16 logical processors), 31 GB, Windows 11 Home (10.0.26200).

Versions: VS Code 1.150.0, Electron 43.8.13, extension host Node 24.22.3, system Node 24.22.2, extension 1.16.0, PlantUML JAR false.

Thresholds are information: a figure over one never fails the command.

## Document 2m

2026526 bytes, 15415 lines, 400 threads; 1 launch(es); SHA-256 36efa232286750ea.

| figure (ms) | threshold | median | p95 | samples | over |
|---|---|---|---|---|---|
| keystroke in source editor to preview | 100 | 2454.3 | 2532.7 | 8 | yes |

Full page document assignments during each journey, per launch (information, never a failure).

| journey | per launch | total |
|---|---|---|
| live | 0 | 0 |

Content patches: host gaps in ms, median / max (post to receipt; delivery, from the start of the delivery wait; receipt to ready).

| journey | patches | post to receipt | delivery | receipt to ready | receipt before ready | ready over 2 s without an earlier receipt | delivery over 2000 ms | no receipt | no ready |
|---|---|---|---|---|---|---|---|---|---|
| live | 8 | 61.3 / 73.6 | 61.3 / 73.6 | 400.8 / 412.5 | 8 | 0 | 0 | 0 | 0 |

Memory after opening (median of the launches); a threshold applies to growth only, see the session.

| extension host RSS (MB) | host heap (MB) | webview JS heap (MB) | webview elements | DOM nodes | renderer processes (MB) |
|---|---|---|---|---|---|
| 433.6 | 130.3 | 66.3 | 62449 | 182265 | 1400.6 |

Child processes seen: conhost.exe, copilot-runtime.exe.

| journey | CPU while it runs (percent of one core) |
|---|---|
| live | extension host 45.5, renderer 20.1, code other 3.4, gpu 0.5, utility 0.2, main 0.1 |

## CPU profiles of 2m

Self time of the hottest functions; the whole list is in the JSON.

- live: host: (garbage collector) (native) 477 ms; _callState (extension.js:148:3534) 459 ms; writeChannelMessage (serialization:121:22) 414 ms. Preview: (anonymous) (index.html:64:16) 687 ms; replace (preview.js:108:770) 241 ms; getBoundingClientRect (native) 153 ms.

## Launches

| launch | exit | seconds | waited for a quiet machine (s) | load before (%) | load after (%) |
|---|---|---|---|---|---|
| 2m-1 | 0 | 85 | 21 | 3 | 3 |
| profile-2m | 0 | 50 | 21 | 3 | 2 |
