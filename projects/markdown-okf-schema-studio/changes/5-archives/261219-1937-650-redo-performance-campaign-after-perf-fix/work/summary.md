# Performance campaign

Commit `fd0a341a061e8c9736ff076c5319597393bdf3df`, started 2026-12-19T13:14:55.188Z.

Machine: AMD Ryzen 7 7800X3D 8-Core Processor (16 logical processors), 31 GB, Windows 11 Home (10.0.26200).

Versions: VS Code 1.151.1, Electron 43.8.13, extension host Node 24.22.3, system Node 24.22.2, extension 1.17.0, PlantUML JAR false.

Thresholds are information: a figure over one never fails the command.

## Document 500k

507387 bytes, 3869 lines, 100 threads; 3 launch(es); SHA-256 86725b6a8ce9d87d.

| figure (ms) | threshold | median | p95 | samples | over |
|---|---|---|---|---|---|
| open, first readable content | 2000 | 746.8 | 1237.7 | 9 |  |
| open, complete with every diagram | none | 2183 | 2742.8 | 9 |  |
| scroll, wheel to frame | 100 | 19.7 | 24.6 | 90 |  |
| selection to Comment button | 100 | 13.3 | 18.6 | 24 |  |
| Comment button to compose box | 100 | 59 | 91 | 15 |  |
| Save to highlight (comment creation) | 500 | 333 | 787.7 | 15 |  |
| edit-mode toggle | 100 | 93 | 187 | 6 |  |
| edit-mode leave (last toggle, after three commits) | 100 | 82 | 86 | 3 |  |
| block open (click to editor) | 100 | 75.9 | 259 | 9 |  |
| keystroke in preview editor | 100 | 17.9 | 18.3 | 135 |  |
| block commit to re-rendered | 500 | 155.9 | 317.2 | 9 |  |
| keystroke in source editor to preview | 100 | 108.5 | 144.4 | 24 | yes |
| thread first action (move into the document) to the reply shown | 500 | 515.7 | 698 | 9 | yes |
| thread Reply to the reply shown | 500 | 174.9 | 220 | 9 |  |
| thread Resolve to the resolved state shown | 500 | 93.7 | 131.1 | 9 |  |
| thread Reopen to the open state shown | 500 | 28.4 | 34.6 | 9 |  |
| thread Delete to the thread gone | 500 | 256.3 | 409.2 | 9 |  |

Full page document assignments during each journey, per launch (information, never a failure).

| journey | per launch | total |
|---|---|---|
| scroll | 0, 0, 0 | 0 |
| select | 0, 0, 0 | 0 |
| comment | 0, 0, 0 | 0 |
| type | 0, 0, 0 | 0 |
| live | 0, 0, 0 | 0 |
| thread | 0, 0, 0 | 0 |

Thread updates that fell back to a render during each journey, per launch (information, never a failure).

| journey | per launch | total |
|---|---|---|
| comment | 0, 0, 0 | 0 |

Content patches: host gaps in ms, median / max (post to receipt; delivery, from the start of the delivery wait; receipt to ready).

| journey | patches | post to receipt | delivery | receipt to ready | receipt before ready | ready over 2 s without an earlier receipt | delivery over 2000 ms | no receipt | no ready |
|---|---|---|---|---|---|---|---|---|---|
| type | 9 | 1.4 / 1.7 | 1.4 / 1.7 | 25.8 / 254.5 | 9 | 0 | 0 | 0 | 0 |
| live | 24 | 1.1 / 1.7 | 1.1 / 1.7 | 6.8 / 57.9 | 24 | 0 | 0 | 0 | 0 |

Memory after opening (median of the launches); a threshold applies to growth only, see the session.

| extension host RSS (MB) | host heap (MB) | webview JS heap (MB) | webview elements | DOM nodes | renderer processes (MB) |
|---|---|---|---|---|---|
| 383.4 | 111.4 | 48.9 | 15728 | 46160 | 1010.2 |

Child processes seen: conhost.exe, copilot-runtime.exe.

