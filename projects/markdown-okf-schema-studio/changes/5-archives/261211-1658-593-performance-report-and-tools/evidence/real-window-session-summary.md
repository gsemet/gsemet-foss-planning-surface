# Performance campaign

Commit `170f3d3d7b088c82eb21a7023def3e3a4933ba70` (with uncommitted changes), started 2026-12-11T10:58:48.279Z.

Machine: AMD Ryzen 7 7800X3D 8-Core Processor (16 logical processors), 31 GB, Windows 11 Home (10.0.26200).

Versions: VS Code 1.150.0, Electron 43.8.13, extension host Node 24.22.3, system Node 24.22.2, extension 1.16.0, PlantUML JAR false.

Thresholds are information: a figure over one never fails the command.

## Work session

2 minutes, 2 cycle(s). Threshold: memory that grows and does not come back.

| memory | at start | first cycle | last cycle | slope per cycle | rest, all closed |
|---|---|---|---|---|---|
| extension host heap (MB) | 96 | 121 | 122 | 1 | 122.1 |
| extension host RSS (MB) | 261 | 405.1 | 405.1 | 0 | 401.9 |
| webview JS heap, previews open (MB) | - | 51.4 | 51.7 | 0.3 | - |
| webview elements, previews open | - | 15703 | 15703 | 0 | - |
| renderer processes, everything closed (MB) | 676.3 | 1183.7 | 1282.7 | 99 | 1218.5 |

Child processes seen: conhost.exe, copilot-runtime.exe.

CPU at rest over 20 s (percent of one core), no threshold: all closed: renderer 0.7, extension host 0.5; one preview open: renderer 4, extension host 1.3.

## Launches

| launch | exit | seconds | waited for a quiet machine (s) | load before (%) | load after (%) |
|---|---|---|---|---|---|
| session | 0 | 255 | 60 | 34 | 43 |
