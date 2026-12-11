# Performance campaign

Commit `c2f9f0e8ab7bcc10360e0481455fe2f17970a368`, started 2026-12-11T12:56:29.441Z.

Machine: AMD Ryzen 7 7800X3D 8-Core Processor (16 logical processors), 31 GB, Windows 11 Home (10.0.26200).

Versions: VS Code 1.150.0, Electron 43.8.13, extension host Node 24.22.3, system Node 24.22.2, extension 1.16.0, PlantUML JAR false.

Thresholds are information: a figure over one never fails the command.

## Document 500k

507387 bytes, 3869 lines, 100 threads; 1 launch(es); SHA-256 86725b6a8ce9d87d.

| figure (ms) | threshold | median | p95 | samples | over |
|---|---|---|---|---|---|
| open, first readable content | 2000 | 530.1 | 1205.7 | 3 |  |
| open, complete with every diagram | none | 2254.9 | 2692.5 | 3 |  |
| scroll, wheel to frame | 100 | 11.1 | 29.9 | 30 |  |
| selection to Comment button | 100 | 7.5 | 17 | 8 |  |
| Comment button to compose box | 100 | 103.2 | 135.7 | 5 | yes |
| Save to highlight (comment creation) | 500 | 1604.7 | 2285.2 | 5 | yes |
| edit-mode toggle | 100 | 155 | 161 | 2 | yes |
| block open (click to editor) | 100 | 256.7 | 314.3 | 3 | yes |
| keystroke in preview editor | 100 | 17.5 | 37.3 | 45 |  |
| block commit to re-rendered | 500 | 974.7 | 1131 | 3 | yes |
| keystroke in source editor to preview | 100 | 992.8 | 1405.5 | 8 | yes |

Memory after opening (median of the launches); a threshold applies to growth only, see the session.

| extension host RSS (MB) | host heap (MB) | webview JS heap (MB) | webview elements | DOM nodes | renderer processes (MB) |
|---|---|---|---|---|---|
| 385.5 | 107.6 | 48.7 | 15728 | 46160 | 969.7 |

Child processes seen: conhost.exe, copilot-runtime.exe.

| journey | CPU while it runs (percent of one core) |
|---|---|
| open | renderer 92.3, extension host 33.5, main 11.5, gpu 3.5, utility 1.3, code other 0.6 |
| comment | extension host 29.2, renderer 16.3, gpu 1.6, code other 1, main 0.8 |
| type | renderer 19.5, extension host 4 |
| live | extension host 21.9, renderer 13.5, code other 1.6, gpu 0.2 |

## Work session

2 minutes, 2 cycle(s). Threshold: memory that grows and does not come back.

| memory | at start | first cycle | last cycle | slope per cycle | rest, all closed |
|---|---|---|---|---|---|
| extension host heap (MB) | 95.8 | 121.2 | 122.5 | 1.3 | 122.6 |
| extension host RSS (MB) | 255.9 | 303.7 | 304.3 | 0.6 | 303 |
| webview JS heap, previews open (MB) | - | 51.4 | 51.7 | 0.3 | - |
| webview elements, previews open | - | 15703 | 15703 | 0 | - |
| renderer processes, everything closed (MB) | 688.7 | 1178.8 | 1241.6 | 62.8 | 1066.4 |

Child processes seen: conhost.exe, copilot-runtime.exe.

CPU at rest over 20 s (percent of one core), no numeric limit, judged by reading: all closed: renderer 1.6, extension host 0.8, gpu 0.3; one preview open: extension host 2, renderer 1.6.

## Launches

| launch | exit | seconds | waited for a quiet machine (s) | load before (%) | load after (%) |
|---|---|---|---|---|---|
| 500k-1 | 0 | 224 | 21 | 5 | 14 |
| session | 0 | 284 | 120 | 88 | 100 |
