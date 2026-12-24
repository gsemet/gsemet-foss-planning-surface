# CR-672 verification

Result: VERIFIED (behaviour). One evidence item was not captured: the screenshots.
Head: b7ccf2bce62dcbe4d0d6db2bef1c0cbf9a622b5e
UNVERIFIED: "6. Screenshots of the board's title row" (Windows path length stop)
Failed: none
For the Driver: the PR needs those screenshots, or a `No screenshot: <reason>` line.

Judged SHA for every claim: b7ccf2bce62dcbe4d0d6db2bef1c0cbf9a622b5e (before: 312e962). PR 714 head and worktree HEAD are that SHA, tree clean.
`<wt>` = the CR worktree, `<work>` = the CR's `work/`, `<cli>` = `<wt>/skills/chantier/scripts/cli`.
I ran the two test files below under the card's way out: the CR adds one and changes what the other covers (`batch-head.js`). No suite, gate or lint.

## 1. The board's state carries the recorded delivery
`uv run --no-sync --project <wt> pytest <cli>/tests/test_board_batch_chip.py <cli>/tests/test_board_title_row.py -v`
-> `11 passed in 5.23s`; state rows `stack-continuous`, `stack-final`, `stack-None -> None`, `parallel-continuous -> None` PASSED.
Before: detached worktree of 312e962 with only the two new test files copied in, `test_board_batch_chip.py` -> `6 failed` (four `KeyError: 'delivery'`, two chip rows reading `Stack · ...`).

## 2. The stack with no delivery fails if the value comes from delivery_of
`pytest ... -k state -p probe_delivery_of` (`<work>/verifier/probe_delivery_of.py` wraps `state._batch` at run time, no file edited)
-> `1 failed, 3 passed`: only `stack-None-None`, `assert 'continuous-stack' == None`.

## 3. Chip and tooltip, every row, both languages
Node test (in claim 1's run): EN and FR PASSED. It asserts the chip for continuous, final, none, unknown, series, parallel, direct, closed record, GitLab; the tooltip as today's sentence plus the delivery's; GitLab says "MR" and not "PR"; the switch reads "Stack". Its four sentences match the specification's table.
Independent, in Chromium: `uv run --script <work>/verifier/layout.py head|base <web folder>` (logs `<work>/verifier/layout-head.log`, `layout-base.log`):
- head: `Continuous stack · Foreman` / `Stack continue · Foreman`, `Final stack · Foreman` / `Stack final · Foreman`, no delivery `Stack · Foreman`, series and parallel with a delivery `Series|Parallel · Foreman` (`Série|Parallèle`), direct `Final stack · direct`, closed `Stack · Foreman`; switch `Stack, Series|Série, Parallel|Parallèle`.
- base: `Stack · Foreman` (or `· direct`) for every stack row.
The probe loads the shipped `index.html`, CSS and `batch-head.js` by request interception, with `main.js` blanked: it is not the running board.

## 4. Title row structure unchanged
`test_board_title_row.py`: 5 of 5 PASSED (claim 1's run). The `batch-head.js` diff is one line, `modeWords(batch.mode)` -> `modeWords(batch)`; `modeWords` has no other caller (grep).

## 5. Phone width: no overlap, nothing off screen
Same probe, 375x812 and 320x700, EN and FR, seven cases each, at head: `overlap []`, `outside []`, `scrollWidth` = window width, focused tooltip inside the window.
375: the chip and the legend pill sit on two rows (chip x 137-317 for the longest, legend below). 320: `Continuous stack · Foreman` moves to its own line at x 12-192. 1400: one row, no overlap with the switch.
Limit: the probe's title row has no batch navigator, and the surface-slots pill was not measured. The slot is `flex-wrap: wrap` (`css/views/batch.css`), unchanged.

## 6. Screenshots of the board's title row
UNVERIFIED: no before/after image of the real board was captured, and none is in `<work>/verifier/evidence/`.
`uv run --script <work>/verifier/capture.py before <base worktree> <wt> <work>/scratch <work>/verifier/evidence` stopped while making the demo's bare origin under the scratch folder (`<home>` replaces the home folder):
```
remote: fatal: cannot write keep file '<home>/Projets/gsemet-foss-planning-surface/projects/chantier/changes/4-batch/2-actives/672-chantier-web-the-batch-chip-says-continu/work/scratch/before/origin.git/./objects/tmp_objdir-incoming-pLxQvR/pack/pack-56f668ef3bc128d1b62cb7591863e41d78237323.keep': Filename too long
error: remote unpack failed: index-pack abnormal exit
 ! [remote rejected] main -> main (unpacker error)
error: failed to push some refs to '<home>\Projets\gsemet-foss-planning-surface\projects\chantier\changes\4-batch\2-actives\672-chantier-web-the-batch-chip-says-continu\work\scratch\before\origin.git'
```
`help verifier-scratch` makes this a stop, with no shorter folder or other workaround: not retried. No board was started (no `chantier/board.json` in the scratch surface); the leftover `scratch/before` is removed. The user's board was not touched.
The change can be seen, so the screenshot rule applies. `capture.py` takes the scratch folder as an argument and has not run past the failed step: it can serve once a short enough location is allowed.

## 7. Out of scope left alone
`git diff --stat 312e962 HEAD`: 9 files. No change under `status/`, `stack_words.py`, `docs/demo/`, `docs/chantier-web/`, `css/`, `en-mr.js`, `fr-mr.js`; `VIEW_KEYS` has no `delivery`.
The words are in `en-batch.js` / `fr-batch.js`, not the `en.js` / `fr.js` the specification names (299 and 300 lines); claim 3 shows they load.

## 8. Documents
The diff adds the sentence to `DESIGN.md` ("The Batch page's title row") and to `docs/chantier-web.md`; both agree with claim 3 (the delivery is named; none, and a closed record, read "Stack").

## 9. A switch shows at the next refresh
Read, not run live (needs the board of claim 6): `commands/orders_apply.py` `_delivery` sets `b.record.delivery`, `board/state.py` `_batch` reads `d.delivery`, and claim 1's state test writes `batch.json` and reads the new value through `project_state`. No new mechanism in the diff.

## 10. CI at the head
`gh pr view 714 --json headRefOid,statusCheckRollup`, 04:53: `just scenario (ubuntu-latest)` SUCCESS (the project's long gate job), `just eval-dry-run (ubuntu-latest)` SUCCESS; five `just check` jobs and `eval-dry-run (windows-latest)` still queued or running; none red. No local gate log; a Windows `scenario` run, if this CR is the stack's top, is not recorded here.

## Note for the owner (not a failure)
`open` records a delivery only with `--delivery` (`core/records.py`: "absent reads so"). A stack opened with the default therefore reads `Stack`, not `Continuous stack`, and `order delivery --note continuous-stack` on it answers "already delivers" without writing (`orders_apply.py`). This is what the specification's third table row says (D1, not the owner's answer). This batch's own record holds `continuous-stack`.
