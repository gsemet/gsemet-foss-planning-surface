# CR-745 verification: VERIFIED (delta pass)

Head: b9c26872f3c5769c9713745421b7d707ed8181c9
PR 896 (draft, MERGEABLE, CLEAN). PR checks: all pass, the rest skipped, 0 red, 0 pending.
Heavy run 52506044600: acceptance (rendering-core) green; red: acceptance (gfm), acceptance (palette-slash) (C8).
open: none
Interdiff: `git range-diff ea11446b2..1fe58de47 origin/main..b9c2687` -> `1: 1fe58de47 = 1: b9c26872f`.

## Claims (C8, C9 judged at b9c2687; the others carried from 1fe58de)

C1 VERIFIED, carried from 1fe58de: clean rebase, range-diff shows the commit unchanged, none of its files changed on main. The extra pass comes from the toolbar load hint.
- Causal proof, `node work/verifier/replay-old.mjs` (old test of origin/main, 10 runs each; log c2-old-repeats.log):
  as it was 3/10 failed, each with `PRE PRE TABLE TABLE TABLE TABLE`; with `hintOver` added 0/10 failed.
- Trace, `trace-passes.cjs 1 6` (c1-trace.log): passes start from `endHint` (hint timer) and from the callback when the
  rows' animation ends. x1: COUNT 271..438, hint ends at 799. x6: COUNT 787..955, hint ends at 1147. In these two replays
  the hint end fell after the window; the Coder's x6 trace had it inside (1362 in 1177..1371).

