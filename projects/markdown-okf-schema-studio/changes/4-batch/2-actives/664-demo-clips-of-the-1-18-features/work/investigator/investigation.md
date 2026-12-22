# CR-664 investigation
Smallest change: 3 folders under `docs/demo-video/clips/`, 3 spots in `docs/user/review-comments.md`, 1 test in `test/site/siteClips.test.ts`, delete `clips/comment-thread/`. No `src/`, clip kit, `docs/cfm/` or requirement change.
Questions for the user: none.
Risk R1: `just clip` cannot run a draft folder; call `clip.mjs` directly.
Risk R2: Thread in a code editor writes an empty message first; the message is typed before the save.
Risk R3: the CFM page shows "Ada"/"Bob" at its top; the last beat must never show that viewport.
Risk R4: popover, editor and drawing block each other in the code/picture clip; length split likely.
Risk R5: prerequisites not run: no `node_modules`, no VSIX, `doctor` not run; setup likely downloads VS Code and Remotion.

## Files and entry points
- Kit: `docs/demo-video/clip-kit/clip.mjs <folder> <doctor|setup|take|render|check|all> [--vsix <path>]`; `lib/{profile,take,storyboard,encode,check,platform}.mjs`. Rules: `docs/demo-video/guidelines/feature-clip-process.guidelines.md`.
- `scenario.mjs` exports: `stage` (required, `{clip-relative: workspace path}`), `open`, `settings`, `checks {editMode, paste}`, `setup`, `run`, `verify`. `check` needs `t.record("readingMode", mode)` (and `pasteWidgets` 0 if `paste`).
- `t` helpers: `page, frameOf, workspaceFile, moveTo, click, selectText, textEdges, rectOf, press(chord, badge), zoom, unzoom, pan, mark, keyFrame, record, sleep`. `selectText` needs each end inside one text node.
- `clip.md`: `## Clip` table, then per section Time, `Text N` rows end to end from 0 to Length, `Badge <id>` rows matching every `press`, at most one `Zoom` and one `Pan`, unique lowercase `keyFrame` names.
- Profile already sets light theme, autosave, `comments.authorName` "Reviewer" (`lib/profile.mjs` BASE_SETTINGS).
- Two-pane model: `clips/comment-thread-in-file/scenario.mjs` (split with Ctrl+\, "Reopen Editor With..." > Studio; raw text read from the left `.monaco-editor .view-lines`, visible lines only).
- One-pane model for the two other clips: `clips/comment-thread/scenario.mjs` (`workbench.editorAssociations`, edit mode turned off in `setup`). Copy from it before deleting it; its captions are stale.
- Site: `test/site/siteClips.test.ts`, "the shipped settings page plays the raw copy clip as video" (`renderMyst` + `clipVideos`, then `fs.existsSync` of webm, gif, poster). Add the CR's test beside it, `@tests_req SwRS-MDOKFSTUDIO-DELIV-020#S1`.
- Docs: `docs/user/review-comments.md`: GIF at line 48 (the only link to `clips/comment-thread/`); "Comment on a passage of code" (251); "A comment on text" (302); "Comment on frames of an image" (324).
- The kit unit tests import named clips only, none of the comment ones.

## Selectors (all inside the preview frame)
- Comment: `[data-okf-comment-create]`, `[data-okf-comment-compose]`, `[data-okf-comment-compose-input]`, `[data-okf-comment-compose-save]`; highlight `mark[data-okf-comment-thread]`; `[data-okf-comment-popover]`, `[data-okf-comment-reply-input]`, `[data-okf-comment-reply-send]`, `[data-okf-comment-resolve]`; badge `button[data-okf-comment-badge]`; outline `pre[data-okf-comment-thread]`.
- Edge grips: `[data-okf-comment-text-grip="start"|"end"]`, present only while the popover is open, the highlight is hovered or keyboard-focused. Drag: `rectOf(grip)`, `moveTo`, `page.mouse.down()`, slow `moveTo` to a character of the same block, `page.mouse.up()` (`moveTo` uses `page.mouse.move`). Code-passage grips are another attribute (`data-okf-comment-grip`).
- Edit mode and Thread: `[data-sphinx-preview-edit-toggle]`, click the `pre`, textarea opens, `[data-edit-action=thread]` (`test/page/commentThreadActionInChromium.test.ts`). `/thread` menu is `[data-slash-menu]`; prefer the button (a slash typed inside a fence was not checked).
- Picture frame: press on the `img`, move more than the drag threshold, release (`test/integration/realInput/imageFrames.ts`, fractions of the box, `steps: 6`); `[data-okf-comment-draft]`, then the compose input and save above; saved `[data-okf-comment-frame]`. A Markdown image with a text SVG in `stage/` works.

