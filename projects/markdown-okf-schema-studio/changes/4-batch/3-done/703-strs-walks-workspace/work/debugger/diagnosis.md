# CR-703 red `integration (1)`, run 52125631064, step stock-coexistence
Cause: an intermittent failure of this step that predates the CR. Both assertions failed on earlier
branches (runs 48379955854, 49003770071: "ready preview"; 48424221920: "original liveview tab").
The diff gives no product, launch or fixture change to the step (only one added getCommands check).
Not proved:
- "Why the step is flaky": no mechanism reproduced.
- "Whether the added check raises the odds": 2 failures in 2 attempts at this head; not excluded.
- "Attempt 1 variant": status success, where the earlier failures had status pending.

## Reproduction
Not reproduced locally (no window was opened here; the Coder's Windows run passed).
CI command: `just ci-integration 1` (`run-tests.js --part 1`), Linux, head a8bb574c.
History: `bash work/debugger/history.sh` (failed or re-run non-PR runs), `bash work/debugger/compare.sh`
(step result, VS Code and image), `bash work/debugger/stress.sh` (this run's jobs).
Proof: `evidence/debugger-ci-history.txt`, `evidence/debugger-ci-compare.txt`.

## What the diff changes for this step
- `src/`, `package.json`, lock files, `test/integration/fixtures`, `test/shared`: unchanged, so the
  extension bundle is that of the base 056bb573, which passed (run 52118579560).
- `run-tests.ts`: only the reverse-migration launch (debug port), a separate VS Code process.
- `ci.yml`: only the acceptance job.
- `stockCoexistence.test.ts`: markers, and lines 183-186 (`getCommands` check) between "preview
  ready" and `vscode.openWith`. This is the one change that can move timing.
- The four steps before it in the launch come from unchanged files.
- Stress jobs do not run this step, so they add no sample.

## Evidence for a pre-existing flake
- Same "original liveview tab" message: CR-583 run 48424221920.
- Same "left a ready preview active" message: CR-581 run 48379955854, CR-604 run 49003770071.
- A third assertion of this step failed on CR-550 (run 47695277946).
- CR-567 (archive 567) already treated it as flaky and added diagnostics only, no fix.
- Passing on the same VS Code 1.151.1 and image 20261214.36.1: main 056bb573, 3c4322ff, 02e884ee,
  CR-698 and CR-700 heavy runs (step 3.0-3.6 s).
- No main run in the scanned history failed at this step. "Main can hit it" rests on the code being
  older than the CR, not on an observed main failure.

## Why the step is flaky (not proved)
- Split assertion (test line 210-220): the `waitFor` after `splitEditorRight` is already true before
  the split (one Studio tab, phase ready), so it waits for nothing; the assert then compares a `Tab`
  object by identity while VS Code may still be updating its tab model. Read from the code only.
- Delayed Open With (line 239-251): in attempt 1 the whole step lasted 2157 ms, yet the preview of
  `preview-other.md` was ready with `success`, although the test delays every render by 2000 ms
  (`renderPipeline.ts:384`). So that render cannot have met the delay. How it came to finish first
  is unknown.

## Place to fix
1. Now: run the failed job a third time on the same head (steering's call; the timing line allows
   one re-run and it is used). A pass confirms flakiness enough to go on.
2. If it fails again, or to remove the doubt: in `test/integration/stockCoexistence.test.ts`, move
   the `commandsBeside` block (lines 183-186) after the delayed-view asserts (after line 270). The
   stock preview and a Studio preview are both still open there; keep the SwRS-WORK-024#S1 marker on
   it. The step then runs the same calls as main up to every assertion that failed.
3. Separate from this CR (inbox): make the split step wait for the second Studio tab before it
   asserts, and record why the delayed render can be ready at once.

No project gate was run: nothing in the worktree changed.
