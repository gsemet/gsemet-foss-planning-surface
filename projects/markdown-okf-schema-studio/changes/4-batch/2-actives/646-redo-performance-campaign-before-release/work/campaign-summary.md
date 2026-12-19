# Performance campaign

Commit `77a1f1ea0d14bc0e7ecadc218ce6d40e2a46de63`, started 2026-12-18T23:28:01.292Z.

Machine: AMD Ryzen 7 7800X3D 8-Core Processor (16 logical processors), 31 GB, Windows 11 Home (10.0.26200).

Versions: VS Code 1.151.0, Electron 43.8.13, extension host Node 24.22.3, system Node 24.22.2, extension 1.17.0, PlantUML JAR false.

Thresholds are information: a figure over one never fails the command.

## Failures

- 500k-1: thread failed: TimeoutError: locator.click: Timeout 180000ms exceeded.
Call log:
[2m  - waiting for locator('[data-okf-comment-popover] [data-okf-comment-resolve]')[22m
[2m    - locator resolved to <button type="button" data-okf-comment-resolve="true">Resolve</button>[22m
[2m  - attempting click action[22m
[2m    2 × waiting for element to be visible, enabled and stable[22m
[2m      - element is visible, enabled and stable[22m
[2m      - scrolling into view if needed[22m
[2m      - done scrolling[22m
[2m      - element is outside of the viewport[22m
[2m    - retrying click action[22m
[2m    - waiting 20ms[22m
[2m    2 × waiting for element to be visible, enabled and stable[22m
[2m      - element is visible, enabled and stable[22m
[2m      - scrolling into view if needed[22m
[2m      - done scrolling[22m
[2m      - element is outside of the viewport[22m
[2m    - retrying click action[22m
[2m      - waiting 100ms[22m
[2m    336 × waiting for element to be visible, enabled and stable[22m
[2m        - element is visible, enabled and stable[22m
[2m        - scrolling into view if needed[22m
[2m        - done scrolling[22m
[2m        - element is outside of the viewport[22m
[2m      - retrying click action[22m
[2m        - waiting 500ms[22m

- 500k-2: thread failed: TimeoutError: locator.click: Timeout 180000ms exceeded.
Call log:
[2m  - waiting for locator('[data-okf-comment-popover] [data-okf-comment-resolve]')[22m
[2m    - locator resolved to <button type="button" data-okf-comment-resolve="true">Resolve</button>[22m
[2m  - attempting click action[22m
[2m    2 × waiting for element to be visible, enabled and stable[22m
[2m      - element is visible, enabled and stable[22m
[2m      - scrolling into view if needed[22m
[2m      - done scrolling[22m
[2m      - element is outside of the viewport[22m
[2m    - retrying click action[22m
[2m    - waiting 20ms[22m
[2m    2 × waiting for element to be visible, enabled and stable[22m
[2m      - element is visible, enabled and stable[22m
[2m      - scrolling into view if needed[22m
[2m      - done scrolling[22m
[2m      - element is outside of the viewport[22m
[2m    - retrying click action[22m
[2m      - waiting 100ms[22m
[2m    336 × waiting for element to be visible, enabled and stable[22m
[2m        - element is visible, enabled and stable[22m
[2m        - scrolling into view if needed[22m
[2m        - done scrolling[22m
[2m        - element is outside of the viewport[22m
[2m      - retrying click action[22m
[2m        - waiting 500ms[22m

- 500k-3: thread failed: TimeoutError: locator.click: Timeout 180000ms exceeded.
Call log:
[2m  - waiting for locator('[data-okf-comment-popover] [data-okf-comment-resolve]')[22m
[2m    - locator resolved to <button type="button" data-okf-comment-resolve="true">Resolve</button>[22m
[2m  - attempting click action[22m
[2m    2 × waiting for element to be visible, enabled and stable[22m
[2m      - element is visible, enabled and stable[22m
[2m      - scrolling into view if needed[22m
[2m      - done scrolling[22m
[2m      - element is outside of the viewport[22m
[2m    - retrying click action[22m
[2m    - waiting 20ms[22m
[2m    2 × waiting for element to be visible, enabled and stable[22m
[2m      - element is visible, enabled and stable[22m
[2m      - scrolling into view if needed[22m
[2m      - done scrolling[22m
[2m      - element is outside of the viewport[22m
[2m    - retrying click action[22m
[2m      - waiting 100ms[22m
[2m    336 × waiting for element to be visible, enabled and stable[22m
[2m        - element is visible, enabled and stable[22m
[2m        - scrolling into view if needed[22m
[2m        - done scrolling[22m
[2m        - element is outside of the viewport[22m
[2m      - retrying click action[22m
[2m        - waiting 500ms[22m

- 2m-1: thread failed: TimeoutError: locator.click: Timeout 180000ms exceeded.
Call log:
[2m  - waiting for locator('[data-okf-comment-popover] [data-okf-comment-resolve]')[22m
[2m    - locator resolved to <button type="button" data-okf-comment-resolve="true">Resolve</button>[22m
[2m  - attempting click action[22m
[2m    2 × waiting for element to be visible, enabled and stable[22m
[2m      - element is visible, enabled and stable[22m
[2m      - scrolling into view if needed[22m
[2m      - done scrolling[22m
[2m      - element is outside of the viewport[22m
[2m    - retrying click action[22m
[2m    - waiting 20ms[22m
[2m    2 × waiting for element to be visible, enabled and stable[22m
[2m      - element is visible, enabled and stable[22m
[2m      - scrolling into view if needed[22m
[2m      - done scrolling[22m
[2m      - element is outside of the viewport[22m
[2m    - retrying click action[22m
[2m      - waiting 100ms[22m
[2m    332 × waiting for element to be visible, enabled and stable[22m
[2m        - element is visible, enabled and stable[22m
[2m        - scrolling into view if needed[22m
[2m        - done scrolling[22m
[2m        - element is outside of the viewport[22m
[2m      - retrying click action[22m
[2m        - waiting 500ms[22m

- 2m-2: thread failed: TimeoutError: locator.click: Timeout 180000ms exceeded.
Call log:
[2m  - waiting for locator('[data-okf-comment-popover] [data-okf-comment-resolve]')[22m
[2m    - locator resolved to <button type="button" data-okf-comment-resolve="true">Resolve</button>[22m
[2m  - attempting click action[22m
[2m    2 × waiting for element to be visible, enabled and stable[22m
[2m      - element is visible, enabled and stable[22m
[2m      - scrolling into view if needed[22m
[2m      - done scrolling[22m
[2m      - element is outside of the viewport[22m
[2m    - retrying click action[22m
[2m    - waiting 20ms[22m
[2m    2 × waiting for element to be visible, enabled and stable[22m
[2m      - element is visible, enabled and stable[22m
[2m      - scrolling into view if needed[22m
[2m      - done scrolling[22m
[2m      - element is outside of the viewport[22m
[2m    - retrying click action[22m
[2m      - waiting 100ms[22m
[2m    331 × waiting for element to be visible, enabled and stable[22m
[2m        - element is visible, enabled and stable[22m
[2m        - scrolling into view if needed[22m
[2m        - done scrolling[22m
[2m        - element is outside of the viewport[22m
[2m      - retrying click action[22m
[2m        - waiting 500ms[22m

- 2m-3: thread failed: TimeoutError: locator.click: Timeout 180000ms exceeded.
Call log:
[2m  - waiting for locator('[data-okf-comment-popover] [data-okf-comment-resolve]')[22m
[2m    - locator resolved to <button type="button" data-okf-comment-resolve="true">Resolve</button>[22m
[2m  - attempting click action[22m
[2m    2 × waiting for element to be visible, enabled and stable[22m
[2m      - element is visible, enabled and stable[22m
[2m      - scrolling into view if needed[22m
[2m      - done scrolling[22m
[2m      - element is outside of the viewport[22m
[2m    - retrying click action[22m
[2m    - waiting 20ms[22m
[2m    2 × waiting for element to be visible, enabled and stable[22m
[2m      - element is visible, enabled and stable[22m
[2m      - scrolling into view if needed[22m
[2m      - done scrolling[22m
[2m      - element is outside of the viewport[22m
[2m    - retrying click action[22m
[2m      - waiting 100ms[22m
[2m    331 × waiting for element to be visible, enabled and stable[22m
[2m        - element is visible, enabled and stable[22m
[2m        - scrolling into view if needed[22m
[2m        - done scrolling[22m
[2m        - element is outside of the viewport[22m
[2m      - retrying click action[22m
[2m        - waiting 500ms[22m


## Document 500k

507387 bytes, 3869 lines, 100 threads; 3 launch(es); SHA-256 86725b6a8ce9d87d.

| figure (ms) | threshold | median | p95 | samples | over |
|---|---|---|---|---|---|
| open, first readable content | 2000 | 802.1 | 1061.6 | 9 |  |
| open, complete with every diagram | none | 2009.4 | 2682.2 | 9 |  |
| scroll, wheel to frame | 100 | 10.2 | 26.2 | 90 |  |
| selection to Comment button | 100 | 13.6 | 18.9 | 24 |  |
| Comment button to compose box | 100 | 113 | 159.7 | 15 | yes |
| Save to highlight (comment creation) | 500 | 369.4 | 853.5 | 15 |  |
| edit-mode toggle | 100 | 91 | 111 | 6 |  |
| edit-mode leave (last toggle, after three commits) | 100 | 82 | 85 | 3 |  |
| block open (click to editor) | 100 | 63.1 | 90.5 | 9 |  |
| keystroke in preview editor | 100 | 17.9 | 18.5 | 135 |  |
| block commit to re-rendered | 500 | 113.7 | 159 | 9 |  |
| keystroke in source editor to preview | 100 | 90.4 | 107.3 | 24 |  |

Full page document assignments during each journey, per launch (information, never a failure).

| journey | per launch | total |
|---|---|---|
| scroll | 0, 0, 0 | 0 |
| select | 0, 0, 0 | 0 |
| comment | 0, 0, 0 | 0 |
| type | 0, 0, 0 | 0 |
| live | 0, 0, 0 | 0 |

Content patches: host gaps in ms, median / max (post to receipt; delivery, from the start of the delivery wait; receipt to ready).

| journey | patches | post to receipt | delivery | receipt to ready | receipt before ready | ready over 2 s without an earlier receipt | delivery over 2000 ms | no receipt | no ready |
|---|---|---|---|---|---|---|---|---|---|
| type | 9 | 1.3 / 1.6 | 1.3 / 1.6 | 23.5 / 29 | 9 | 0 | 0 | 0 | 0 |
| live | 24 | 1.1 / 2.4 | 1.1 / 2.4 | 5.4 / 11.6 | 24 | 0 | 0 | 0 | 0 |

Memory after opening (median of the launches); a threshold applies to growth only, see the session.

| extension host RSS (MB) | host heap (MB) | webview JS heap (MB) | webview elements | DOM nodes | renderer processes (MB) |
|---|---|---|---|---|---|
| 382.5 | 111.4 | 49 | 15728 | 46160 | 1009.3 |

Child processes seen: conhost.exe, copilot-runtime.exe.

| journey | CPU while it runs (percent of one core) |
|---|---|
| open | renderer 98.9, extension host 24, main 13.5, gpu 3.4, utility 1.9, code other 0.4 |
| comment | renderer 19.1, extension host 14.7, gpu 2.6, code other 1.4, main 1.3 |
| type | renderer 10.1, extension host 6.7, code other 1.6 |
| live | extension host 8.4, renderer 7.3, code other 1.8, gpu 0.5, main 0.2, utility 0.1 |

## Document 2m

2026526 bytes, 15415 lines, 400 threads; 3 launch(es); SHA-256 36efa232286750ea.

| figure (ms) | threshold | median | p95 | samples | over |
|---|---|---|---|---|---|
| open, first readable content | 2000 | 978.1 | 2007.7 | 9 |  |
| open, complete with every diagram | none | 8619.3 | 9663.6 | 9 |  |
| scroll, wheel to frame | 100 | 22.7 | 28.2 | 90 |  |
| selection to Comment button | 100 | 20 | 25 | 24 |  |
| Comment button to compose box | 100 | 487.4 | 617.9 | 15 | yes |
| Save to highlight (comment creation) | 500 | 2949.8 | 3681.7 | 15 | yes |
| edit-mode toggle | 100 | 345 | 548 | 6 | yes |
| edit-mode leave (last toggle, after three commits) | 100 | 299 | 416 | 3 | yes |
| block open (click to editor) | 100 | 213.1 | 346.6 | 9 | yes |
| keystroke in preview editor | 100 | 31.8 | 45.5 | 135 |  |
| block commit to re-rendered | 500 | 304.9 | 430.5 | 9 |  |
| keystroke in source editor to preview | 100 | 233.7 | 263.6 | 24 | yes |

Full page document assignments during each journey, per launch (information, never a failure).

| journey | per launch | total |
|---|---|---|
| scroll | 0, 0, 0 | 0 |
| select | 0, 0, 0 | 0 |
| comment | 3, 2, 3 | 8 |
| type | 0, 0, 0 | 0 |
| live | 0, 0, 0 | 0 |

Content patches: host gaps in ms, median / max (post to receipt; delivery, from the start of the delivery wait; receipt to ready).

| journey | patches | post to receipt | delivery | receipt to ready | receipt before ready | ready over 2 s without an earlier receipt | delivery over 2000 ms | no receipt | no ready |
|---|---|---|---|---|---|---|---|---|---|
| type | 9 | 1.3 / 5.4 | 1.3 / 5.4 | 65.1 / 168.3 | 9 | 0 | 0 | 0 | 0 |
| live | 24 | 1.3 / 1.9 | 1.3 / 1.9 | 14.3 / 40.3 | 24 | 0 | 0 | 0 | 0 |

Memory after opening (median of the launches); a threshold applies to growth only, see the session.

| extension host RSS (MB) | host heap (MB) | webview JS heap (MB) | webview elements | DOM nodes | renderer processes (MB) |
|---|---|---|---|---|---|
| 345.7 | 144.2 | 66.6 | 62449 | 182265 | 1194.7 |

Child processes seen: conhost.exe, copilot-runtime.exe.

| journey | CPU while it runs (percent of one core) |
|---|---|
| open | renderer 112.1, extension host 19.9, main 10.2, gpu 2, utility 0.9, code other 0.6 |
| comment | renderer 75.1, extension host 24, main 3.4, code other 2.8, gpu 1.9, utility 0.1 |
| type | renderer 36.5, extension host 19.2, code other 9.8, gpu 2.1, main 1 |
| live | extension host 17.5, renderer 14.4, code other 5.6, gpu 1.1, main 0.6 |

## Document diagrams

1992470 bytes, 15985 lines, 0 threads; 3 launch(es); SHA-256 f7ccadb1dd08aac8.

| figure (ms) | threshold | median | p95 | samples | over |
|---|---|---|---|---|---|
| Comment button to compose box | 100 | 340 | 389.4 | 15 | yes |
| Save to highlight (comment creation) | 500 | 675.3 | 1329.4 | 15 | yes |
| edit-mode toggle | 100 | 147.5 | 175 | 6 | yes |
| edit-mode leave (last toggle, after three commits) | 100 | 135 | 135 | 3 | yes |
| block open (click to editor) | 100 | 187.3 | 243.9 | 9 | yes |
| keystroke in preview editor | 100 | 32.9 | 45.9 | 135 |  |
| block commit to re-rendered | 500 | 271.4 | 387.7 | 9 |  |
| keystroke in source editor to preview | 100 | 129.7 | 148.1 | 24 | yes |

Full page document assignments during each journey, per launch (information, never a failure).

| journey | per launch | total |
|---|---|---|
| comment | 0, 0, 0 | 0 |
| type | 0, 0, 0 | 0 |
| live | 0, 0, 0 | 0 |

Content patches: host gaps in ms, median / max (post to receipt; delivery, from the start of the delivery wait; receipt to ready).

| journey | patches | post to receipt | delivery | receipt to ready | receipt before ready | ready over 2 s without an earlier receipt | delivery over 2000 ms | no receipt | no ready |
|---|---|---|---|---|---|---|---|---|---|
| type | 9 | 1.7 / 4.1 | 1.7 / 4.1 | 84.6 / 153.1 | 9 | 0 | 0 | 0 | 0 |
| live | 24 | 1.3 / 2.5 | 1.3 / 2.5 | 14.6 / 16.4 | 24 | 0 | 0 | 0 | 0 |

Memory after opening (median of the launches); a threshold applies to growth only, see the session.

| extension host RSS (MB) | host heap (MB) | webview JS heap (MB) | webview elements | DOM nodes | renderer processes (MB) |
|---|---|---|---|---|---|
| 416.9 | 140.5 | 65.9 | 49339 | 147844 | 1258 |

Child processes seen: conhost.exe, copilot-runtime.exe.

| journey | CPU while it runs (percent of one core) |
|---|---|
| comment | extension host 25.9, renderer 23.6, code other 3.6, gpu 2.7, main 1.8, utility 0.9 |
| type | renderer 40, extension host 13.5, code other 7.9 |
| live | extension host 15.2, renderer 11.7, code other 4.5, gpu 0.4, main 0.1 |

## Document nesting

1992658 bytes, 14427 lines, 0 threads; 3 launch(es); SHA-256 89a43d93bb55eb0e.

| figure (ms) | threshold | median | p95 | samples | over |
|---|---|---|---|---|---|
| Comment button to compose box | 100 | 223.2 | 249.1 | 15 | yes |
| Save to highlight (comment creation) | 500 | 792.2 | 1441.7 | 15 | yes |
| edit-mode toggle | 100 | 298 | 376 | 6 | yes |
| edit-mode leave (last toggle, after three commits) | 100 | 294 | 300 | 3 | yes |
| block open (click to editor) | 100 | 270.5 | 665.8 | 9 | yes |
| keystroke in preview editor | 100 | 30.6 | 49.9 | 135 |  |
| block commit to re-rendered | 500 | 371.9 | 965.3 | 9 |  |
| keystroke in source editor to preview | 100 | 221.6 | 383.5 | 24 | yes |

Full page document assignments during each journey, per launch (information, never a failure).

| journey | per launch | total |
|---|---|---|
| comment | 0, 0, 0 | 0 |
| type | 0, 0, 0 | 0 |
| live | 0, 0, 0 | 0 |

Content patches: host gaps in ms, median / max (post to receipt; delivery, from the start of the delivery wait; receipt to ready).

| journey | patches | post to receipt | delivery | receipt to ready | receipt before ready | ready over 2 s without an earlier receipt | delivery over 2000 ms | no receipt | no ready |
|---|---|---|---|---|---|---|---|---|---|
| type | 9 | 1.5 / 3.7 | 1.5 / 3.7 | 161.7 / 758 | 9 | 0 | 0 | 0 | 0 |
| live | 24 | 1.1 / 2.2 | 1.1 / 2.2 | 13.3 / 532.3 | 24 | 0 | 0 | 0 | 0 |

Memory after opening (median of the launches); a threshold applies to growth only, see the session.

| extension host RSS (MB) | host heap (MB) | webview JS heap (MB) | webview elements | DOM nodes | renderer processes (MB) |
|---|---|---|---|---|---|
| 434.6 | 138.5 | 7.7 | 36169 | 103984 | 1238.5 |

Child processes seen: conhost.exe, copilot-runtime.exe.

| journey | CPU while it runs (percent of one core) |
|---|---|
| comment | extension host 28.9, renderer 19.9, code other 4.5, gpu 2.4, main 1.6, utility 0.9 |
| type | renderer 36.9, extension host 15.2, code other 9.5, gpu 1.1 |
| live | extension host 17, renderer 11, code other 5.9, gpu 0.5, main 0.2 |

## Document comments

1992900 bytes, 15227 lines, 400 threads; 3 launch(es); SHA-256 4ba3bce9b2ffc413.

| figure (ms) | threshold | median | p95 | samples | over |
|---|---|---|---|---|---|
| Comment button to compose box | 100 | 149.1 | 232.1 | 15 | yes |
| Save to highlight (comment creation) | 500 | 2669.7 | 3278.9 | 15 | yes |
| edit-mode toggle | 100 | 159 | 177 | 6 | yes |
| edit-mode leave (last toggle, after three commits) | 100 | 136 | 148 | 3 | yes |
| block open (click to editor) | 100 | 212.8 | 522.5 | 9 | yes |
| keystroke in preview editor | 100 | 29.9 | 38.8 | 135 |  |
| block commit to re-rendered | 500 | 254 | 553.6 | 9 |  |
| keystroke in source editor to preview | 100 | 133.3 | 236.1 | 24 | yes |

Full page document assignments during each journey, per launch (information, never a failure).

| journey | per launch | total |
|---|---|---|
| comment | 2, 3, 3 | 8 |
| type | 0, 0, 0 | 0 |
| live | 0, 0, 0 | 0 |

Content patches: host gaps in ms, median / max (post to receipt; delivery, from the start of the delivery wait; receipt to ready).

| journey | patches | post to receipt | delivery | receipt to ready | receipt before ready | ready over 2 s without an earlier receipt | delivery over 2000 ms | no receipt | no ready |
|---|---|---|---|---|---|---|---|---|---|
| type | 9 | 1.3 / 3.5 | 1.3 / 3.5 | 80.1 / 461.4 | 9 | 0 | 0 | 0 | 0 |
| live | 24 | 1.2 / 1.9 | 1.2 / 1.9 | 15.6 / 125.7 | 24 | 0 | 0 | 0 | 0 |

Memory after opening (median of the launches); a threshold applies to growth only, see the session.

| extension host RSS (MB) | host heap (MB) | webview JS heap (MB) | webview elements | DOM nodes | renderer processes (MB) |
|---|---|---|---|---|---|
| 385.8 | 138.9 | 8.5 | 24317 | 75947 | 1059.7 |

Child processes seen: conhost.exe, copilot-runtime.exe.

| journey | CPU while it runs (percent of one core) |
|---|---|
| comment | renderer 53.9, extension host 20.7, code other 2.9, gpu 2.3, main 1.1, utility 0.5 |
| type | renderer 32.8, extension host 18.4, code other 9.8, gpu 1.9 |
| live | extension host 14.5, renderer 11.3, code other 5, gpu 0.4, main 0.2, utility 0.1 |

## Work session

10 minutes, 8 cycle(s). Threshold: memory that grows and does not come back.

| memory | at start | first cycle | last cycle | slope per cycle | rest, all closed |
|---|---|---|---|---|---|
| extension host heap (MB) | 96.6 | 127.7 | 122.7 | -0.4 | 122.8 |
| extension host RSS (MB) | 263.3 | 318.8 | 315.9 | 0.6 | 314.8 |
| webview JS heap, previews open (MB) | - | 51.4 | 51.7 | 0 | - |
| webview elements, previews open | - | 15699 | 15699 | 0 | - |
| renderer processes, everything closed (MB) | 687.5 | 1145.4 | 1225.8 | 10.2 | 1163.3 |

Child processes seen: conhost.exe, copilot-runtime.exe, git.exe.

CPU at rest over 120 s (percent of one core), no numeric limit, judged by reading: all closed: renderer 1.8, extension host 1, main 0.1, gpu 0.1, utility 0.1; one preview open: renderer 1.8, extension host 1, gpu 0.2, utility 0.1.

## Launches

| launch | exit | seconds | waited for a quiet machine (s) | load before (%) | load after (%) |
|---|---|---|---|---|---|
| 500k-1 | 0 | 413 | 41 | 35 | 13 |
| 500k-2 | 0 | 414 | 21 | 13 | 26 |
| 500k-3 | 0 | 415 | 91 | 24 | 15 |
| 2m-1 | 0 | 484 | 21 | 14 | 14 |
| 2m-2 | 0 | 477 | 21 | 14 | 41 |
| 2m-3 | 0 | 484 | 41 | 17 | 14 |
| diagrams-1 | 0 | 179 | 41 | 12 | 14 |
| diagrams-2 | 0 | 179 | 21 | 16 | 14 |
| diagrams-3 | 0 | 178 | 21 | 15 | 15 |
| nesting-1 | 0 | 178 | 21 | 13 | 14 |
| nesting-2 | 0 | 176 | 21 | 15 | 27 |
| nesting-3 | 0 | 176 | 61 | 25 | 40 |
| comments-1 | 0 | 181 | 31 | 37 | 14 |
| comments-2 | 0 | 182 | 51 | 12 | 14 |
| comments-3 | 0 | 185 | 51 | 14 | 14 |
| session | 0 | 875 | 51 | 14 | 13 |
