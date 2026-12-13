# Performance campaign

Commit `dd67399184eee52d369eb263d88be0e673d525b5`, started 2026-12-12T07:52:34.125Z.

Machine: AMD Ryzen 7 7800X3D 8-Core Processor (16 logical processors), 31 GB, Windows 11 Home (10.0.26200).

Versions: VS Code 1.150.0, Electron 43.8.13, extension host Node 24.22.3, system Node 24.22.2, extension 1.16.0, PlantUML JAR false.

Thresholds are information: a figure over one never fails the command.

## Document 2m

2026526 bytes, 15415 lines, 400 threads; 1 launch(es); SHA-256 36efa232286750ea.

| figure (ms) | threshold | median | p95 | samples | over |
|---|---|---|---|---|---|
| keystroke in source editor to preview | 100 | 2761.4 | 3022.5 | 8 | yes |

Full page document assignments during each journey, per launch (information, never a failure).

| journey | per launch | total |
|---|---|---|
| live | 0 | 0 |

Content patches: host gaps in ms, median / max (post to receipt; delivery, from the start of the delivery wait; receipt to ready).

| journey | patches | post to receipt | delivery | receipt to ready | receipt before ready | ready over 2 s without an earlier receipt | delivery over 2000 ms | no receipt | no ready |
|---|---|---|---|---|---|---|---|---|---|
| live | 8 | 58.6 / 73.3 | 58.6 / 73.3 | 372.4 / 397.5 | 8 | 0 | 0 | 0 | 0 |

Memory after opening (median of the launches); a threshold applies to growth only, see the session.

| extension host RSS (MB) | host heap (MB) | webview JS heap (MB) | webview elements | DOM nodes | renderer processes (MB) |
|---|---|---|---|---|---|
| 444.5 | 130.1 | 66.4 | 62449 | 182265 | 1397.8 |

Child processes seen: conhost.exe, copilot-runtime.exe.

| journey | CPU while it runs (percent of one core) |
|---|---|
| live | extension host 50.2, renderer 21.1, code other 3.6, gpu 0.8, main 0.1 |

## CPU profiles of 2m

Self time of the hottest functions; the whole list is in the JSON.

- live: host: (garbage collector) (native) 687 ms; _callState (extension.js:148:3534) 608 ms; advance (extension.js:144:51459) 522 ms. Preview: (anonymous) (index.html:64:16) 691 ms; replace (preview.js:108:770) 240 ms; getBoundingClientRect (native) 165 ms.

## Launches

| launch | exit | seconds | waited for a quiet machine (s) | load before (%) | load after (%) |
|---|---|---|---|---|---|
| 2m-1 | 0 | 88 | 21 | 5 | 4 |
| profile-2m | 0 | 53 | 21 | 3 | 18 |
