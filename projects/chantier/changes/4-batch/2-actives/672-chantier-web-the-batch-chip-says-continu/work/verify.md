# CR-672 verification

Result: VERIFIED.
Head: b7ccf2bce62dcbe4d0d6db2bef1c0cbf9a622b5e
open: none
For the Driver: four before/after pairs for the PR in `verifier/evidence/before-after.md`; no `No screenshot:` line is needed.

Judged SHA for every claim: b7ccf2bce62dcbe4d0d6db2bef1c0cbf9a622b5e (before: 312e962). PR 714 head and worktree HEAD are that SHA, tree clean.
`<wt>` = the CR worktree, `<work>` = the CR's `work/`, `<cli>` = `<wt>/skills/chantier/scripts/cli`.
This second pass proves claim 6 only. The others are carried from the first pass at the same head.
The first pass ran the two test files below under the card's way out: the CR adds one and changes what the other covers (`batch-head.js`). No suite, gate or lint.

## 1. The board's state carries the recorded delivery
carried from b7ccf2b: same head, nothing changed.
`uv run --no-sync --project <wt> pytest <cli>/tests/test_board_batch_chip.py <cli>/tests/test_board_title_row.py -v`
-> `11 passed in 5.23s`; state rows `stack-continuous`, `stack-final`, `stack-None -> None`, `parallel-continuous -> None` PASSED.
Before: detached worktree of 312e962 with only the two new test files copied in, `test_board_batch_chip.py` -> `6 failed` (four `KeyError: 'delivery'`, two chip rows reading `Stack · ...`).

## 2. The stack with no delivery fails if the value comes from delivery_of
carried from b7ccf2b: same head, nothing changed.
`pytest ... -k state -p probe_delivery_of` (`<work>/verifier/probe_delivery_of.py` wraps `state._batch` at run time, no file edited)
-> `1 failed, 3 passed`: only `stack-None-None`, `assert 'continuous-stack' == None`.

