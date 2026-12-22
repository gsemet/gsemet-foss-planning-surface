# Verify CR-653: first-word comment start (PR 768, draft), delta pass at a7574a5
Result: VERIFIED. Delta of rounds 4 and 5 proved at the head below; the rest carried from 24e49ec.
Head: a7574a5a1c448a0b7670b31f7e7d58222ce0ce6d
open: none
Wording: Autonomous decisions: "Deleting such a thread removes one space of an author's own multi-space gap." -> "Deleting such a thread gives back every space the author wrote." (stale since 8ae6c18)
Wording: Test plan: "pass at 24e49ec" / "(34 of 34) at 24e49ec" / "Real Studio window ... at 24e49ec" / "CI is green at 24e49ec" / "Verified at 24e49ec" -> name a7574a5 (heavy run needed at the new head)
Wording: Test plan: "the heavy CI run is green at 86a58b4, and the only later change is the changelog line" -> not true any more (a task-box fix and a test change came after); name what the new head's heavy run covers
Wording: Known gaps/Deliverables: add the task-box fix to the Summary (deleting a task-item thread keeps every space)

## Delta pass at a7574a5 (base 317a39d)
Interdiff: `git range-diff` shows commits 1-2 as rebase noise only (changelog line, requirements log context), plus two new commits: 8ae6c18b (inFileCatalogue.ts: the task-box start always adds one space; inFileStart.ts and REVIEW-045 marker line; two catalogue rows) and a7574a5a (inFileRepair.test.ts helper; SwRS-046 S2 and docs/user/review-comments.md wording).

### (a) Specification still met at a7574a5
- Command: `npx tsc -p .` then `node --import ./scripts/register-myst-patches.mjs --test` on inFilePlacement, placementCatalogue, inFileStart, inFileRepair, inFileTextMove, inFileTextMoveStart, consecutiveThreads, placementMatrix (JS reader matrix, rendering unchanged) and session commentRepairOnSave, textRetargetComments: 510 tests, 510 pass, 0 fail (`verifier/evidence/delta-tests-a7574a5.log`). The old-form repair rows pass with the new helper (the 'task item (R1)' row that was red in CI included).
- Chromium rows `STUDIO_REQUIRE_CHROMIUM=1` commentInContainerInChromium + textGripDragInChromium: 34 tests, 34 pass (`chromium-a7574a5.log`): highlight is exactly the word, both grips, drag to the first character, as at 24e49ec.
- Not rerun: Python `just sphinx-check` (the delta changes only the task-item space count, the JS matrix cases for it pass; CI static, static-windows green at the head) and the real VS Code window (cases were nested note, card, list item, paragraph: none a task item). Both carried from 24e49ec with that reason.
- CI: `gh pr checks 768`, run 51054163887: checks, embed, report, security, static, static-windows, viewer-graph, visual x4, visual-scope pass; the real-window jobs skip on a PR. Remote branch head = a7574a5a (git ls-remote).