## Risks
### R1 Draft location
`just clip NAME` prefixes `docs/demo-video/clips/`. From the worktree root: `fnm exec -- node docs/demo-video/clip-kit/clip.mjs "<CR folder>/work/storyboards/<clip>" all --vsix out/reports/package/markdown-okf-schema-studio.vsix`.
- Outputs, `frames/` and `check.json` land in that folder (planning repo; png is LFS there, other types not checked). The key-moment pictures come from `render`, so a trial needs a parsable `clip.md`.
- Scratch is `<scratch>/<folder basename>`: draft and final share it when named alike.
- `stage` sources are `join(clipDir, from)`: relative only. For the CFM copy, `path.relative(import.meta.dirname, path.resolve("docs/cfm/0.1/index.md"))` should serve draft and final when run from the worktree root (not tried).

### R2 Thread from the code editor
For a top-level block, Thread writes markers plus a thread block holding one EMPTY message by the resolved author, caret on its text (SwRS-MDOKFSTUDIO-EDIT-092). The storyboard is: click the code block, Thread, type, leave the editor (click outside saves), outline and badge, click to open. Assert `name="Reviewer"` in `verify`: the author is resolved for the next page that loads, and the raw name is on screen while typing.

### R3 CFM last beat
`docs/cfm/0.1/index.md` has `name="Ada"`/`"Bob"` at lines 15-18 and from line 234 (Example 17). The name-free band holds "**A thread** has two parts" (line 216). Opening the page on camera shows the top: pre-open and scroll it off camera, then switch tab; whether a hidden Studio tab keeps its scroll is unverified. Look at every frame of the switch, and at the bottom edge (Example 17).

### R4 Flow and length
- No picture drag starts a comment while a thread popover is open, and no picture takes a frame while a block editor is open: close both before beat 2.
- Code + picture likely passes 12 s or wants two zooms: the spec's split rule. Discussions clip (type, reply, resolve, CFM) must stay within 30 s and give its reason above 12 s.
- Screencast is about 7 fps: grip drags show in steps unless slow.
- At half width the thread block wraps; `resolved` and the block must stay above the caption, and Monaco renders visible lines only.

### R5 Machine
`ffmpeg`/`ffprobe` 9.1 full build on PATH (encoders not listed), Node 24, `just`, `uv`, `fnm`. Worktree has no `node_modules` nor `out/reports/package`: run `just dev`, `just package`, then `doctor`. `%TEMP%\okfclip` holds only `diff-side-by-side`, so expect network downloads. Display not measured today; the committed `comment-thread-in-file/check.json` records 3440x1392 on Windows (needs 1920x1080 or more). The take needs an unlocked screen, no other app-window test, port 9344 (`CLIP_PORT`), and overwrites the clipboard.

## Evidence plan
Kind: documentation and media only.
- Before: the page shows `comment-thread.gif`. After: the three clips.
- Gate 1 (before any final take): per clip, draft `clip.md`, scenario, stage and one picture per key moment from a trial take, under `work/storyboards/<clip>/`; Chief of Staff approval recorded.
- Per clip: `check` passes, `check.json` committed; length, sizes, version filmed, `contact-sheet.png` in the PR; `first-last.png`, `poster.png`, `frames/` looked at for names and paths before push and on the pushed LFS files, with who and which commit; captions compared with frames.
- New site test fails on the base page and passes after; search finds no link to `clips/comment-thread/`; `just preflight` (Windows: static and security only, CI runs the rest).
- Cannot be shown: macOS/Linux takes; Copilot App canvas and Copilot Q&A (reported in the PR body, not filmed); pacing is a viewer's judgment.
