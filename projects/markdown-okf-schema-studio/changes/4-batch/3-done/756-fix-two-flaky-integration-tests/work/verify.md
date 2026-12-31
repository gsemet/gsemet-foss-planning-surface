# CR-756 verification: VERIFIED

Head: 0ec8ab85fc8ac3022dac1aa050797e1abee2f94c
PR: https://github.com/gsemet/markdown-okf-schema-studio/pull/924 (draft, base main at 2ea73b866)
open: none

## Claim 1: the causes are stated in the PR with their evidence (judged 0ec8ab85f)

`gh pr view 924 --json body,headRefOid` (head 0ec8ab85f), section "Changes":
- comment-anchors: undo and Ctrl+S follow the focus, a new preview takes it back late; 8 failed CI attempts
  (5 undo, 3 save), run 52984961041 failed on both attempts.
- work-003-s1-typing: same cause, focus asked once; 5 sightings, job 164086117119.
- fm-001-s2: the test expected the 300 ms table patch before the next render; CI showed the page rendered again.

Failures re-read from the job logs (`gh api .../actions/jobs/<job>/logs`):
- 164053394221: `STEP failed: comment-anchors (26374 ms): Timed out waiting for the undo to restore the buffer.`
- 164062328213: `STEP failed: comment-anchors (22141 ms): Timed out waiting for the document to be saved.`
- 164053394463: `STEP failed: fm-001-s2-changed-value (3793 ms): the table changed after the document was rendered again`
- 164086117119: `STEP failed: work-003-s1-typing (11620 ms): Timed out waiting for the text editor to hold the keyboard.`

The focus path itself was not observed; the PR says so under "Known gaps".

## Claim 2: two heavy runs at the head are green on the named jobs (judged 0ec8ab85f)

`gh run view <run> --json headSha,jobs`: both `workflow_dispatch`, attempt 1, headSha 0ec8ab85f.
Each job below concluded `success`, and its log shows the named step done:

| Job / step | run 53014313399 | run 53014319638 |
| --- | --- | --- |
| integration (1) / comment-anchors | 164151596055, done 9770 ms | 164151613749, done 9511 ms |
| frontmatter-schema / fm-001-s2-changed-value | 164151596166, done 4162 ms | 164151614106, done 4349 ms |
| lifecycle-sync / work-003-s1-typing | 164151596345, done 2294 ms | 164151614282, done 2266 ms |
| rendering-core / preview-003-s1-stale | 164151596271, done 2398 ms | 164151614290, done 2442 ms |

Read while both runs were still in progress (visual and equality jobs). Run 53014319638 has `stress (1)` red
(164151613882: `scenario find-in-preview: locator.click: Frame was detached`); run 53014313399 has it green at
the same SHA. That test (`findInPreview.test.ts`) is not in the diff, failed the same way on CR-753 per
`debugger/diagnosis-stress-find.md`, and is out of the spec's scope. No run was dispatched or rerun.

## Claim 3: `just check` passes (judged 6768842 for the local run, 0ec8ab85f for the forge)

- before first push at 6768842: `just check`: pass (`work/just-check.log`: `check: passed`, wall 875.9 s;
  CR log note 16:14:52Z, before the push of 16:16:29Z).
- `gh pr checks 924` at 0ec8ab85f: static, static-unit, static-windows, static-windows-unit, security, embed,
  viewer-graph, visual 1-4, equality 1-4, checks, report: all `pass`; the rest `skipping`.
- Not run here (not the Verifier's).

## Claim 4: no test removed, skipped or weakened, no timeout raised as the fix (judged 0ec8ab85f)

`git diff origin/main...HEAD` (11 files, all `M`); `git diff -U0 -- test` filtered on
`.skip|.only|todo|assert|timeout|_000|test(|step(`:
- no skip, only or todo added; no test, step or path removed. The one deleted function is the local `typeAt` of
  `lifecycle-sync.acceptance.ts`, replaced by the shared one of `previewWalk.ts`.
- every removed assert of the two frontmatter tests is back with the same condition and message; the undo test
  gains two `assert.equal(getText(), original)`.
- limits unchanged: `typeAt` keeps the default 10 s of `realInput/harness.ts` `waitFor`; `actInSourceEditor`
  keeps the 20 s the save and undo waits had (the 2 s slices are inside it). The added 500 ms is a hold the
  focus must last, not a raised limit.

## Claim 5: the only `src/` change is an inert test hook (judged 0ec8ab85f)

`git diff origin/main...HEAD -- src` (4 files) and a search for `heldRenders|holdRenders(|holdRendersForTests(`:
- `startUnlessHeld` returns `start()` at once, synchronously, while `session.heldRenders` is undefined.
- `heldRenders` is set only by `holdRenders`, called only by `holdRendersForTests` (testHooks.ts, exported like
  the other test hooks) and by `test/walks/bench.ts`.
- `sessionFactory.ts` only wraps the unchanged `sharedRenders.acquire` call.
