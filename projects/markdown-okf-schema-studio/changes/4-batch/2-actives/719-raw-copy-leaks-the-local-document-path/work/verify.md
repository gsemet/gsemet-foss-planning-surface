# CR-719 verification (repeat pass after a rebase with conflicts)

Result: VERIFIED. C1 to C9 hold at the pushed head, on bundles rebuilt there; no folder name or user name reached a clipboard or drop format.
Head: c2cb9bb343352877a3f1677cea79cc23a897780c
open: none
Note for C9, not a failed claim: the one `just check` at this head had one unit test fail under load; the PR's unit jobs pass at the head.

## What changed since 35a8f6a

`git range-diff ef8600c1..35a8f6a8 db8e5200..c2cb9bb3`: only CHANGELOG, `package.json` and `test_workflows.py` list order, `log.md`,
and one comment in `test/walks/editing.test.ts`. `git diff --stat 35a8f6a8 c2cb9bb3` on `rawCopy.ts`, `exportContent.ts` and the
three test files of the CR: empty. `git diff ef8600c1 db8e5200 -- src/page src/host-vscode src/core/render`: `main` adds no copy or
drag handler and no attribute that holds a path. PR 859: head c2cb9bb3, `MERGEABLE`, one commit on `origin/main` (db8e5200).

## Commands

All at c2cb9bb343352877a3f1677cea79cc23a897780c, in the CR's worktree, `git status --short` empty.

[T] `npm run compile && npm run bundle && npm run bundle:web-host`, then
`STUDIO_REQUIRE_CHROMIUM=1 node --import ./scripts/register-myst-patches.mjs --test out/test/page/localPathsInChromium.test.js out/test/core/export/htmlExport.test.js out/test/page/runtimeRawCopy.test.js`
-> `tests 164, pass 164, fail 0, skipped 0`.

[P] `node --import ./scripts/register-myst-patches.mjs verifier/probe-delta.cjs` -> `verifier/evidence/probe-delta-c2cb9bb.log`, `errors: []`.
The probe of the first pass with `main`'s new syntax added (a GitHub alert between context tags, a csv table, a grid card with a
link): real page builder on a folder of an invented name, real Ctrl+C / Ctrl+V, real mouse drags, real export, real paste into
the block editor. It looks for the temporary folder, the invented name, the login name, the home folder, `file:` and the
application data folder. The live page holds all of them, so the detector works.

[B] carried from 35a8f6a: the head's tests on the base sources, 14 of 164 fail (`verifier/evidence/new-tests-on-base.log`);
the fix and these three test files are byte-identical at c2cb9bb.

## Claims

C1 VERIFIED (c2cb9bb): [P] live page: 39 `data-sphinx-source-file`, 2 `data-plantuml-base`, 8 local image sources. Raw copy by Ctrl+C, and after Ctrl+A of the whole page: types `text/plain, text/html`, `leaks: {}`, no `data-*`, plain text equals the source, no script. [T] pass. "Fails without the fix": [B], carried from 35a8f6a: fix and test unchanged.
C2 VERIFIED (c2cb9bb): [P] no source text yet (also Ctrl+A), edge in the old side of a card, chrome-only selection, block selection (menu Copy and Ctrl+C): `leaks: {}`, no `data-*`; plain text is the shown text where the page takes the copy; no old side in the HTML; a copy in a text control is not prevented. [T] pass.
C3 VERIFIED (c2cb9bb): [P] drags of selected text, of the local images (the alert's and the grid card's too), of the diagram file link and of local, alert, card, heading, wiki, download and contents links: `leaks: {}`, no `data-*`, no `text/uri-list` for images and links inside the page. [T] pass, handles included.
C4 VERIFIED (c2cb9bb): [T] the export test passes. [P] real export: no `data-plantuml-base`, no folder or user name; its one `file:` hit is the CSS selector `.myst-diagram-file:has(`. "Fails without the fix": [B], carried from 35a8f6a: fix and test unchanged.
C5 VERIFIED (c2cb9bb): [P] the copied HTML pasted with Ctrl+V into the block editor: text, bold, list and table as Markdown, the local image as its alt text, `leaks: {}`. Same output as the first pass, which compared it with the base; `src/core/paste` is not changed by `main`.
C6 VERIFIED (c2cb9bb): [P] `liveBefore` equals `liveAfter` after all copies and drags; `clickOpensEditor: true`. [T] pass.
C7 VERIFIED (c2cb9bb): [T] the raw copy tests pass. Changed only in cases of 3.2: carried from 35a8f6a: `runtimeRawCopy.test.ts` and `capture_raw_copy.py` are byte-identical. `gh pr checks 859`: visual, visual-2, visual-3, visual-4 pass at the head.
C8 VERIFIED (c2cb9bb): heavy run 52314788428, `headSha` c2cb9bb343352877a3f1677cea79cc23a897780c, job `integration (2)` (161794157073) `success`, its log: `passed: real-input/raw-copy (7494 ms)`. The run itself was still in progress when read (only its `report` job), not waited for.
C9 VERIFIED (c2cb9bb): `git rev-list --count HEAD..origin/main`: 0, one commit on it. PR run 52314157063, `headSha` c2cb9bb3, `success`; `gh pr checks 859`: every job pass or skipped. The unit's note, not re-run by me: `before first push at c2cb9bb: just check: unit 9123 pass, 1 fail (restrictedSettingsSession JAR values, load flake: file alone 9/9), every other step pass`; `work/just-check-3.log` shows that one failure, in a file the CR does not touch. The `unit` step passes at the head in jobs `static-unit` and `static-windows-unit` of run 52314157063 (logs: `check: unit passed`). `handoff CR-719`: no long gate configured, so none was run.

## Beyond the specification

Cut (c2cb9bb): `verifier/probe-cut.cjs`: Ctrl+X and menu Cut on a content selection in reading mode write nothing (`verifier/evidence/probe-cut-c2cb9bb.log`).
Web and mail links (c2cb9bb): [P] dragged `https://example.com/web` and `mailto:a@example.com` keep their address.

## Requirements and observations

Requirements (c2cb9bb): the same requirement changes as at 35a8f6a; `log.md` keeps the CR's entry beside `main`'s; CI job `static`, which runs `just requirements-ids-check`, passes at the head.
Observation (carried from 35a8f6a: unchanged): specification 3.6 says the StRS text does not change, but the diff edits StRS-MDOKFSTUDIO-EDIT-010 (`proposed`, so no approval is affected).
No visual change, so no screenshot was taken and there is no image to check.
