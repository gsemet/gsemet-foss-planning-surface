# CR-732 diagnosis: two red checks at a66b620

1. static-unit, test only (proved): a comment debounce left by the new web worker test fires in the counting
   test on Linux and renders a `.mmd` thread on the main thread. Fix: close each fixture's preview after each test.
2. heavy `preview-003-s1-stale`, from the base, not CR-732 (proved): `b7b40440` (CR-729) cuts deep trees, so the
   worker now renders `UNRENDERABLE`. Fix on CR-729: a sample that still fails, in `previewPageFacts.ts`.
Product code of CR-732: no defect.
open: "Not proved: C13 coverage"; "Not proved: the new sample in VS Code and the walk";
"Not diagnosed: integration (1)"

## 1. static-unit: reproduction

From the worktree root, `out/` compiled; `D` is this folder as a `file:///` URL:

    node --import ./scripts/register-myst-patches.mjs --import $D/linux-timers.cjs \
      --test-reporter=spec out/test/session/commentWorkerHosts.test.js

`linux-timers.cjs` gives only the 20 ms waits of `idle()` their Linux precision.

| Run of that file alone (Windows) | Result |
|---|---|
| as is | 28 pass |
| with `linux-timers.cjs` | 27 pass, 1 fail: `a comment on a passage`, `2 !== 0` (the CI failure) |
| same, `--test-skip-pattern="CR-732: a comment on a diagram file with a web worker"` | 27 pass |
| same, `PROBE_CLOSE_BETWEEN_TESTS=1` (emulates the fix) | 28 pass |

Excerpt: `../../evidence/debugger-static-unit-repro.txt`.

## Cause and evidence

1. A thread on an element of a `.mmd` file is never served from the kept reads (`keptForTheReader`,
   `src/session/features/commentWork.ts`): each listing reads it again, which renders
   (`findFileElements`). Without a worker that is on the main thread. This is the intended behaviour.
2. In `CR-732: a comment on a diagram file with a web worker ...`, the second run (`inHost`, mark `I`) is such
   a host without a worker. Its last retarget sets the 150 ms debounce (`comments.ts`, `schedule`).
3. `idle()` returns after 5 quiet waits of 20 ms: before the debounce on Linux. `listed()` calls `post`
   directly and leaves the timer. The fixtures are never closed.
4. The next test (comment box) lasts 18 ms. The timer therefore fires in the first case of
   `with the worker no comment action parses or renders on the host thread`, inside its count.
5. Probe: debounce 97, "set during CR-732 ... fired during CR-728: with the worker ...", and the two calls
   are `listThreads` -> `findFileElements` -> `renderMyst` -> `mystParse` (`probe.cjs`, `repro-stacks.log`).

## Where to fix

`test/session/commentWorkerHosts.test.ts`:

- `hosted()` records each fixture it makes; an `afterEach` closes them as the test
  `a preview closed with comment jobs waiting` does: `host.preview.disposed = true;
  host.manager.comments.clear(host.preview)` (`clear` cancels the timer).
- Keep the assertion and the product's 150 ms. A longer `idle()` would only move the race.

## The rest of the file and C13

- Same hazard, same fix: the `marker repair on a save` test also asserts `count() === 0` after host-mode
  fixtures. It passes in every run above.
- The counting test stops at its first failing case, so CI never ran the others. With the web test skipped,
  all of them count 0 under Linux-like timers, the `.mmd` box case included (create, retarget, listing with a
  worker). The listing and the save with no parse of C13 hold.
- Latent, not seen failing: `idle()` watches only the Node worker's `running`, not the web renderer's jobs.

### Not proved: C13 coverage

C13 asks for C1 to C3 to give the same results in the Node worker, the web worker and the host.
`commentWorkerHosts.test.ts` compares only create and retarget of a `.mmd` element;
`test/session/diagramFileComments.test.ts` (the file changes, the box is open) never passes a renderer.
No test runs C2 or C3 in a worker, nor counts host parses for a box located on a `.mmd` element.
This is a gap in the tests, not a shown failure.

## 2. Heavy CI: `preview-003-s1-stale`

From the base, not CR-732: a base commit of CR-729 changes what the render-failure sample of the test does, so
the preview no longer goes stale. The fix belongs to that test sample (`test/shared/previewPageFacts.ts`),
also used by the walk `PREVIEW-003 S1`. Product code of CR-732: no defect. Details kept outside this folder.
