# Measures of the development cycle (2026-12-22)

Sources: batch-16 `events.jsonl`, `5-archives/batches/batch-15.json`, `gh run view` jobs and logs. Local figures: Windows, 16 logical processors, base b25bc32e, one run each.

## Pull request CI
Six runs with the visual stage (51070236202, 51065182605, 51054163887, 51044500568, 51042190331, 51036894574), minutes per job:

| Job | Range | Note |
| --- | --- | --- |
| `visual-4` | 13.3-15.6 | decides the wall time in all six |
| `visual-2` | 9.4-11.9 | |
| `visual-3` | 9.2-11.7 | |
| `static-windows` | 6.9-11.7 | |
| `static` | 6.3-8.7 | |
| `visual` (part 1) | 5.4-6.5 | |
| `viewer-graph` | 3.3-5.7 | |
| `security` | 3.0-3.8 | |
| `embed` | 2.0-2.6 | |
| `report` | 0.8-1.1 | runs after the visual jobs |

Successful runs took about 13 to 17 min in total, two took 25 (cause not looked at). Without the visual stage: 9.9 min (51126183113), 11.3 and 12.9 min (CR-658), decided by `static-windows` and `static`.

Inside run 51065182605 (one run):
- `ci-visual` steps 1 to 4: 311, 605, 502, 846 s (sum 2264 s). Each repeats about 75 s of compile, bundle and fixture rendering.
- In part 4 the `diagrams` document of the edit equality test (`test/host-web/editEqualityInChromium.test.ts`) alone takes 349 s, about 28 s per edit, against 2 to 8 s for most others. Part 2: its `blocks` document takes 280 s (Studio) and 184 s (page).
- The split of the parts (`VISUAL_PARTS`, `test/visual/capture.py`) was set on run 47632307349 (1.15.1), before the current equality times.
- `static`: `just check` 278 s, `unit` 265 s of it; `requirements-lint` 139 s. `static-windows`: 338 s, `unit` 318 s, `release-tests` 189 s.

## From the Driver's take to the hand-back
- Batch-16, ten CRs (651-660): none in 40 min or less. The shortest is CR-658 (documentation only): 68 min, of which 41 between the Inspector's approval and the first push (rebase and `just check`).
- Waits on local checks between approval and push: 657 15 min, 651 26, 653 29 and 40, 658 41, 656 48.
- Verifier: 657 75 min, 654 55 min, run after the CI, not beside it. CR-654's Verifier ran a real window and 10 repeated Chromium runs; CR-657's ran `just check` twice, cut by a 10 min limit.
- A push and a whole CI only to add the pull request number to the changelog line: 652, 653, 655, 656.
- A push and a whole CI only for a blank line before a heading of `requirements/tiers/log.md` after a restack: 653, 656, 659, 660. `just requirements-update` normalises that file; nothing runs it after a rebase.
- CR-653: a real `unit` regression was seen only by CI, because the local `unit` never ended.
- Batch-15: the "working" time of CRs with one or two rounds is 67 min at best (CR-625).

## Local `just check` on the owner's Windows machine: two causes, both reproduced
1. `release-tests`: `test/build/test_copilot_plugin_publish.py` copies the `node` found on PATH as `gh.exe`. With scoop that is a shim, which fails without its `.shim` file. 10 failed, 12 passed with the shim; 22 passed with the real `node.exe` first on PATH.
2. `unit` never ends: `cfmSpec.browser.test.js` needs `out/embed/host/`, which `just check` does not build. Without it, and with Chromium installed, its 4 tests fail in under 0.2 s each and the process never exits (stopped after 80 s, twice).
The three other site browser tests end (gallery 2 s, videos 10 s, layout 5 s, 12 of its 16 skipped).
Not measured: a whole `just check` once both causes are gone (CR-663 was measuring performance on this machine).