| journey | CPU while it runs (percent of one core) |
|---|---|
| open | renderer 97, extension host 23.7, main 15.1, gpu 3.5, utility 1.3, code other 0.6 |
| comment | renderer 16.9, extension host 16.1, gpu 2.7, main 1.7, code other 1.4 |
| type | extension host 11, renderer 5.8, code other 3.3, gpu 1 |
| live | extension host 9.6, renderer 8.6, code other 1.9, gpu 0.6, main 0.1 |

## Document 2m

2026526 bytes, 15415 lines, 400 threads; 3 launch(es); SHA-256 36efa232286750ea.

| figure (ms) | threshold | median | p95 | samples | over |
|---|---|---|---|---|---|
| open, first readable content | 2000 | 862.5 | 2441.6 | 9 |  |
| open, complete with every diagram | none | 8388 | 10025.4 | 9 |  |
| scroll, wheel to frame | 100 | 22.6 | 30.2 | 90 |  |
| selection to Comment button | 100 | 21.3 | 24.6 | 24 |  |
| Comment button to compose box | 100 | 227.2 | 284.5 | 15 | yes |
| Save to highlight (comment creation) | 500 | 1739.5 | 2400 | 15 | yes |
| edit-mode toggle | 100 | 310 | 337 | 6 | yes |
| edit-mode leave (last toggle, after three commits) | 100 | 319 | 332 | 3 | yes |
| block open (click to editor) | 100 | 219.9 | 334.7 | 9 | yes |
| keystroke in preview editor | 100 | 35.5 | 53.4 | 135 |  |
| block commit to re-rendered | 500 | 318.8 | 470.8 | 9 |  |
| keystroke in source editor to preview | 100 | 242.2 | 268.8 | 24 | yes |
| thread first action (move into the document) to the reply shown | 500 | 2174.7 | 2581 | 9 | yes |
| thread Reply to the reply shown | 500 | 546.9 | 592.5 | 9 | yes |
| thread Resolve to the resolved state shown | 500 | 296.5 | 443.9 | 9 |  |
| thread Reopen to the open state shown | 500 | 95.8 | 114.2 | 9 |  |
| thread Delete to the thread gone | 500 | 941.4 | 1140.4 | 9 | yes |

Full page document assignments during each journey, per launch (information, never a failure).

| journey | per launch | total |
|---|---|---|
| scroll | 0, 0, 0 | 0 |
| select | 0, 0, 0 | 0 |
| comment | 0, 0, 0 | 0 |
| type | 0, 0, 0 | 0 |
| live | 0, 0, 0 | 0 |
| thread | 0, 0, 0 | 0 |

Thread updates that fell back to a render during each journey, per launch (information, never a failure).

| journey | per launch | total |
|---|---|---|
| comment | 0, 0, 0 | 0 |

Content patches: host gaps in ms, median / max (post to receipt; delivery, from the start of the delivery wait; receipt to ready).

| journey | patches | post to receipt | delivery | receipt to ready | receipt before ready | ready over 2 s without an earlier receipt | delivery over 2000 ms | no receipt | no ready |
|---|---|---|---|---|---|---|---|---|---|
| type | 9 | 1.6 / 103.2 | 1.6 / 103.2 | 66.5 / 135.2 | 9 | 0 | 0 | 0 | 0 |
| live | 24 | 1.5 / 7.8 | 1.5 / 7.8 | 14.3 / 21.5 | 24 | 0 | 0 | 0 | 0 |

Memory after opening (median of the launches); a threshold applies to growth only, see the session.

| extension host RSS (MB) | host heap (MB) | webview JS heap (MB) | webview elements | DOM nodes | renderer processes (MB) |
|---|---|---|---|---|---|
| 344.3 | 144.3 | 66.6 | 62449 | 182265 | 1258.2 |

Child processes seen: conhost.exe, copilot-runtime.exe.

| journey | CPU while it runs (percent of one core) |
|---|---|
| open | renderer 109.1, extension host 20.6, main 10.6, gpu 2.3, utility 0.7, code other 0.2 |
| comment | renderer 33, extension host 29.6, code other 4, gpu 2, main 1.2, utility 0.1 |
| type | renderer 48.5, extension host 18.3, code other 11.8, gpu 1.7, main 0.9 |
| live | extension host 17.7, renderer 11.7, code other 5.8, gpu 0.5, main 0.1 |

