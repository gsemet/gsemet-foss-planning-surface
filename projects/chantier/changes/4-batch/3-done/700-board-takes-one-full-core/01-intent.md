# The Board takes one full core, and can stop listening on Windows

Filed on the user's yes (2026-12-27), when they accepted the Board restart.

Measured on Windows 11, chantier 0.19.0:

- A Board started 2026-12-25 had used 20.4 CPU-hours and was taking about 1 core (measured over 15 s). Its answers to the watcher had been slow, and a long gate went red on a loaded machine (CR-696); the link between the two is likely, not proven.
- After a restart on 2026-12-27 the new Board took 1.00 core over 90 s (196 s of CPU in 194 s of life), with 4 connections open and a `--seat`. So the load is steady from the start, not a leak that a restart clears.
- A second defect on the first restart attempt: `OSError: [WinError 64]` in asyncio's proactor accept loop ("Accept failed on a socket"), after which the process stayed alive and no longer listened on 0.0.0.0:8765. Every watcher then failed with "holds this surface and does not answer", and only `taskkill` on the Board cleared it.

Wanted: find where the CPU goes and bring an idle Board near zero; keep the Board listening (or make it exit) after a failed accept. Not grilled.