### (b) Task-item thread deleted keeps every space
- Independent probe (`work/scratch/task-spaces-probe.cjs`, run with the project's loader): for a task item with 1, 2, 3, 5 spaces, a tab, and space+tab after `[x]` and `[ ]`, in LF and CRLF, plan a new thread on the first word with `planNewThread`, read it back, `planDelete`, compare with the source: 24 cases, 0 differences (`task-spaces-probe-a7574a5.log`).
- Catalogue rows added in 8ae6c18 (two and three spaces, LF and CRLF) pass inside the 510.
- Side effect judged: with a 1-space item the writer now gives 2 spaces (always-one-space added), so the MyST-Parser/Sphinx checkbox still holds, as 'item 6' at 24e49ec proved for two spaces.

### (c) The three wordings agree
- SwRS-046 S2 row (line 145): "shows `[^1]` as a link in the text and the footnote's text as a code block".
- docs/user/review-comments.md line 84: "`[^1]` as a link and the footnote's text as a code block".
- PR body Known gaps (as posted, read with `gh pr view 768`): "`[^1]` shows as a link and the footnote body as a code block ... the owner should confirm it". Same cost. Note: the owner has since accepted it ("Accept, documented"); the PR body still says "the owner should confirm it" (Wording: Known gaps: "the owner should confirm it" -> "the owner accepted it").
- grep for other statements of the footnote cost (md files): only these and the requirements log, which agrees.

## Carried from 24e49ec (below, unchanged)

Base judged for before: origin/main e4516b2a10b095d1881971f302ffeb08ee6ebad5
open: none
Not run: `just check` (whole) and `just preflight`; I ran the targeted tests, `just sphinx-check`, the Chromium rows, the real window and the CI list instead (item 11).
Deviations judged, all disclosed in the PR and the docs, none a failure:
- Task item with two spaces after the box: justified, a one-space marker loses the checkbox in MyST and Sphinx (item 6, 7).
- `- **Inner** text` inline form: GitHub renders it unchanged (item 7).
- Footnote R3 in a plain reader reads as a link reference definition: WORSE than the spec's "one more break" (shows `[^1]` as a link and the footnote body as a code block). Documented in SwRS-046 S2; the owner should confirm it.
- CFM 0.1 edited in place on the owner's word of 2026-12-21, against the CONTRIBUTING version rule.

Items below judged the head 24e49ec (carried from 24e49ec at the new head: the rebases changed no placement code, see the delta section)468022a7438ca2727772a281762ccc650 unless a line says "base". Evidence files are in `verifier/evidence/` (text only, the home folder is replaced by `<HOME>`). No image was captured, so the look check does not apply. The tests were run from the worktree (`out/` rebuilt with `npx tsc -p .`, git status stayed clean).

## Item 1. The reproduction fails on the base, passes at the head
- Head: `placementCatalogue.test.ts` (28 rows, LF and CRLF, including the reproduction table rows) passes, in `core-session-tests-24e49ec.log`.
- Base src, throwaway copy in scratch (the `resolveStart` import stubbed, since the base has no such file): `catalogue-on-base-src.log`: 56 tests, 10 pass, 46 fail. Every reproduction row fails, in LF and CRLF.
- Other head tests on base src (`head-tests-on-base-src.log`): 83 tests, 18 fail (old-form repair, session open and save).

## Item 2. Catalogue rows, items 3-5 planner, reading, repair, save
Run at the head (`core-session-tests-24e49ec.log`): `inFilePlacement`, `placementCatalogue`, `inFileStart`, `inFileRepair`, `inFileTextMove`, `inFileTextMoveStart`, session `commentRepairOnSave`, `textRetargetComments`, `consecutiveThreads`: 205 tests, 205 pass, 0 fail. Old forms are read at once and rewritten at the next save (repair tests). Deletion round trips are asserted byte for byte (table pipes apart).

## Item 6. Matrix, JS and Python, and with a place made unsafe
- JS at the head (`matrix-js-24e49ec.log`): 301 tests, 301 pass (56 cases, places R0 95, R2 31, R1 8, R3 8, R4 7, exception 1; 28 cases with `allowed` differences, each with a reason).
- Python at the head, `just sphinx-check` (`sphinx-check-24e49ec.log`): 304 passed (4 mapping, 300 matrix), exit 0.
- Unsafe place, JS: the planner mutated to drop `tail: eol + prefix` (`mutation-diff.txt`): 357 tests, 76 fail (`matrix-js-with-unsafe-place.log`). The planner's own safety checks fall back to other places, so these are exact-text failures.
- Unsafe place, Python: the 31 R2 cases made line-opening through a mutated case list: 52 failed, 248 passed (`python-matrix-unsafe-place.log`); the first failure prints the reader differences.
- One-space task item: Python matrix fails on MyST-Parser and Sphinx (`<li>` loses the checkbox, list loses class `simple`), so two spaces is a justified correction of the spec.

## Item 9 (and 5b). Moving a start edge to the first character
- Head: `inFileTextMoveStart.test.ts`, 14 block cases (start edge to the first character, end edge to the last, and back), LF and CRLF, all pass (inside the 205).
- Base src copy (`moves-on-base-src.log`): 30 tests, 1 pass, 29 fail; all 14 blocks fail in LF and CRLF, and the title-word test fails.

## Item 8. Chromium page rows
`STUDIO_REQUIRE_CHROMIUM=1` on `commentInContainerInChromium` and `textGripDragInChromium` (`chromium-24e49ec.log`): 34 tests, 34 pass. The first-word rows highlight exactly the word with both grips for: nested admonition body, titled admonition body, second card, first tab, list item, GitHub alert, footnote, card title word, admonition title word. The start grip dragged to the first character of an untitled admonition and of a task item is accepted by the host. The tab-title word is covered by a planner row only (a tab label is a page button). I did not run these rows on the base (not requested).

## Item 7. GitHub renderer
`scratch/gh/run.mjs`, results `scratch/gh/github-results.json`: 18 pairs, each request sent once, one at a time, to `gh api markdown`, neutral text, each pair without markers versus with markers.
- Identical: R0 inline, ATX heading, task item `- [x]  <start>` with two spaces (checkbox kept, `contains-task-list`, `task-list-item`, checked), the same with one space, unchecked two-space task item, table with pipes, table without pipes (against the pipes-added form), R2 paragraph, R2 GitHub alert (`markdown-alert-note` unchanged), R2 later paragraph of a list item, `- **Inner** text` in both forms, R4 code, the continuation exception.
- Different, as the spec accepts: R2 `:::` admonition and card (GitHub shows raw `:::` text, one extra paragraph break); R3 numbered item (one leading space in the `<li>`, no visual effect); R3 footnote (only the random hash ids differ, structure identical).
- Footnote in a plain reader (markdown-it commonmark and marked): `[^1]` becomes a link `href="!--%20COMMENT:t_x:start%20--"` and the footnote text a code block showing `-->`. Worse than the spec's "one more break"; documented honestly (SwRS-046 S2, user docs, PR body). Not a failure.

## Item 10. Real Studio window, before and after
Harness: the repo's real-input harness (`test/integration/realInput`) driving real VS Code 1.151.0 over CDP, through a throwaway copy under `scratch/` with one probe scenario `first-word-probe` registered (copies removed after the runs; the head copy was the head's files plus that one file, the base copy had `src/` from origin/main). The probe uses a real double-click on the first word, the Comment button, the typed text "Please check." and Mod+Enter. The author name was a neutral one. No image was captured. Logs: `realwindow-after-run.log` (`passed: real-input/first-word-probe (12775 ms)`), `realwindow-before-run2.log` (`passed ... (52517 ms)`), raw results `realwindow-after-raw.json`, `realwindow-before-raw.json`. In the base copy a first attempt (`realwindow-before-run.log`) failed with `Timed out waiting for the highlight.`, which is the base defect itself; I then made only the base copy's compiled probe tolerant (it records the missing highlight) and reran.

