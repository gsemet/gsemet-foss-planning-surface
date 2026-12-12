# Before and after (Costs page, demo folder, clock fixed 2026-06-18T10:30:00Z, light)
Before: 702554a (base, detached worktree). After: 7e99a1b (PR head).
Reproduce: docs_screenshots helpers (make_surface, start_board, fix_board_*) driven by Playwright on `mobile-app`, `v=costs&b=<batch>&lang=<lang>`.
Pairs (evidence/costs-<lang>-<batch>-<size>-<sha7>.png), all captured:
- fr batch-01 (older) 360 px: pill "Dernier" -> "Aller au dernier"
- fr batch-01 (older) 1400 px: same
- fr batch-02 (latest) 360 px and 1400 px: nothing beside the id, both before and after
- en batch-01 360 px: "Latest" -> "Go to latest" (after image only needed for text; both kept)
Looked at each PR image: no username, no home folder (paths shown are the demo's; the board shows none).