## Document diagrams

1992470 bytes, 15985 lines, 0 threads; 3 launch(es); SHA-256 f7ccadb1dd08aac8.

| figure (ms) | threshold | median | p95 | samples | over |
|---|---|---|---|---|---|
| Comment button to compose box | 100 | 179.9 | 248.9 | 15 | yes |
| Save to highlight (comment creation) | 500 | 688.7 | 1364.8 | 15 | yes |
| edit-mode toggle | 100 | 153 | 175 | 6 | yes |
| edit-mode leave (last toggle, after three commits) | 100 | 136 | 143 | 3 | yes |
| block open (click to editor) | 100 | 188.9 | 290.2 | 9 | yes |
| keystroke in preview editor | 100 | 35.4 | 53.4 | 135 |  |
| block commit to re-rendered | 500 | 304.7 | 393.6 | 9 |  |
| keystroke in source editor to preview | 100 | 135.3 | 160.1 | 24 | yes |
| thread first action (move into the document) to the reply shown | 500 | 453.8 | 570.5 | 9 |  |
| thread Reply to the reply shown | 500 | 337.7 | 363.1 | 9 |  |
| thread Resolve to the resolved state shown | 500 | 228.3 | 240.6 | 9 |  |
| thread Reopen to the open state shown | 500 | 64.3 | 83.9 | 9 |  |
| thread Delete to the thread gone | 500 | 283.9 | 363.1 | 9 |  |

Full page document assignments during each journey, per launch (information, never a failure).

| journey | per launch | total |
|---|---|---|
| comment | 0, 0, 0 | 0 |
| type | 0, 0, 0 | 0 |
| live | 0, 0, 0 | 0 |
| thread | 0, 0, 0 | 0 |

Thread updates that fell back to a render during each journey, per launch (information, never a failure).

| journey | per launch | total |
|---|---|---|
| comment | 0, 0, 0 | 0 |

Content patches: host gaps in ms, median / max (post to receipt; delivery, from the start of the delivery wait; receipt to ready).

| journey | patches | post to receipt | delivery | receipt to ready | receipt before ready | ready over 2 s without an earlier receipt | delivery over 2000 ms | no receipt | no ready |
|---|---|---|---|---|---|---|---|---|---|
| type | 9 | 1.5 / 6.3 | 1.5 / 6.3 | 86.4 / 170.7 | 9 | 0 | 0 | 0 | 0 |
| live | 24 | 1.3 / 1.7 | 1.3 / 1.7 | 14.5 / 18.9 | 24 | 0 | 0 | 0 | 0 |

Memory after opening (median of the launches); a threshold applies to growth only, see the session.

| extension host RSS (MB) | host heap (MB) | webview JS heap (MB) | webview elements | DOM nodes | renderer processes (MB) |
|---|---|---|---|---|---|
| 418 | 140.7 | 65.9 | 49339 | 147844 | 1234 |

Child processes seen: conhost.exe, copilot-runtime.exe.

| journey | CPU while it runs (percent of one core) |
|---|---|
| comment | extension host 26.3, renderer 23.5, code other 4, gpu 2.9, main 1.6, utility 0.9 |
| type | renderer 34.1, extension host 15, code other 8.7 |
| live | extension host 14.9, renderer 11, code other 4.7, gpu 0.6, main 0.1, utility 0.1 |

## Document nesting

1992658 bytes, 14427 lines, 0 threads; 3 launch(es); SHA-256 89a43d93bb55eb0e.

| figure (ms) | threshold | median | p95 | samples | over |
|---|---|---|---|---|---|
| Comment button to compose box | 100 | 145.9 | 179.8 | 15 | yes |
| Save to highlight (comment creation) | 500 | 851.4 | 1519.2 | 15 | yes |
| edit-mode toggle | 100 | 309.5 | 393 | 6 | yes |
| edit-mode leave (last toggle, after three commits) | 100 | 312 | 393 | 3 | yes |
| block open (click to editor) | 100 | 248 | 707 | 9 | yes |
| keystroke in preview editor | 100 | 31.4 | 51.7 | 135 |  |
| block commit to re-rendered | 500 | 386.3 | 1111.5 | 9 |  |
| keystroke in source editor to preview | 100 | 239.7 | 402 | 24 | yes |
| thread first action (move into the document) to the reply shown | 500 | 522.9 | 583 | 9 | yes |
| thread Reply to the reply shown | 500 | 377.8 | 506 | 9 |  |
| thread Resolve to the resolved state shown | 500 | 277.7 | 286.3 | 9 |  |
| thread Reopen to the open state shown | 500 | 67.9 | 113.6 | 9 |  |
| thread Delete to the thread gone | 500 | 327.1 | 366.1 | 9 |  |

