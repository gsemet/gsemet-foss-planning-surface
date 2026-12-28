# CR-719 verification (full pass)

Result: VERIFIED. C1 to C9 are proven at the pushed head; no folder name or user name reached a clipboard or drop format.
Head: 35a8f6a82e6113ae35caa117356dc9d7fac06d6a
open: none
For the Driver, not a failed claim: `main` moved after the push (db8e5200, 28 commits); PR 859 now says CONFLICTING. This verdict is for this head only.

## Commands

All at 35a8f6a82e6113ae35caa117356dc9d7fac06d6a, in the CR's worktree, `git status --short` empty before and after.

[T] `npm run compile && npm run bundle && npm run bundle:web-host`, then
`STUDIO_REQUIRE_CHROMIUM=1 node --import ./scripts/register-myst-patches.mjs --test out/test/page/localPathsInChromium.test.js out/test/core/export/htmlExport.test.js out/test/page/runtimeRawCopy.test.js`
-> `tests 164, pass 164, fail 0, skipped 0`.

[B] Without the fix: detached worktree of ef8600c1 (the head's parent) with the head's `test/`, compiled, the same three files
-> `tests 164, pass 150, fail 14` (names in `verifier/evidence/new-tests-on-base.log`). The worktree was removed afterwards.

[P] My own probe, `node --import ./scripts/register-myst-patches.mjs verifier/probe.cjs`: the real page builder on a
folder of an invented name; real Ctrl+C / Ctrl+V reading every clipboard type, real mouse drags reading every drop type,
the real Export message, a real paste into the block editor. It looks for the temporary folder, the invented name, the
login name, the home folder, `file:` and the application data folder, also URL-encoded, with backslashes and inside
base64 data URLs. `verifier/evidence/probe-head.log` (after) and `probe-base.log` (before); see `before-after.md`.
The detector works: the live page holds all of them, and on the base they reach copies, drags and the export.

## Claims

C1 VERIFIED (35a8f6a): [P] live page: 33 `data-sphinx-source-file`, 2 `data-plantuml-base`, 6 local image sources. Raw copy by Ctrl+C: types `text/plain, text/html`, no leak, no `data-*`, plain text equals the source; after Ctrl+A of the whole page: the same, and no script. [T] `a raw copy of everything holds no local path and no data-* attribute, and the live page keeps them` passes; it fails in [B] (`raw copy: the HTML names the folder of the document`).
C2 VERIFIED (35a8f6a): [P] no source text yet (also Ctrl+A): no leak, no `data-*`, plain equals the shown text. Edge in the old side of a card: no leak, HTML without the old side. Chrome-only selection: `text/plain` only ("chip words"). Block selection, menu Copy: taken by the page, plain equals shown, HTML clean; keyboard Ctrl+C: the block copy path, the clipboard of the probe unchanged. Text control: copy not prevented. [T] its three copy tests and the four changed raw copy tests fail in [B]; `a copy in a text control stays the browser's own` passes on both (behaviour kept).
C3 VERIFIED (35a8f6a): [P] mouse drags of selected text (several blocks, and everything), of six local images (plain, spaced name, linked, figure, raw `img` with `srcset`, `picture`), of a diagram file link, of local, heading, wiki, download and table of contents links: no leak, no `data-*`; no `text/uri-list` for images and links inside the page. On the base the same drags carry the folder in `text/html` and `text/uri-list`. [T] the five drag tests fail in [B]; `the row, column and list item handles still move their item, and a click still opens a block` passes on both.
C4 VERIFIED (35a8f6a): [T] `the path the page holds for a PlantUML file is not exported` passes; fails in [B]. [P] real export: no `data-plantuml-base`, no folder or user name. Its one `file:` hit is the CSS selector `.myst-diagram-file:has(`, not an address. The base export leaks all of them.
C5 VERIFIED (35a8f6a): [P] the copied HTML pasted with Ctrl+V into the block editor gives the same Markdown as on ef8600c1 for text, bold, list and table; the local image gives its alt text. The pasted HTML leaks on the base, not at the head.
C6 VERIFIED (35a8f6a): [P] the counts of `data-sphinx-source-file`, `data-sphinx-preview-document`, `data-plantuml-base` and local image sources are the same before and after all copies and drags; a click on a block then opens the editor. [T] same assertions in the new test.
C7 VERIFIED (35a8f6a): `git diff ef8600c1 35a8f6a -- test/page/runtimeRawCopy.test.ts test/visual/capture_raw_copy.py`: the expectations changed only in cases of 3.2, plus `@tests_req` labels and the mock's `toString`. They pass in [T]; the PR's visual jobs are green.
C8 VERIFIED (35a8f6a): `gh run view 52296004693`: attempt 2, `success`, headSha 35a8f6a82e6113ae35caa117356dc9d7fac06d6a; job `integration (2)` log: `passed: real-input/raw-copy (8472 ms)`.
C9 VERIFIED (35a8f6a): at the push the head was one commit on `origin/main` (ef8600c1). The unit's note: `before first push at 35a8f6a: just check: pass` (not re-run by me). `gh pr checks 859`: all pass; PR run 52295868722 attempt 2, `success`, same headSha. `handoff CR-719` shows no long gate configured (`none in chantier.yaml`), so none was run.

## Beyond the specification

Web and mail links (35a8f6a): [P] dragged `https://example.com/web` and `mailto:a@example.com` keep their address in `text/uri-list` and `text/plain`.
In-page link drags (35a8f6a): [P] no `text/uri-list`; `text/plain` is the link's text.
Cut (35a8f6a): `verifier/probe-cut.cjs`: Ctrl+X and menu Cut on a content selection in reading mode write nothing (`probe-cut.log`).
Live attributes (35a8f6a): paths remain only in `meta`, `script` and image or `source` addresses, all left out or removed from what leaves the page; no visible text holds one.

## Requirements and observations

Requirements (35a8f6a): the diff adds EDIT-141 and new scenarios in EDIT-055, EDIT-060 and PREVIEW-068, a `log.md` entry and the CHANGELOG line.
Observation: specification 3.6 says the StRS text does not change, but the diff edits StRS-MDOKFSTUDIO-EDIT-010 (`req_lifecycle: proposed`, so no approval is affected).
No visual change, so no screenshot was taken and there is no image to check.
