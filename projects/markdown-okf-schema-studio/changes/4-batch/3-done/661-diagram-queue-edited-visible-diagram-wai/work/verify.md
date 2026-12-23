# CR-661 verify, full pass

Result: VERIFIED. Every claim of the specification holds at the pushed head; the PR draft is accurate.
Head: 161b26b83abfc8d08621c6174af75c11f4c83765
Base: b25bc32e246e87be9db095bb6e24e6c27063eb17 (PR https://github.com/gsemet/markdown-okf-schema-studio/pull/780, draft)
open: none
- Evidence 1: 9 new tests present; the first five fail on the base source (plus two more), all 34 pass at head.
- Evidence 2: existing assertions unchanged (only an import line); both named mermaidPreviewEntry tests pass.
- "What changes" 1 and 2: driven on the real compiled module with real timers; head all pass, base fails as the spec says.
- Evidence 3: taken at 9f11fa78 (matrix-r2.md); head differs only by one CHANGELOG line; not re-measured.
- Evidence 4: `just requirements-lint` exit 0. CI `static` red only on `npm audit` (not this CR's).
- Long gate: none named in the brief (not mine to run); no gate pass to cite.
- PR draft: faithful to the diff and the proofs. Wording: 5, in this file (end).

## Evidence 1: unit tests (judged at 161b26b8; base run on a detached worktree of b25bc32e, removed)

Commands (both `fnm exec -- node scripts/node-test.mjs unit out/test/page/modules/diagramQueue.test.js ...` after `npm run compile` in each tree; the base tree holds the head's test file copied over its own, and nothing else changed):

- Base b25bc32e + head tests: `work/verifier/evidence/unit-base-b25bc32e.log`: tests 11, pass 4, fail 7. Failing, in file order:
  1 edited visible diagram queued as an array (got `off-1, off-2`, wanted `off-1, edited`),
  2 function request observed before the older one ends (not observed),
  3 most recent request first (got `visible-old`),
  4 `beforeTurn` throws (the base throws `Error: theme unreadable` out of the loop, the test caps at 200 calls so it fails and does not hang),
  5 `beforeTurn` rejects (`Error: engine did not load`),
  6 theme run (got `draw:off-2` where `turn:cream, draw:visible` was due),
  7 diagram in two requests (not observed any more).
  The two that pass on base are the detached-diagram and `beforeTurn`-enqueues guards (they must hold before and after).
  The spec's first five fail on base: confirmed (and two more).
- Head 161b26b8: `work/verifier/evidence/unit-head-161b26b8.log`: with `mermaidPreviewEntry.test.js`, tests 34, pass 34, fail 0. The 11 `diagramQueue` tests all pass: 2 old and 9 new (`@tests_req` S8 on seven of them, S9 on two).
- Present: the seven bullet kinds of the spec are all in the file: array, function, two requests, throws, rejects, theme, two-request diagram (plus detached and `beforeTurn`-enqueues).

## Evidence 2: existing tests, assertions unchanged

`git diff b25bc32e HEAD -- test`: one file, `diagramQueue.test.ts`, 273 insertions, 1 deletion; the deletion is `import { test }` -> `import { afterEach, test }`; the two old tests (lines 74-127) are untouched. `mermaidPreviewEntry.test.ts` is not in the diff; "Mermaid draw passes run one at a time, in the order they were requested" and "a Mermaid theme change during a drawing is drawn after that drawing ends" pass (head log above). CI `static` at head (run 51181168317): `check: unit passed (385.6 s)`, `contracts`, `security`, `requirements-lint`, `compile`, `check-markers` pass.

## "What changes", against the real code

Code read in `git diff b25bc32e HEAD -- src` and driven with `work/verifier/probe-queue.cjs <worktree>` (compiled real module, real timers, 16 ms frame, an IntersectionObserver that reports 16 ms after `observe`, 25 ms draws). Logs: `evidence/probe-head.log` (ALL PASS), `evidence/probe-base.log` (the same probe against the base build).

1. Viewport first across all requests: `choose()` scans requests newest first for a visible diagram, else the oldest request's next. Probe, array: order `off-0,off-1,off-2,edited,off-3..`, 0 offscreen between the edit and its drawing; function: 1 offscreen between (the report delay, as the spec allows); base: `edited` last, after 9 and 10 offscreen ones.
   - Function request observed before the next choice: `materialize()` runs at each loop turn and after each draw.
   - Theme: `beforeTurn` runs when `request.seq > turnRequestCount`. Probe: `turn:cream` then `draw:visible@cream`. Consequence to know, not a defect: `beforeTurn` runs once for requests that were all queued before its run, not once per request (probe, no-rAF path: 2 requests, 1 call; base 2). It still runs again before any request that arrived after, and at each 12 ms slice, and nothing in the page reads state that differs between two requests queued before the same turn.
   - Diagram in two requests: `holds` count; probe: shared drawn twice, `observed` true at the first drawing, false at the second, none left observed.
   - Detached skipped and released (`takeAt` then `isDetached`); `beforeTurn` may enqueue (probe: `first, from-bt`; PlantUML's own hook sets `renderedDark` first, so the extra run does not enqueue again).
   - Unchanged: first-frame wait, 12 ms slice, `flush` path, `parallelWithoutRaf` (probe: `a,b,c`, detached skipped), `DiagramSchedulerOptions` and `DiagramScheduler` shapes (only a doc comment changed).
2. Failing `beforeTurn` (throw and reject): `runBeforeTurn` catches, `dropAll()` releases every waiting element, one `console.error`, no re-schedule since `requests` is empty. Probe: calls=1, a 40 ms timer saw calls=1, reports=1, drawn=0, observed=0, no unhandled rejection; a later `enqueue` draws and `beforeTurn` is called again (calls=2). Base: 303 and 304 calls, 300 unhandled rejections, 0 reports.
   - Known and stated in the requirement and the PR: a throwing function request (`provider()`) still retries; spec question 3 said "not included until confirmed".

## Requirement, changelog (spec parts 3 and 4)

`git diff` of `SwRS-MDOKFSTUDIO-DIAG-003.md`: S8 new row, S4 and S5 first rows reworded to the drawing in progress, S9 added (scenario list and section), verification notes name all nine tests, Criteria reworded, one Known issue added; `requirements/tiers/log.md` has the dated entry (2026-12-22, "nine new tests" matches). `just requirements-lint` at head: exit 0 (`evidence/requirements-lint.log`); its two wording warnings are EDIT-139 and EDIT-140, not touched. CHANGELOG: one line under `## Unreleased`, with the figures and "one run".

## Evidence 3 (carried from 9f11fa78: real-window measure, work/verifier/matrix-r2.md)

Not re-measured, as asked. `git diff 9f11fa78 161b26b8 --stat`: `CHANGELOG.md | 2 +-` only, so `src/` is the measured code. Figures in the PR and the changelog match the file: Mermaid median 2919 -> 1635 ms, PlantUML 4254 -> 2133 ms, 5 samples per cell, one run, 2 or 3 offscreen diagrams drawn before the edited one (15 to 24 waiting at the patch in every sample). The matrix file states the Mermaid base outlier (20324 ms) and keeps it; the PR does not repeat it, the medians do not depend on it.

## CI at the head

`gh pr checks 780`: failing `static` and the aggregate `checks`; all else success or skipped (`static-windows`, `security`, `viewer-graph`, `embed`, `visual` to `visual-4`, `report` pass). The `static` log (job 158075990842): every `check:` step passes (format, release-notes, settings, limits, clip-kit, embed-api, min-vscode, markers, browser, boundaries, exports, compile, contracts, release-tests, security, requirements-lint, unit); the one failure is `recipe audit failed`: es-toolkit GHSA-mc5p-3gj7-h877, high. The PR diff has no lock file or `package.json` change (`git diff --stat`: CHANGELOG, log.md, DIAG-003, diagramQueue.ts and its test). A check red on the default branch or from a new advisory is not the CR's. `sphinx-check` and `requirements-report` come after `audit` in `ci-static`, so they did not run in that job; this CR touches neither.

## PR draft (https://github.com/gsemet/markdown-okf-schema-studio/pull/780, as posted; body equals work/pr-body.md save one trailing blank line)

- Renders (headings, mermaid fence, table), no image, `No visual change` line in Impacts accepted: the change is an order of drawings, and the visual jobs are green.
- Matches the diff: queue change, requirement, log, changelog. Figures, "five launches per case", "two or three" offscreen drawn, "b25bc32" and "9f11fa7" all match matrix-r2.md. Known gaps match the code and the requirement (throwing function request, offscreen drawn before the report, Windows preflight unit hang, notes of the Driver). Review box unchecked, no approval claimed; no ticket expected (no `issue:` line); no internal reference outside the changelog line, which follows the project's own convention (CR and PR number as the neighbouring lines).
- Title `perf(render): ...` uses an allowed scope.

Wording:
- Wording: Changes: (add after the first bullet) -> "- `test/page/modules/diagramQueue.test.ts`: nine new tests, seven of which fail on the previous code."
- Wording: Test plan: "- [ ] New or changed tests (they fail on the previous code)" -> "- [x] New or changed tests (they fail on the previous code)"
- Wording: Test plan: "- [ ] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`" -> "- [x] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`"
- Wording: Test plan: "- [ ] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`" -> "- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`"
- Wording: Test plan: "- [ ] Local gates:" -> "- [x] Local gates: `just preflight` at 9f11fa7, static steps and security pass; its unit step hangs on this machine (see Known gaps)"

## Notes

- Tests were run because the prompt asked for the specification's Evidence 1 and the CR adds those tests (the "one case" the brief allows): only the two test files above, never the suite, the fast gate or preflight.
- Created and removed: one detached worktree of b25bc32e under `out/verifier-base` of the CR worktree (its `node_modules` was a junction to the worktree's, removed first; the worktree's `node_modules` is intact); `git worktree list` no longer shows it. No background task was started. `out/` of the CR worktree holds compiled output at head (ignored by git; `git status` clean).
- Not run, not mine: `just check`, `just preflight` (known unit hang, work/debugger/diagnosis.md), the long gate (none named).