C2 VERIFIED, carried from 1fe58de: clean rebase, range-diff shows the commit unchanged, none of its files changed on main. `replay-old.mjs`: old test with `hintOver` and a forced `resize` after the spacer: 10/10 failed with the doubled
list of the log; without the forced pass 0/10. `node work/verifier/replay.mjs` (c2-c3.log): new test with the same forced pass:
pass, `passes counted [["TABLE","TABLE","PRE"],["TABLE","TABLE","PRE"]]`. The forced line lived only in a copy under out/, removed.
(My first splice hit another test's spacer and proved nothing: c2-c3-first-try-misplaced-splice.log.)

C3 VERIFIED, carried from 1fe58de: clean rebase, range-diff shows the commit unchanged, none of its files changed on main. `replay.mjs`, one temporary src edit at a time, original bytes written back, `git status --porcelain` empty after.
- widthMode.ts reads each probe after adding it: exit 1, `added read added read read read`, expected `added added read read`.
- widthVerdicts.ts `remember` reads again what `keep` read: exit 1, "each element once in a pass", `PRE PRE TABLE TABLE TABLE TABLE`.

C4 VERIFIED, carried from 1fe58de: clean rebase, range-diff shows the commit unchanged, none of its files changed on main. Windows, STUDIO_REQUIRE_CHROMIUM=1, after `npm run compile` (exit 0), whole file, `repeat.mjs`:
- 20/20 runs passed in a row, each 3 tests, 0 failed, 0 skipped, 6-7 s (c4-calm.txt).
- 10/10 more with two CPU busy loops (PIDs 38256, 48216, stopped and confirmed ended), each 3/3, 0 skipped (c4-busy.txt).
  Whole-machine CPU during those runs was 41-84 % of 16 logical CPUs: a moderate load, no memory load.

C5 VERIFIED, carried from 1fe58de: clean rebase, range-diff shows the commit unchanged, none of its files changed on main. (old and new runs as decided; they are on different heads).
- Old: heavy run 52472310276, head a66b6209, job 162340070242: `STEP failed: preview-003-s1-stale (31524 ms): Error: Timed out
  waiting for Preview is stale. Last seen: "Preview ready"`. Its sample is the `UNRENDERABLE` this diff removes.
- New: heavy run 52499769309, head 1fe58de47, job 162418404283: `STEP done: preview-003-s1-stale (2017 ms)`.
- Time between paste and "Preview is stale": the log does not show it. The whole path, paste included, took 2017 ms.

C6 VERIFIED, carried from 1fe58de: clean rebase, range-diff shows the commit unchanged, none of its files changed on main. `node --import ./scripts/register-myst-patches.mjs --test --test-concurrency=1 out/test/walks/preview.test.js`:
exit 0, 27 pass, 0 fail, 0 skipped; `walk PREVIEW-003 S1: a failed render leaves the last good page, marked stale` passes.

C7 VERIFIED, carried from 1fe58de: clean rebase, range-diff shows the commit unchanged, none of its files changed on main. from `git diff origin/main...HEAD`.
- Good page then failing paste: fixture / `ready`, override `failingRender` set before the paste or typing, cleared in `finally`.
  Another reason is given for a source without the paragraph, so the reason assertion proves the pasted source was rendered.
- "Preview is stale" (30 s limit unchanged) and the reason `RENDER_FAILURE_REASON`: both still asserted.
- "This paragraph is on the last good page." still asserted visible.
- Undo then a normal sentence: the wait is now `!includes(FAILING_PARAGRAPH)`, preceded by a new assert that the text holds it,
  so it cannot pass empty; then "A good paragraph again." and "Preview recovered"/"ready". The walk removes the paragraph.

C8 VERIFIED, judged at b9c2687. `gh run view 52506044600` (workflow_dispatch, head b9c26872f): `acceptance (rendering-core)`
success (job 162439833169; its log: `STEP done: preview-003-s1-stale (1878 ms)`). Red jobs seen, neither from this change:
- `acceptance (gfm)` (job 162439833160): `gfm-003-s1-link-and-table`, "Timed out waiting for the rendered Studio webview".
- `acceptance (palette-slash)` (job 162439832955): `editing-011-s1-switch-the-palette-mode`, "Timed out waiting for the page
  runtime to set its edit mode".
Why not this change: both are window-readiness timeouts in suites the diff does not touch and that import nothing it
changes (no import of test/shared/previewPageFacts.ts, no src/ change); both passed in heavy run 52499769309 at 1fe58de47,
the same patch. Their cause was not investigated (flake or main's 4 new commits: not determined).
`acceptance (diagrams)` concluded success. The heavy run was still in progress at this judgement (its visual and
equality jobs); not waited for, as briefed.

C9 VERIFIED, judged at b9c2687. `gh pr checks 896` at b9c26872f: checks, embed, equality (1-4), report, security, static,
static-unit, static-windows, static-windows-unit, viewer-graph, visual, visual-2..4, visual-scope pass; others skipping.
`git merge-base --is-ancestor origin/main HEAD`: exit 0. `just check`: carried from 1fe58de: `before first push at
1fe58de47: just check: pass`; not run again after the clean rebase (range-diff: commit unchanged).

C10 VERIFIED, carried from 1fe58de: clean rebase, range-diff shows the commit unchanged, none of its files changed on main. with a stated gap to the letter. 6 files: 4 tests (rendering-core.acceptance.ts, widthVerdictsInChromium.test.ts,
previewPageFacts.ts, preview.test.ts) and 2 prose files: requirements/guidelines/project.guidelines.md (records the exception
to "a walk fakes no host answer" that the simulated failure needs) and docs/how-we-test.md ("the one exception" -> "one
exception"). No file of src/, no requirement tier text, no changelog line (`git diff --name-only ... -- src CHANGELOG.md
requirements/tiers`: 0). No product defect found. The PR body names the guideline change and says merging approves it.

C11 VERIFIED, carried from 1fe58de: clean rebase, range-diff shows the commit unchanged, none of its files changed on main. within its method (the local notes folder was not opened, so nothing was compared with it). Added lines of the
diff hold no render sample: two plain sentences and no repeated or nested text; no CR id or notes reference. Commit message and
PR title/body: none. CR folder: the notes folder is only named by path in 02-answers.md and 03-change-spec.md; the only nested
sample is the removed, already public line inside work/scratch/inspector-diff-*.patch.

## Not run (both passes)
No `just check`, no local real VS Code window, no image (none captured, none in the PR). No long gate: none in chantier.yaml.
