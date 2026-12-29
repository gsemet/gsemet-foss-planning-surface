# CR-743 verify

Result: VERIFIED. PR https://github.com/gsemet/markdown-okf-schema-studio/pull/897, base 27cd6f626c59abdf3e01f7a5a0ffd6a9869b0dc5.
Head: 6dc4eba120ee793813f4397afc0758c42ad81d1a
Proof: D1, Q1-Q3, C1-C9 below, all judged at 6dc4eba; nothing carried.
open: none

## Setup (6dc4eba)

- `git rev-parse HEAD` = `gh pr view 897 --json headRefOid` = `6dc4eba120ee793813f4397afc0758c42ad81d1a`; `git status --porcelain` empty at the start and at the end.
- Built at head: `npm run compile`, `npm run bundle`, `npm run bundle:web-host` ("Web host built: out/embed/host/").
- Probe: `scratch/verifier/probe.cjs`, the embedded Studio (real session, built preview page) in headless Chromium 161. Command: `node probe.cjs . after - basic,paste,editor,tall,include,band,narrow,empty`: 38 `ok`, `failures 0` (log `scratch/verifier/probe-head.log`).
- The drag is DragEvents with a DataTransfer dispatched in the page; the answers come from the real session, none is faked. A native CDP drag was tried first: Chromium turns its `file:` address into `about:blank#blocked`, so nothing is posted. The native drag events in a real window are CI's (C6).

## Claims (all at 6dc4eba)

D1 proven: a refused drop shows `Drop refused: Only files inside a workspace folder can be dropped.` on screen (C1, C6, C8).

Q1 proven (place and time): the notice is a child of the bar that showed the drop marker (`markedBar: true`, box [127,127,430,171] in a 960x640 window, painted, on top, clear of the toolbar), and was removed after `lifeMs: 6016`.

Q2 proven (words): exact text `Drop refused: ` + the host's reason, for two real reasons (outside the workspace; "Text cannot be pasted next to a block that comes from an included file.").

Q3 proven (partly refused drop): `[INSIDE, OUTSIDE]` writes the good file and shows no notice (`ok partly refused: written, no notice (as before): []`).

C1 proven: probe, refused drop: one notice, exact text, at the bar of the drop, nothing written (`changes: []`), scroll unchanged (0), block selection kept (2 selected before and after). New tests at head: `node --import ./scripts/register-myst-patches.mjs --test out/test/page/runtimeFileDrop.test.js out/test/session/dropFiles.requirements.test.js`: 26 pass, 0 fail. "Fails on the previous code": the same two head test files compiled in a detached base worktree: 17 pass, 9 fail, among them "a refused drop shows one notice with the reason at the bar that took the files". The base probe shows the same: status text set, `notices: []`. (These two files only, not the suite: the CR adds these tests.)

C2 proven: still shown about 5 s after; gone by itself (`lifeMs: 6016`); a second refusal leaves one notice at its own bar, with its own 6 s; an accepted drop removes it, writes `[Getting started](notes/guide.md)`, shows none and clears the block selection.

C3 proven: status element text = the reason; notice `aria-hidden="true"`, no `tabindex`, no child element (text only), focus unchanged (`BUTTON`); the reason occurs once in the frame's accessibility tree (`ariaSnapshot`, count 1, no "Drop refused").

C4 proven: a refused paste through the real session (Ctrl+V on a selection, "Failed to execute 'readText' on 'Clipboard': Read permission denied.") shows no drop notice and writes nothing. Edit mode off: no marker, notice or status. Drag with no file: no notice. Block editor open: no marker, no notice.

C5 proven: the 26 tests above include "a refused drop is answered as a drop, with its reason, also when the message never reaches the handler" (the `refuseRequest` path) and the accepted drop with `op: "drop"`; both fail on the base code. `git diff 27cd6f626..HEAD`: the only existing assertion changed is `op: "paste"` to `op: "drop"` (plus `dropId`); the host's reason strings are unchanged in `sourceEdits.ts` and `pageMessages.ts`.

C6 proven: heavy run 52504138340 (workflow_dispatch, headSha 6dc4eba), job `integration (1)` success: `STEP done: drop-files (1866 ms)`, `ci-integration: passed`. Its artifact image `verifier/evidence/after-cream-real-window-ci.png` shows the notice by the insertion bar in a real VS Code window; the passing step asserts its text, its box inside the window and the source unchanged by the outside drop. No VS Code window was run here.

C7 proven: 90-item list, window 960x640, page not scrolled (same `scrollY` before and after), notice inside, on top, clear of the toolbar: bar at y=-464 (box top 82), y=814 (box bottom 632), y=-100, y=-500, y=12 (under the toolbar, box top 82), and in view (beside the bar). Also with the heading band (drops at y=10, 40, 70), previews 480 and 320 px wide, an empty document, and bars of included blocks that share one line (paragraphs 28 and 7: notice at the bar of that drop).

C8 proven (captured; attaching them is the PR's part): `verifier/evidence/` before (27cd6f6) and after (6dc4eba), cream and dark, listed in `before-after.md`. They use the preview's cream and dark themes in the embedded Studio, not `STUDIO_DROP_FILES_MODE`; the CI artifact holds the cream real window only.

C9 proven: note `before first push at 6dc4eba: just check: pass` (not run again); `gh pr checks 897` at 6dc4eba: `checks`, `static`, `static-unit`, `static-windows`, `static-windows-unit`, `security`, `embed`, `viewer-graph`, `equality (1-4)`, `visual` to `visual-4`, `report` pass, the heavy jobs skipped there; heavy run 52504138340: `integration (1)`, `(2)`, `(3)` success. No long gate in the project (`handoff CR-743`: none in chantier.yaml). At 12:04 local `stress (2)` and some acceptance jobs of that run were still running or queued; no claim of the specification rests on them.

## Look (each image opened once)

- `before-cream.png`, `before-dark.png`: refused drop, no notice on screen. No username or home path.
- `after-cream.png`, `after-dark.png`: notice readable, in each theme's colours (the same as `.sphinx-preview-move-status`). No username or home path.
- `after-narrow-480.png`, `after-narrow-320.png`: notice inside the preview. No username or home path.
- `after-cream-real-window-ci.png`: CI runner window; title, breadcrumbs (repository-relative fixture path) and status bar show no username or home path.

## For the description pass

- The PR body as written by the Driver says `**UNVERIFIED:** the notice in a real VS Code window.` and leaves "CI green" unchecked; both are now provable (C6, C9). Not judged in this pass.
- While it shows, the notice covers part of the block under the bar, as the refused-move reason does; it follows the specification's "with the look of" that reason.
