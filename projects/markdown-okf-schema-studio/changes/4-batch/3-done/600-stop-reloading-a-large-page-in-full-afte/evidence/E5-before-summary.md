# Performance campaign

Commit `2e9abc3e5ec2b6c9218de69f9f260eca011d115f` (with uncommitted changes), started 2026-12-12T02:59:48.687Z.

Machine: AMD Ryzen 7 7800X3D 8-Core Processor (16 logical processors), 31 GB, Windows 11 Home (10.0.26200).

Versions: VS Code 1.150.0, Electron 43.8.13, extension host Node 24.22.3, system Node 24.22.2, extension 1.16.0, PlantUML JAR false.

Thresholds are information: a figure over one never fails the command.

## Failures

- 2m-1: type failed: Error: probe: condition not met
- 2m-2: type failed: Error: probe: condition not met
- 2m-3: type failed: Error: probe: condition not met

## Document 2m

2026526 bytes, 15415 lines, 400 threads; 3 launch(es); SHA-256 36efa232286750ea.

| figure (ms) | threshold | median | p95 | samples | over |
|---|---|---|---|---|---|
| keystroke in source editor to preview | 100 | 3876.2 | 4139.5 | 24 | yes |

Full page document assignments during each journey, per launch (information, never a failure).

| journey | per launch | total |
|---|---|---|
| live | 0, 0, 0 | 0 |

Content patches: host gaps in ms, median / max (post to receipt; delivery, from the start of the delivery wait; receipt to ready).

| journey | patches | post to receipt | delivery | receipt to ready | receipt before ready | ready over 2 s without an earlier receipt | delivery over 2000 ms | no receipt | no ready |
|---|---|---|---|---|---|---|---|---|---|
| live | 24 | - | - | - | 0 | 0 | 0 | 24 | 24 |

Memory after opening (median of the launches); a threshold applies to growth only, see the session.

| extension host RSS (MB) | host heap (MB) | webview JS heap (MB) | webview elements | DOM nodes | renderer processes (MB) |
|---|---|---|---|---|---|
| 432.7 | 129.5 | 66.1 | 62449 | 182265 | 1365.4 |

Child processes seen: conhost.exe, copilot-runtime.exe.

| journey | CPU while it runs (percent of one core) |
|---|---|
| live | extension host 42.9, renderer 36.5, code other 2.8, gpu 0.5, main 0.1, utility 0.1 |

## Launches

| launch | exit | seconds | waited for a quiet machine (s) | load before (%) | load after (%) |
|---|---|---|---|---|---|
| 2m-1 | 0 | 307 | 31 | 2 | 3 |
| 2m-2 | 0 | 320 | 21 | 4 | 3 |
| 2m-3 | 0 | 317 | 21 | 2 | 3 |