After, head 24e49ec (every case: highlight is the word only, grips start and end, badges 0):

| Case | Saved source (thread block elided) | Highlight |
| --- | --- | --- |
| Nested admonition | `::::{note}\n:::{tip}\n<start>\nInner<end> words here.\n:::\n::::` | Inner |
| Second card | `:::{grid-item-card}\n:class: tip\n<start>\nSecond<end> card text.\n:::` | Second |
| List item | `- First item\n- <start>\n  Second<end> item text` | Second |
| Paragraph | `Intro.\n\n<start>\nInner<end> words here.` | Inner |

Before, base origin/main (same flow):

| Case | Saved source | Highlight, grips |
| --- | --- | --- |
| Nested admonition | `Intro.<start>\n\n::::{note}\n:::{tip}\nInner<end> words here.` (start glued at the end of the paragraph before the admonition) | Inner, no grips |
| Second card | `:class: tip<start>\nSecond<end> card text.` (glued to the option line) | no highlight, a badge instead |
| List item | `- First item<start>\n- Second<end> item text` (start in the previous item) | Second, grips start and end |
| Paragraph | `Intro.<start>\n\nInner<end> words here.` | Inner, grips start and end |

The base saves the start in the block before the word in all four cases (the defect of the CR); the head puts it on its own line inside the block of the word, and the grips and highlight are right in all four.
Leftover check: no `Code.exe` process remained after the runs (`tasklist`, 0).

## Item 11. Gates
- `gh pr checks 768` at the head (run 51031980815, headSha 24e49ec, event pull_request, success): checks, embed, report, security, static, static-windows, viewer-graph, visual, visual-2, visual-3, visual-4, visual-scope pass; pages, gallery, release, tag-release, acceptance, integration, perf, release-check, stress, toc-loop skip (PR run). The PR is a draft.
- Heavy run 51025391505 at 86a58b48 (log `ci-51025391505.log` and the run): conclusion success, including acceptance, integration 1-3, stress 1-2, perf, visual*. 24e49ec only adds the PR number to a changelog line (`docs: name the pull request in the changelog line`), so the heavy run still covers the code.
- Instead of the whole local `just check` and `just preflight` I ran the targeted tests above, `just sphinx-check`, the Chromium rows and the real window. The Driver reports its pre-push `just check` at 86a58b4 passed except `unit` (stalled) and `release-tests` (scoop shim); I did not rerun it.

## Housekeeping
- No background task of mine is left running (all runs were foreground or ended; no `Code.exe` after). The junctions to the worktree's `node_modules` in my scratch copies were removed with `rmdir` and the copies deleted.
- The worktree was never edited (`git status` clean at the head). Wording faults: none found (the PR description was not given and not judged).