## 3. Chip and tooltip, every row, both languages
carried from b7ccf2b: same head, nothing changed.
Node test (in claim 1's run): EN and FR PASSED. It asserts the chip for continuous, final, none, unknown, series, parallel, direct, closed record, GitLab; the tooltip as today's sentence plus the delivery's; GitLab says "MR" and not "PR"; the switch reads "Stack". Its four sentences match the specification's table.
Independent, in Chromium: `uv run --script <work>/verifier/layout.py head|base <web folder>` (logs `<work>/verifier/layout-head.log`, `layout-base.log`):
- head: `Continuous stack · Foreman` / `Stack continue · Foreman`, `Final stack · Foreman` / `Stack final · Foreman`, no delivery `Stack · Foreman`, series and parallel with a delivery `Series|Parallel · Foreman` (`Série|Parallèle`), direct `Final stack · direct`, closed `Stack · Foreman`; switch `Stack, Series|Série, Parallel|Parallèle`.
- base: `Stack · Foreman` (or `· direct`) for every stack row.
The probe loads the shipped `index.html`, CSS and `batch-head.js` by request interception, with `main.js` blanked: it is not the running board.

## 4. Title row structure unchanged
carried from b7ccf2b: same head, nothing changed.
`test_board_title_row.py`: 5 of 5 PASSED (claim 1's run). The `batch-head.js` diff is one line, `modeWords(batch.mode)` -> `modeWords(batch)`; `modeWords` has no other caller (grep).

## 5. Phone width: no overlap, nothing off screen
carried from b7ccf2b: same head, nothing changed.
Same probe, 375x812 and 320x700, EN and FR, seven cases each, at head: `overlap []`, `outside []`, `scrollWidth` = window width, focused tooltip inside the window.
320: `Continuous stack · Foreman` moves to its own line at x 12-192. 1400: one row, no overlap with the switch.
The probe put the chip and the legend pill on two rows at 375; the real board of claim 6 puts them on one row, with no overlap. The real image is the one to rely on.
Not measured: 320 px on the real board, and the surface-slots pill. The slot is `flex-wrap: wrap` (`css/views/batch.css`), unchanged.

## 6. Screenshots of the board's title row
Proved. Images, pairs and commands: `<work>/verifier/evidence/before-after.md`. Demo on a detached worktree of mine, at 312e962 then moved to b7ccf2b, with only `delivery` added to its demo `batch.json`; `scripts/docs_screenshots.py` unmodified.
- `just docs-screenshots-pr <out> <my worktree> batch` -> `wrote batch-pc.png`, `wrote batch-phone.png` (four runs: before and after, continuous and final).
- `uv run --script scripts/docs_screenshots.py --out <out> --checkout <my worktree> --views batch --widths 375 --height 2000` -> `wrote batch-w375.png` (the same four).
Some runs also printed a `ConnectionResetError [WinError 10054]` traceback from asyncio while closing; each still wrote its images.

What the images show:

| Delivery | Width | Before (312e962) | After (b7ccf2b) |
| --- | --- | --- | --- |
| continuous | 1400 | `Stack · Foreman` | `Continuous stack · Foreman` |
| continuous | 375 | `Stack · Foreman` | `Continuous stack · Foreman` |
| final | 1400 | `Stack · Foreman` | `Final stack · Foreman` |
| final | 375 | `Stack · Foreman` | `Final stack · Foreman` |

At both widths the chip sits beside the "States and arrows" legend pill, with no overlap and nothing cut. The switch still reads "Stack" (laptop).

The look, on each of the eight files (the two before files of one size are byte-identical, `sha256sum`, so opened once): no username, no home folder, no local path.

Limit: the 375 px images are a mouse window, not the script's 375x812 touch phone. The phone view opens the page scrolled past the title row, at the base too, so its images showed no title row and were removed. The only `pointer: coarse` rule (`css/views/batch-views.css:189`) sets the view frame's scrolling, not the title row. French is not captured (claim 3 covers its words).

Two tool refusals during this pass:
- My first detached worktree was beside the CR worktree. Setting `delivery` there was refused: `refused: a shell write to <home>/Projets/chantier.worktrees/batch-37-CR-672-verify/docs/demo/projects/shop-api/changes/4-batch/batch.json is outside the folders this agent may write in (<home>/Projets/chantier.worktrees/batch-37-CR-672; <home>/Projets/gsemet-foss-planning-surface/projects/chantier/changes/4-batch/2-actives/672-chantier-web-the-batch-chip-says-continu); the shell follows the same rule as Write and Edit`. The file was not written. I removed that worktree and made mine under `<wt>/build/verifier-base` (gitignored, inside an allowed folder), now removed with `build/`. The CR worktree's `docs/demo/` was never edited and `git status` is clean.
- A removal check denied a command deleting my unused phone images through unguarded variables. I ran it with the guarded form the check gave.

No process of mine is left; the user's board (PID 43800) was not touched and is running.

## 7. Out of scope left alone
carried from b7ccf2b: same head, nothing changed.
`git diff --stat 312e962 HEAD`: 9 files. No change under `status/`, `stack_words.py`, `docs/demo/`, `docs/chantier-web/`, `css/`, `en-mr.js`, `fr-mr.js`; `VIEW_KEYS` has no `delivery`.
The words are in `en-batch.js` / `fr-batch.js`, not the `en.js` / `fr.js` the specification names (299 and 300 lines); claim 3 shows they load.

## 8. Documents
carried from b7ccf2b: same head, nothing changed.
The diff adds the sentence to `DESIGN.md` ("The Batch page's title row") and to `docs/chantier-web.md`; both agree with claim 3 (the delivery is named; none, and a closed record, read "Stack").

## 9. A switch shows at the next refresh
carried from b7ccf2b: same head, nothing changed.
Read, not run live: `commands/orders_apply.py` `_delivery` sets `b.record.delivery`, `board/state.py` `_batch` reads `d.delivery`, and claim 1's state test writes `batch.json` and reads the new value through `project_state`. No new mechanism in the diff.

## 10. CI at the head
carried from b7ccf2b: same head, not read again.
`gh pr view 714 --json headRefOid,statusCheckRollup`, 04:53: `just scenario (ubuntu-latest)` SUCCESS (the project's long gate job), `just eval-dry-run (ubuntu-latest)` SUCCESS; five `just check` jobs and `eval-dry-run (windows-latest)` still queued or running; none red. No local gate log; a Windows `scenario` run, if this CR is the stack's top, is not recorded here.

## Note for the owner (not a failure)
`open` records a delivery only with `--delivery` (`core/records.py`: "absent reads so"). A stack opened with the default therefore reads `Stack`, not `Continuous stack`, and `order delivery --note continuous-stack` on it answers "already delivers" without writing (`orders_apply.py`). This is what the specification's third table row says (D1, not the owner's answer). This batch's own record holds `continuous-stack`.
