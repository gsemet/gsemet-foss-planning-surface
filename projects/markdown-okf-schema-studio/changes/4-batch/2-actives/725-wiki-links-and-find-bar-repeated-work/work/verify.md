# CR-725 verification

Result: VERIFIED
Head: c104449ca617a1b4286d59994e01cff5ed5d9e52
open: C11, first half only, **UNVERIFIED:** `just check` has not passed as one run at this head (it failed on this machine); PR CI is green at this head.

## Claims

Judged at `c104449ca617a1b4286d59994e01cff5ed5d9e52` (written `c104449` below); before = `c83b861`. Full pass, PR 873 draft,
`gh pr view 873` -> `headRefOid c104449ca...`. `<work>` is the CR's work folder, evidence in `<work>/verifier/evidence/`.
I ran targeted tests only, because the CR adds test files and changes what they cover; no suite, gate or `just check`.

C1: met (c104449). Times of 20 wiki links, 10,001 files, median of 7: before 170.5 ms, after 37.6 ms.
Not measured again (Coder's figures, `<work>/coder/measure/c1-*`): I read `c1-wiki-links.cjs` (real window, 14 present and 6 missing links, from the `focus` event to the last answer) and recomputed both medians from the raw samples (160.8..195.1 -> 170.5; 29.3..43.4 -> 37.6).
Limits: before taken on `68d0e104` (`links.ts` same as `c83b861`), after on the first round's code. That the head makes no search on return is shown in a real window under C3.

C2: met (c104449). `c2-find-bar.cjs` run again by me, 2,032,661 characters, 9 runs, two runs each side, medians in ms (`c2-*.txt`):
before first 200.8/205.5, next 220.4/222.1, Enter 10.8/9.8, edit 220.6/225.4;
after first 190.1/189.9, next 64.5/65.8, Enter 24.1/24.7, edit 94.5/99.4.
Next characters about 3.4 times faster, search after an edit about 2.3 times, first character about unchanged.
Enter reads higher after in this back-to-back script. With 1 s before each Enter (`c2-enter-paused-*.txt`): first 9.1 -> 11.3, later 27.8 -> 24.6, drawn 32.8 -> 35.7 and 53.7 -> 51.2; a count of the calls made by Enter shows less work after (`verifier/c2-enter-cost-*.txt`). So Enter is about unchanged; the difference is work left from the key before.

C3: met (c104449). `node scripts/node-test.mjs verifier out/test/session/wikiSearchKept.requirements.test.js` -> 7 pass after; on `c83b861` 1 pass, 6 fail (`actual: [ 'Missing.md', 'Note.md' ], expected: []`) (`tests-before.txt`, `tests-after.txt`).
Real window (`real-window-*.txt`): two targets created where the watcher does not report: after, `Alpha=local Nowhere=blocked` stays (no search); before, `Alpha=blocked Nowhere=local` (searched again). After a reported `.md` creation, searched again on both.

C4: met (c104449). Same run, passing: "a click always searches, and its result replaces the kept one", "a link check that ends after a click in another preview does not replace what the click found", "a name whose file can change unnoticed is searched at each link check", "a kept path that no longer exists, an overtaken search and a failed one are searched again", "the number of kept names is limited, and the oldest goes first".
Code: `watchStemRoot` is called only by `src/host-vscode/activation.ts` and `hostEvents.onFoldersChanged`, so the embedded Studio keeps nothing. Real window: a kept path deleted without report -> searched again (`Nowhere=blocked`).

C5: met (c104449). `env STUDIO_REQUIRE_CHROMIUM=1 ... out/test/page/findBarReadsInChromium.test.js` -> 6 pass after; on `c83b861` 2 pass, 4 fail (`the next characters read nothing`, `actual: 33, expected: 0`).
Real window, 43 top-level blocks: blocks read after: first character 42, five more 0, option 0, Enter/Shift+Enter/Next 0, one paragraph edited 1; before: 42 at each character, option and edit.

C6: met (c104449). "the matches are those of the page as it is after each change" passes after (and before, as expected of a comparison with a full read).
Code: the attributes watched (`hidden`, `class`, `aria-hidden`, `data-render-state`, `data-find-ignore`, `data-sphinx-preview-find`) cover every input of `isSkipped` in `findIndex.ts`.

C7: met (c104449). PR CI job `visual` (162103699358), log: `✔ Replace after lines were added above the match sends its new lines and changes it only`. The test asserts the source sent is the moved text with only the match changed.

C8: met (c104449). "a closed bar watches nothing, and opening it again finds the new text" passes after, fails before. Code: `close()` disconnects the observer; `refresh()` and `showReplaced()` return when the bar is not open, so a page update cannot start it again. Real window: closed, edited, reopened: finds the new text (`1 of 1`).

C9: met (c104449). `env STUDIO_REQUIRE_CHROMIUM=1 ... node-test.mjs verifier` on `page/{findReplace,runtimeFindFromBlockEditor,linkEditModeClick,linkTooltipPending}`, `session/{links,linkEnrichment,diagReq.links.requirements,toolbarReq.requirements,eventFanOut}` -> `tests 108, pass 108, fail 0, skipped 0`; `findReplaceInChromium` passes in the `visual` job.
`git diff origin/main...HEAD -- test`: the named test changes one assertion message ("a request after" -> "a click after"); `eventFanOut.test.ts` gets one line in a fake (`events: { watchesStemRoot: () => false }`), its assertions unchanged; `findReplaceInChromium.test.ts` gets one new test and one import.

C10: met (c104449). `gh run view 52406928360` -> `success`, `headSha c104449ca...`. Job `integration (1)` (162109131087): `STEP done: find-in-preview (6746 ms)`, `Exit code: 0` (that step runs `findInPreview.test.ts`).

C11: PR CI half met, `just check` half **UNVERIFIED** (c104449).
`gh pr checks 873`: every required job passes (static, static-unit, static-windows, static-windows-unit, visual 1 to 4, equality 1 to 4, security, embed, viewer-graph, checks); the real VS Code jobs are the run of C10.
Driver's note: `before first push at c104449: just check: FAILED release-tests (1: review skill watch test) and unit (17: diagram picking and edit equality, files untouched by the CR, main CI green at b554c89); CI decides`.
`<work>/gates/just-check-r4b.log` confirms it. `just-check-r4.log`, same head, not finished, shows `release-tests passed (549.4 s)`; CI `static` shows `release-tests passed`, `static-unit` `unit passed (352.0 s)`; none of the failing files is in the diff. The project rule (constitution, section 4) takes green CI at the commit as completion.

## Other points of the specification (c104449)

- New Chromium test file in `test:breakout` (`package.json`, and the list of `test/build/test_workflows.py`): in the diff; `visual` job ran it, `tests 187, pass 187, skipped 0`.
- CHANGELOG: one `perf:` line under Unreleased. Requirements: PREVIEW-042, 054, 058 and `tiers/log.md` in the diff.
- Images: none. Before and after: `verifier/evidence/before-after.md`.
- No background task started by me; no process of this worktree left (`Get-CimInstance Win32_Process` filtered on the worktree: nothing). Detached base worktree removed; `git status --short` clean.