Full page document assignments during each journey, per launch (information, never a failure).

| journey | per launch | total |
|---|---|---|
| comment | 0, 0, 0 | 0 |
| type | 0, 0, 0 | 0 |
| live | 0, 0, 0 | 0 |
| thread | 0, 0, 0 | 0 |

Thread updates that fell back to a render during each journey, per launch (information, never a failure).

| journey | per launch | total |
|---|---|---|
| comment | 0, 0, 0 | 0 |

Content patches: host gaps in ms, median / max (post to receipt; delivery, from the start of the delivery wait; receipt to ready).

| journey | patches | post to receipt | delivery | receipt to ready | receipt before ready | ready over 2 s without an earlier receipt | delivery over 2000 ms | no receipt | no ready |
|---|---|---|---|---|---|---|---|---|---|
| type | 9 | 1.5 / 118.8 | 1.5 / 118.8 | 211.6 / 644.5 | 9 | 0 | 0 | 0 | 0 |
| live | 24 | 1.2 / 1.9 | 1.2 / 1.9 | 14.1 / 430.8 | 24 | 0 | 0 | 0 | 0 |

Memory after opening (median of the launches); a threshold applies to growth only, see the session.

| extension host RSS (MB) | host heap (MB) | webview JS heap (MB) | webview elements | DOM nodes | renderer processes (MB) |
|---|---|---|---|---|---|
| 433.4 | 138.6 | 7.7 | 36169 | 103984 | 1241.8 |

Child processes seen: conhost.exe, copilot-runtime.exe, onedrive.sync.service.exe.

| journey | CPU while it runs (percent of one core) |
|---|---|
| comment | extension host 30.3, renderer 17.9, code other 4.7, gpu 2.2, main 1.5, utility 0.8 |
| type | renderer 34.4, extension host 20.3, code other 13.6, gpu 1.3 |
| live | extension host 17.2, renderer 10.9, code other 6.2, gpu 0.6, main 0.3, child onedrive.sync.service.exe 0.1, utility 0.1 |

## Document comments

1992900 bytes, 15227 lines, 400 threads; 3 launch(es); SHA-256 4ba3bce9b2ffc413.

| figure (ms) | threshold | median | p95 | samples | over |
|---|---|---|---|---|---|
| Comment button to compose box | 100 | 113.1 | 135.1 | 15 | yes |
| Save to highlight (comment creation) | 500 | 1850.4 | 2611.8 | 15 | yes |
| edit-mode toggle | 100 | 179 | 189 | 6 | yes |
| edit-mode leave (last toggle, after three commits) | 100 | 152 | 179 | 3 | yes |
| block open (click to editor) | 100 | 227.8 | 267.2 | 9 | yes |
| keystroke in preview editor | 100 | 33.9 | 47.9 | 135 |  |
| block commit to re-rendered | 500 | 277.5 | 350.5 | 9 |  |
| keystroke in source editor to preview | 100 | 137.6 | 168.1 | 24 | yes |
| thread first action (move into the document) to the reply shown | 500 | 2009.2 | 2543.3 | 9 | yes |
| thread Reply to the reply shown | 500 | 529.4 | 663.9 | 9 | yes |
| thread Resolve to the resolved state shown | 500 | 263 | 315.3 | 9 |  |
| thread Reopen to the open state shown | 500 | 85.8 | 97.3 | 9 |  |
| thread Delete to the thread gone | 500 | 315.7 | 1440.6 | 9 |  |

Full page document assignments during each journey, per launch (information, never a failure).

