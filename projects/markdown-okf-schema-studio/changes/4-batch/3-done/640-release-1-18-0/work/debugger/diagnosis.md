# Diagnosis: integration (2) red on real-input/comment-text-retarget

Head: cause = a test bug (frame coordinates given to `page.mouse.move`), deterministic, not a flake, not a
regression of `src/`, not caused by CR-640; red on every main push since feature 7fa2f0ca (never green).
Reproduced locally (Windows, 12 s) and fixed in a probe (passes in 2 s). Fix: test/integration/realInput/codeRetarget.ts,
test only, in its own PR on main (or under CR-640 in the stack), then rebase CR-640 and re-dispatch the heavy run.
open: none

## Detail

- Cause: a coordinate bug in the TEST, not a product regression and not a flake. `scenarioCommentTextRetarget` (test/integration/realInput/codeRetarget.ts, lines 153-171) computes the drag target with `frame.evaluate(... range.getBoundingClientRect())`, which is in the webview frame's coordinates, and gives it to `page.mouse.move`, which takes page (workbench window) coordinates. The grip, read by `boundingBox()`, is in page coordinates. The side preview sits at about x=724, y=68, so the pointer is dragged 724 px too far left, out of the preview: the page reads that as "before the block" and shrinks the highlight to its minimum ("b"), never to "...epsilon".
- Deterministic: red on every main push since the feature landed (7eb5b696, 7405bdf6, c108dff8, 4d98eed4, 531ed6eb, all with the same message), red in CR-642's heavy run, red twice here. Reproduced locally on Windows, VS Code 1.151.0, in 12 s, 1 of 1.
- Not caught earlier: a PR runs the simulated jobs only; the real VS Code jobs run on pushes to `main`. Last green main push: 6216f60f (the parent of 7fa2f0ca, the feature). The feature commit has never had a green integration (2).
- Not caused by CR-640: it changes versions, CHANGELOG and docs only.
- Fix belongs in: test/integration/realInput/codeRetarget.ts (test only, no `src/` change, no SwRS change). Take the target in page coordinates: in the same `evaluate`, also return the in-frame rect of the end grip (`[data-okf-comment-text-grip="end"]`), and move the pointer to `target.x + (grip.x - gripLeft)`, `target.y + (grip.y - gripTop)` (the grip's page box is already read). The code-block scenario above it avoids the issue by using `boundingBox()` of locators (page coordinates).
- Where: a fix PR on `main` of its own (or in the stack under CR-640), then CR-640 rebased on it and the heavy run dispatched again. Not a change in CR-640's own commit.

## Reproduction

In the worktree, after `npm run compile && npm run bundle`:

    STUDIO_VSCODE_EXECUTABLE=<Code.exe of a VS Code 1.15x> STUDIO_REAL_INPUT_SCENARIO=comment-text-retarget node out/test/integration/run-tests.js --trusted-only

(`--part 2` runs nothing for a scenario: a single-scenario run belongs to part 1 of `trustedParts.ts`.) Output: `failed: real-input/comment-text-retarget: Timed out waiting for the highlight to follow the pointer.`

## Evidence

- Probe (out/ JS instrumented, restored by `npm run compile`; log `work/scratch/local-run-2.log`): `grip` box from `boundingBox()` = x 912.09, y 170.19; the same grip in the frame = left 188.09, top 102.19 (offset 724, 68). `target` = x 273, y 111.7 (frame coordinates). After the press, `dragging=true`; after the move to the target the end grip is at left 118 and the highlight text is `"b"`.
- Proof of the fix (same instrumented out/ JS, target shifted by the offset, log `work/scratch/local-run-3.log`): `passed: real-input/comment-text-retarget (2097 ms)`. Out/ restored afterwards (diff against the saved copy: identical; `git status` clean).
- Main history: `gh run list --workflow ci.yml --branch main`: 5 consecutive failures (integration (2), same line) from 50323857857 to 50396132186; successes before, at 50312028097 (6216f60f).
- CI logs: `work/ci-50434753742.log`, `work/ci-50434753742-b.log`: the failure comes 12 s after the scenario starts, as locally; the `CodeWindow: failed to load` lines are present in passing scenarios too (noise).

## Checks run

Only the scenario above (real window, Windows) before and after the probe. I changed no source file; `just check` not run (nothing to check: no tracked file changed).
