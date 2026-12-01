# Before and after, CR-531

Before: detached worktree of the base `0e7bcf5fd5207d50743015c209518304df32fa0a` (origin/main), `just dev`, `just requirements-report`, `npm run site`.
After: the CR worktree at the pushed head `add0b037d023d832abdfdb4940dc1cac30ce20ef`, `just requirements-report`, `npm run site`.
Reproduce: `node work/verifier/shots.cjs <out/site> <worktree> before|after work/verifier/evidence` (serves `out/site` on 127.0.0.1, Playwright Chromium, cream site, 1128 px wide unless stated).
Every image was opened: none shows the user name or the home folder (they hold site pages only). The base worktree was removed at the end.

| Pair | Page, region | Before shows | After shows |
| --- | --- | --- | --- |
| S1 | `docs/how-we-ship.html`, top | tables at content width, centred headers, "Chief of / Staff", "Release / driver", "1. Pick and / grill" wrapped; intro "follows one real release, 1.6.1" | tables span the column, headers left, those labels on one line; intro "then the steps of a release, from the last change to the Marketplace" |
| S2 | `docs/how-we-ship.html`, release section | "Release 1.6.1, hour by hour": swimlane, table of times, "In numbers"; "The same afternoon" | "How a release ships": the figure with a Step 1 frame over boxes 1-2 and a Step 2 frame over boxes 3-5 (who acts under each), the two-item list, no time; "After release 1.6.1, two remarks of the owner" |
| S3 | `docs/how-we-test.html`, figure and table | Where column, "Simulated bench" in the figure and table | no Where column, five columns, "Simulated VS Code host" in the figure box and table, "Real VS Code integration" on one line |
| S4a | `docs/how-we-test.html` at 420 px | table squeezed with the Where column, page width 420 | table in its own box, cut at the box edge (scrolls), page `scrollWidth` 420 = window |
| S4b | `contributing.html`, Architecture table, 1128 px | shrunk table, centred headers, folder labels wrapped (`src/core` / `/`) | full width, left headers, folder cells on one line (30 characters or fewer), the long "What it holds" cells wrap |
| S5 | `requirements/`, How it works | four boxes in a row, arrow from Code to Test | StRS to SwRS; Code with `@implements_req` pointing at the SwRS; `@tests_req` box under SwRS pointing at the SwRS ("any level"); `@tests_req` box under StRS pointing at the StRS ("simulated VS Code host"); `@accepts_req` box pointing at the StRS ("end to end in real VS Code"); dashed cross-cutting box to the SwRS; no arrow from the code to a test; the hint names the three markers |
| S6 | `requirements/`, The figures | 11 cards (5, 5, 1), including "164 known issues in 71 SwRS" | 10 cards, two rows of five, no known issues card; "Per area" table spans the width |
| S7 | `requirements/rendering-core/SwRS-MDOKFSTUDIO-CORE-081/`, S2 and S3 open | "Tested by" heading, paths and UNIT tags flush against the card border | the same list with 14 px side margin, aligned with the GIVEN text |
| S8 | `index.html`, README Cream / Dark table | pictures intact, centred headers | pictures intact in their column, headers left (guard: not broken) |
| S9 | `docs/user/comparison.html`, feature table | content-width table, centred headers | full width, left headers, long first cells still wrap |
