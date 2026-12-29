# CR-745 verification: VERIFIED

Head: 1fe58de47ef9546b53cddcca4596cd8bec984c67
PR 896 (draft). PR checks: 18 pass, 10 skipped, 0 red. Heavy run 52499769309: 38 success, 5 skipped, 2 red (C8).
open: none
To know: (1) the branch is BEHIND main by 4 commits (ea11446b2..27cd6f626, no file shared with this PR, merge-tree clean);
rebase before calling it ready. (2) C10: two prose files change besides the tests. (3) C5: the log gives no paste-to-stale time.

## Claims (all judged at 1fe58de47; spec decisions of the Chief of Staff applied: simulated failure, width test not in CI)

C1 VERIFIED. The extra pass comes from the toolbar load hint.
- Causal proof, `node work/verifier/replay-old.mjs` (old test of origin/main, 10 runs each; log c2-old-repeats.log):
  as it was 3/10 failed, each with `PRE PRE TABLE TABLE TABLE TABLE`; with `hintOver` added 0/10 failed.
- Trace, `trace-passes.cjs 1 6` (c1-trace.log): passes start from `endHint` (hint timer) and from the callback when the
  rows' animation ends. x1: COUNT 271..438, hint ends at 799. x6: COUNT 787..955, hint ends at 1147. In these two replays
  the hint end fell after the window; the Coder's x6 trace had it inside (1362 in 1177..1371).

C2 VERIFIED. `replay-old.mjs`: old test with `hintOver` and a forced `resize` after the spacer: 10/10 failed with the doubled
list of the log; without the forced pass 0/10. `node work/verifier/replay.mjs` (c2-c3.log): new test with the same forced pass:
pass, `passes counted [["TABLE","TABLE","PRE"],["TABLE","TABLE","PRE"]]`. The forced line lived only in a copy under out/, removed.
(My first splice hit another test's spacer and proved nothing: c2-c3-first-try-misplaced-splice.log.)

C3 VERIFIED. `replay.mjs`, one temporary src edit at a time, original bytes written back, `git status --porcelain` empty after.
- widthMode.ts reads each probe after adding it: exit 1, `added read added read read read`, expected `added added read read`.
- widthVerdicts.ts `remember` reads again what `keep` read: exit 1, "each element once in a pass", `PRE PRE TABLE TABLE TABLE TABLE`.

C4 VERIFIED. Windows, STUDIO_REQUIRE_CHROMIUM=1, after `npm run compile` (exit 0), whole file, `repeat.mjs`:
- 20/20 runs passed in a row, each 3 tests, 0 failed, 0 skipped, 6-7 s (c4-calm.txt).
- 10/10 more with two CPU busy loops (PIDs 38256, 48216, stopped and confirmed ended), each 3/3, 0 skipped (c4-busy.txt).
  Whole-machine CPU during those runs was 41-84 % of 16 logical CPUs: a moderate load, no memory load.

C5 VERIFIED (old and new runs as decided; they are on different heads).
- Old: heavy run 52472310276, head a66b6209, job 162340070242: `STEP failed: preview-003-s1-stale (31524 ms): Error: Timed out
  waiting for Preview is stale. Last seen: "Preview ready"`. Its sample is the `UNRENDERABLE` this diff removes.
- New: heavy run 52499769309, head 1fe58de47, job 162418404283: `STEP done: preview-003-s1-stale (2017 ms)`.
- Time between paste and "Preview is stale": the log does not show it. The whole path, paste included, took 2017 ms.

C6 VERIFIED. `node --import ./scripts/register-myst-patches.mjs --test --test-concurrency=1 out/test/walks/preview.test.js`:
exit 0, 27 pass, 0 fail, 0 skipped; `walk PREVIEW-003 S1: a failed render leaves the last good page, marked stale` passes.

C7 VERIFIED, from `git diff origin/main...HEAD`.
- Good page then failing paste: fixture / `ready`, override `failingRender` set before the paste or typing, cleared in `finally`.
  Another reason is given for a source without the paragraph, so the reason assertion proves the pasted source was rendered.
- "Preview is stale" (30 s limit unchanged) and the reason `RENDER_FAILURE_REASON`: both still asserted.
- "This paragraph is on the last good page." still asserted visible.
- Undo then a normal sentence: the wait is now `!includes(FAILING_PARAGRAPH)`, preceded by a new assert that the text holds it,
  so it cannot pass empty; then "A good paragraph again." and "Preview recovered"/"ready". The walk removes the paragraph.

C8 VERIFIED. `gh run view 52499769309` (workflow_dispatch, head 1fe58de47): `acceptance (rendering-core)` success; all other
acceptance, integration, stress, perf, visual, equality, report jobs success. Red, neither from this change:
- `static-windows`: cancelled, annotation "The job has exceeded the maximum execution time of 11m0s", while in
  `actions/checkout`, before any project code ran. The same job passed at the same head in PR run 52499519844 (6m54s).
- `checks`: the summary job; its log shows `success success cancelled success ...`, the third being `static-windows`.
The run's conclusion therefore reads "cancelled".

C9 VERIFIED. `before first push at 1fe58de47: just check: pass` (`chantier handoff CR-745`); out/just-check.log ends
`check: total wall time 1025.2 s` / `check: passed`. `gh pr checks 896` at 1fe58de47: 18 pass, 10 skipped, 0 red
(static-windows pass). Main got 4 commits (commit time 10:12:58 UTC) during that check, so the head is not on top of
today's main (`git merge-base --is-ancestor origin/main HEAD`: exit 1; PR state BEHIND, MERGEABLE).

C10 VERIFIED, with a stated gap to the letter. 6 files: 4 tests (rendering-core.acceptance.ts, widthVerdictsInChromium.test.ts,
previewPageFacts.ts, preview.test.ts) and 2 prose files: requirements/guidelines/project.guidelines.md (records the exception
to "a walk fakes no host answer" that the simulated failure needs) and docs/how-we-test.md ("the one exception" -> "one
exception"). No file of src/, no requirement tier text, no changelog line (`git diff --name-only ... -- src CHANGELOG.md
requirements/tiers`: 0). No product defect found. The PR body names the guideline change and says merging approves it.

C11 VERIFIED, within its method (the local notes folder was not opened, so nothing was compared with it). Added lines of the
diff hold no render sample: two plain sentences and no repeated or nested text; no CR id or notes reference. Commit message and
PR title/body: none. CR folder: the notes folder is only named by path in 02-answers.md and 03-change-spec.md; the only nested
sample is the removed, already public line inside work/scratch/inspector-diff-*.patch.

## Not run
No `just check`, no local real VS Code window, no image (none captured, none in the PR). No long gate: none in chantier.yaml.
