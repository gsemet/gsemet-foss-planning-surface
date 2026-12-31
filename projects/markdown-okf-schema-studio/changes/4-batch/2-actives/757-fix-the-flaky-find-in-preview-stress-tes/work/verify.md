# CR-757 verification
Result: VERIFIED, with one claim UNVERIFIED as the specification allows.
Head: 9201ec01b7abe15e5d090b837926a15ccd6a2c6f
UNVERIFIED: "The fix holds in a real VS Code window" (see that heading).
CI at this head: every job that ran passed (run 53021934256); PR 925 still draft.
Failed: none

All claims below are judged at 9201ec01b7abe15e5d090b837926a15ccd6a2c6f. Base: origin/main 8f5a28fa3, also the merge base and the remote main at 19:14 UTC. `<work>` is this folder, `<tree>` the worktree.

## Test-only change, one file

`git -C <tree> diff --numstat origin/main...HEAD`

    98  64  test/integration/findInPreview.test.ts

`git status --short` in `<tree>`: empty.

## No scenario, round, assertion, message, timeout or marker removed or weakened

Read of the whole diff, then `node <work>/verifier/compare.js <tree>` (syntax tree of both revisions; output in `verifier/evidence/compare.txt`).

- Assertions: 24 at base, 25 at head. Two read the same value through `onLiveFrame`, expected value and message unchanged. One is new: `assert.equal(mode, "on", "edit mode is still on before it is turned off")`.
- The last "edit mode off" click was unconditional, so a mode already off timed out. It now fails on the new assertion instead.
- `page.keyboard` calls: 19 and 19, identical.
- Clicks, fills, presses: same selectors, now through `click`, `fill`, `clickTitle`, `setEditMode`.
- Numeric literals: only `2_000` added (the diagnostics read). `30_000` and `15_000` unchanged.
- `@tests_req` / `@accepts_req` lines: 11 and 11, identical.
- Waits: the two "edit mode" and one "edit mode off" descriptions became `edit mode ${mode}` in `setEditMode`, called for each of the three former steps. No wait was dropped.
- Scenario and rounds: the diff touches no stress plan and no runner; `realInput/run.ts` still calls `scenarioFindInPreview(page)`.

One tolerance is new, and stated in the code: an input already sent may be sent again on a fresh page, and the run can still pass. A product fault that replaces the frame could now go unseen in such a step.

## No frame is kept from one step to the next

`compare.txt`: of the `liveFrame(page)` calls at head, 16 are inside `settle`, 1 inside `waitFor` (the body of `onLiveFrame`), 2 in `findFieldFocused` and `readNote`, both used only inside `settle`. No `frame` variable is left across steps.

## The retry covers the two CI errors; other errors and a persistent failure end red

CI errors (`verifier/evidence/ci-errors.txt`; second log fetched with `gh api .../actions/jobs/164151613882/logs`):

    run 53008891218: ... find-in-preview: locator.getAttribute: Frame was detached
    run 53014319638: ... find-in-preview: locator.click: Frame was detached

`node <work>/verifier/exercise.js <tree>` runs `REPLACED_FRAME`, `waitFor`, `liveFrame` and `onLiveFrame` cut out of the head file, against stubbed frames (full output: `verifier/evidence/exercise.txt`):

    PASS getAttribute detached once: resolved "dark" after 30 ms, 2 attempts
    PASS click detached once: resolved undefined after 31 ms, 2 attempts
    PASS another error: rejected "locator.click: Timeout 30000ms exceeded. ..." after 0 ms, 1 attempt
    PASS another error: rejected "locator.click: Target page, context or browser has been closed" after 0 ms, 1 attempt
    PASS another error: rejected "Expected values to be strictly equal" after 0 ms, 1 attempt
    PASS getAttribute always detached: rejected "Timed out waiting for a Studio webview frame that stays. Last frame error: ... Frame was detached ..." after 220 ms, 7 attempts
    PASS click always detached: rejected "Timed out waiting for ... locator.click: Frame was detached ..." after 218 ms, 7 attempts
    PASS never a visible frame: rejected "Timed out ... no visible Studio webview frame" after 219 ms
    PASS nested wait, always detached: rejected "Timed out waiting for outer. ..." after 311 ms
    PASS counter-proof, origin/main waitFor, detached once: rejected "locator.getAttribute: Frame was detached ..." after 0 ms
    all cases passed

## The file type-checks

The launching brief asked for this run, which the card otherwise leaves to CI. `npm run check-types` in `<tree>` (`tsconfig.json` includes `test/**/*.ts`):

    > tsc --noEmit -p .
    exit=0

## CI is green

`gh pr checks 925 --watch` ended `wait-end exit=0` (`gates/ci-watch-verifier-9201ec01.txt`); list read again at 19:14 UTC, head 9201ec01b:

    pass: checks, embed, security, static, static-unit, static-windows, static-windows-unit, viewer-graph, visual-scope
    skipping: acceptance, equality, gallery, integration, pages, perf, release, release-check, report, stress, tag-release, toc-loop, visual, visual-2, visual-3, visual-4

The skipped jobs include `stress` and `integration`: CI did not run the changed test.

## `just check` passes

Not rerun, as ordered. `gates/just-check.log`, first line `check: format passed (0.3 s)`, last line `check: passed` (`unit passed (581.2 s)`). The log names no commit; the Driver's note in `log CR-757` does: `2026-12-31T19:02:54Z before first push at 9201ec01b: just check: pass`.

## No heavy run of its own, no app-window test

`gh run list --branch <CR branch>`: one run, 53021934256, event `pull_request`, head 9201ec01b. No `workflow_dispatch`. This pass started no VS Code window; the Coder's notes `coder/r1.md`, `coder/r2.md` say none was started.

## The description's claims (PR 925 as posted, read at 19:14 UTC)

- Cause: the two CI errors above, and base `waitFor` rethrows at once (counter-proof). That the webview is what replaces the frame is not proven, and Known gaps says so.
- Deliverables table: retry and "Last frame error" in `exercise.txt`; `htmlAssignments` in `pageState` at line 195 of the test.
- "No scenario, round, assertion or timeout is skipped or removed", "No product change", one file, three copies replaced by `setEditMode`: proved above.
- Test plan: the checked boxes have their proof (diff without `src/`, `just check` note, `log CR-757`: r2 approved, committed as 9201ec01b, then approved after the rebase). The unchecked first box states why.
- Known gaps lists the real-window gap.

Wording: Changes: "`onLiveFrame` wraps each read and action" -> "`onLiveFrame` wraps each read and action outside a wait"
Wording: Test plan: "- [ ] CI green" -> "- [x] CI green at 9201ec0"

## The fix holds in a real VS Code window

UNVERIFIED. No real-window test was allowed (low machine memory), no heavy run was started, and the pull request CI skips `stress` and `integration`. The stubbed run shows the helpers' logic only, not that Playwright in a real window recovers, nor that the flake is gone. The specification names the heavy run of `main` before the version commit as the proof; PR 925 lists this under Known gaps.