| journey | per launch | total |
|---|---|---|
| comment | 0, 0, 0 | 0 |
| type | 0, 0, 0 | 0 |
| live | 0, 0, 0 | 0 |
| thread | 0, 0, 0 | 0 |

Thread updates that fell back to a render during each journey, per launch (information, never a failure).

| journey | per launch | total |
|---|---|---|
| comment | 0, 0, 0 | 0 |

Content patches: host gaps in ms, median / max (post to receipt; delivery, from the start of the delivery wait; receipt to ready).

| journey | patches | post to receipt | delivery | receipt to ready | receipt before ready | ready over 2 s without an earlier receipt | delivery over 2000 ms | no receipt | no ready |
|---|---|---|---|---|---|---|---|---|---|
| type | 9 | 1.6 / 2.8 | 1.6 / 2.8 | 72 / 171.4 | 9 | 0 | 0 | 0 | 0 |
| live | 24 | 1.2 / 1.6 | 1.2 / 1.6 | 15.5 / 30.8 | 24 | 0 | 0 | 0 | 0 |

Memory after opening (median of the launches); a threshold applies to growth only, see the session.

| extension host RSS (MB) | host heap (MB) | webview JS heap (MB) | webview elements | DOM nodes | renderer processes (MB) |
|---|---|---|---|---|---|
| 388.3 | 139.1 | 8.5 | 24317 | 75947 | 1119.8 |

Child processes seen: conhost.exe, copilot-runtime.exe.

| journey | CPU while it runs (percent of one core) |
|---|---|
| comment | renderer 32, extension host 22.4, code other 3.4, gpu 1.9, main 1.5, utility 0.9 |
| type | renderer 45.4, extension host 14.9, code other 8.6, gpu 1.6 |
| live | extension host 15.9, renderer 9.3, code other 4.8, gpu 0.7, main 0.1, utility 0.1 |

## Work session

10 minutes, 8 cycle(s). Threshold: memory that grows and does not come back.

| memory | at start | first cycle | last cycle | slope per cycle | rest, all closed |
|---|---|---|---|---|---|
| extension host heap (MB) | 96.7 | 127.8 | 122.8 | -0.4 | 122.9 |
| extension host RSS (MB) | 260.7 | 315.8 | 309.2 | -3.1 | 308.3 |
| webview JS heap, previews open (MB) | - | 51.4 | 51.7 | 0 | - |
| webview elements, previews open | - | 15699 | 15699 | 0 | - |
| renderer processes, everything closed (MB) | 689.9 | 1149.4 | 1334.3 | 17.6 | 1282.4 |

Child processes seen: conhost.exe, copilot-runtime.exe.

CPU at rest over 120 s (percent of one core), no numeric limit, judged by reading: all closed: renderer 1.5, extension host 1.2, gpu 0.2, main 0.1, utility 0.1; one preview open: renderer 2.4, extension host 1.3, utility 0.2, gpu 0.1.

## Launches

| launch | exit | seconds | waited for a quiet machine (s) | load before (%) | load after (%) |
|---|---|---|---|---|---|
| 500k-1 | 0 | 266 | 151 | 19 | 20 |
| 500k-2 | 0 | 266 | 201 | 19 | 20 |
| 500k-3 | 0 | 268 | 492 | 20 | 18 |
| 2m-1 | 0 | 311 | 51 | 20 | 19 |
| 2m-2 | 0 | 324 | 742 | 18 | 22 |
| 2m-3 | 0 | 311 | 91 | 32 | 24 |
| diagrams-1 | 0 | 244 | 843 | 20 | 18 |
| diagrams-2 | 0 | 244 | 81 | 19 | 20 |
| diagrams-3 | 0 | 242 | 993 | 22 | 17 |
| nesting-1 | 0 | 241 | 352 | 20 | 22 |
| nesting-2 | 0 | 242 | 1803 | 20 | 60 |
| nesting-3 | 0 | 244 | 41 | 21 | 24 |
| comments-1 | 0 | 259 | 482 | 36 | 28 |
| comments-2 | 0 | 261 | 1273 | 20 | 33 |
| comments-3 | 0 | 270 | 1803 | 26 | 22 |
| session | 0 | 877 | 1413 | 18 | 21 |
