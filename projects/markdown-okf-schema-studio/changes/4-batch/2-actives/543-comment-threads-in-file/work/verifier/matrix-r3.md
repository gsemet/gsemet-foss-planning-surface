# CR-543 matrix probe, round 3: `markdownOkfSchemaStudio.preview.showComments`

Head: a00922bafa35b57c364ff6ef79c2e3c6f5cb85e2

Both claims judged at a00922bafa35b57c364ff6ef79c2e3c6f5cb85e2 (clean tree, not pushed; `npm run compile && npm run bundle` run at this head first).
This is the matrix probe only: no `verify.md`, no verdict, no gate, no before and after, no PR description check.

## Command (both cells, one run, exit 0)

From the worktree, with TEMP and TMP set to `<work folder>/scratch/tmp`:

```sh
node --import ./scripts/register-myst-patches.mjs <work folder>/scratch/matrix-r3-probe.cjs <worktree> <work folder>/scratch/matrix-r3-data
```

Full output: `<work folder>/verifier/matrix-r3-run.log`.

## What the probe is

- Real parts: the shipped `PreviewManager` (comments controller, source edits, page message dispatch, render), the memory host's document store, the built preview page and bundle in headless Chromium, wired both ways, driven by real mouse and keyboard.
- Setting values: the user value when set, else `contributes.configuration` default read from the worktree's shipped `package.json`.
- Documents: real files on disk made from shipped fixtures (`test/visual/fixtures` 45, 46, 31). The comments file of cell 2 is made with the shipped `serializeSidecar`.
- Substitutes: files, paths and render queues are the node services (the memory file system takes POSIX paths only); UI, Git and diagnostics ports are stubs; no VS Code.
- Messages of the refusal list are posted from the page through its `postMessage` bridge with the current document identity, since the page offers no control for them when the setting is off.

## Claim 1: shipped default (no setting): PASS

Markers and thread blocks hidden, threads highlighted, Comment button (and Ctrl+Alt+M) and Thread action offered, a comment written into the document buffer; the file on disk unchanged until an explicit save; no `.comments.json`.

SHA: a00922bafa35b57c364ff6ef79c2e3c6f5cb85e2. Output:

```text
shipped package.json: markdownOkfSchemaStudio.preview.showComments.default = true

== CELL 1: shipped default, no user setting ==
page on load: {"showAttr":"true","highlights":["lists every breaking change","tested on one region only","Step","Owner","Drain","on-call","Restart","on-call"],"badges":{"total":0,"visible":0},"orphans":["Orphaned comments both markers are missing Tom Becker: The sentence this was about is gone. (1 comment)"],"popover":{"total":0,"visible":0},"commentButton":{"total":0,"visible":0},"composeBox":{"total":0,"visible":0},"markers":{"total":6,"visible":0},"commentChips":{"total":0,"visible":0},"threadChips":{"total":0,"visible":0},"todoChips":{"total":0,"visible":0},"commentsToggle":{"total":1,"visible":0},"rawFormatVisible":false,"threadBodyVisible":false}
popover of t_visual01: {"buttons":["Resolve","Delete","Reply"],"text":"Marie Dubois 10/20/2026, 11:00:00 AM Add the migration step for the settings file. Resolve Delete Reply"}
mouse selection: "plain and easy to read"
Comment button visible: true
page sent: {"kind":"range","start":{"line":9,"endLine":9,"text":"The fourth paragraph has no review comment at all, so its text must stay plain and easy to read.","offset":73},"end":{"line":9,"endLine":9,"text":"The fourth paragraph has no review comment at all, so its text must stay plain and easy to read.","offset":95}}
host answered: {"kind":"create","ok":true}
buffer line: The fourth paragraph has no review comment at all, so its text must stay <!-- COMMENT:t_5396c0d5:start -->plain and easy to read<!-- COMMENT:t_5396c0d5:end -->.
buffer thread block: "<!-- COMMENT:t_5396c0d5:thread\n<comment id=\"c_1b606b8a\" name=\"Ada Probe\" date=\"2026-12-03T21:46:29.474Z\">\nMatrix probe: say it in one line.\n</comment>\n-->"
buffer minus the new markers and block equals the fixture (blank lines aside): true
buffer dirty: true; edits applied: 1
disk sha before 2f6d6193be6852f5 after 2f6d6193be6852f5; disk holds t_5396c0d5: false
folder before ["doc.md"] after ["doc.md"]
page after the create: {"showAttr":"true","highlights":["plain and easy to read","lists every breaking change","tested on one region only","Step","Owner","Drain","on-call","Restart","on-call"],"badges":{"total":0,"visible":0},"orphans":["Orphaned comments both markers are missing Tom Becker: The sentence this was about is gone. (1 comment)"],"popover":{"total":0,"visible":0},"commentButton":{"total":0,"visible":0},"composeBox":{"total":0,"visible":0},"markers":{"total":8,"visible":0},"commentChips":{"total":0,"visible":0},"threadChips":{"total":0,"visible":0},"todoChips":{"total":0,"visible":0},"commentsToggle":{"total":1,"visible":0},"rawFormatVisible":false,"threadBodyVisible":false}
after an explicit save: disk holds t_5396c0d5: true; folder ["doc.md"]
Ctrl+Alt+M on a selection: compose boxes visible 1
block editor palette and /thread: {"palette":{"visibleActions":24,"threadButtons":1,"threadVisibleEnabled":1},"slash":["thread"]}
host notices: [] errors: []

```

## Claim 2: configured false: PASS

No highlight, popover, Orphaned box or Comment button; Ctrl+Alt+M opens nothing; Thread button hidden (23 palette actions against 24) and `/thread` not offered; all create, reply, resolve, delete, previewThreadReply and previewThreadDelete messages refused with the specified text; ordinary and THREAD comment chips hidden (TODO chips stay); document buffer, document file and JSON file unchanged byte for byte.

The same files with no setting (`control` line) show highlights, chips and the Orphaned box, so the absences are not an empty page. The same open preview, popover open, loses them when the setting turns false.

SHA: a00922bafa35b57c364ff6ef79c2e3c6f5cb85e2. Output:

```text
== CELL 2: user setting false ==
control (same files, no setting): {"showAttr":"true","highlights":["retry budget","lists every breaking change","tested on one region only","Step","Owner","Drain","on-call","Restart","on-call"],"badges":{"total":0,"visible":0},"orphans":["Orphaned comments both markers are missing Tom Becker: The sentence this was about is gone. (1 comment) text that is nowhere Lin: From the comments file (1 comment)"],"popover":{"total":0,"visible":0},"commentButton":{"total":0,"visible":0},"composeBox":{"total":0,"visible":0},"markers":{"total":6,"visible":0},"commentChips":{"total":3,"visible":3},"threadChips":{"total":1,"visible":1},"todoChips":{"total":2,"visible":2},"commentsToggle":{"total":1,"visible":0},"rawFormatVisible":false,"threadBodyVisible":false}
same open preview after the setting turns false: {"showAttr":"false","highlights":[],"badges":{"total":0,"visible":0},"orphans":[],"popover":{"total":0,"visible":0},"commentButton":{"total":0,"visible":0},"composeBox":{"total":0,"visible":0},"markers":{"total":6,"visible":0},"commentChips":{"total":3,"visible":0},"threadChips":{"total":1,"visible":0},"todoChips":{"total":2,"visible":2},"commentsToggle":{"total":1,"visible":0},"rawFormatVisible":false,"threadBodyVisible":false}
live off, selection + Ctrl+Alt+M: Comment button visible 0, compose box visible 0
page loaded with false: {"showAttr":"false","highlights":[],"badges":{"total":0,"visible":0},"orphans":[],"popover":{"total":0,"visible":0},"commentButton":{"total":0,"visible":0},"composeBox":{"total":0,"visible":0},"markers":{"total":6,"visible":0},"commentChips":{"total":3,"visible":0},"threadChips":{"total":1,"visible":0},"todoChips":{"total":2,"visible":2},"commentsToggle":{"total":1,"visible":0},"rawFormatVisible":false,"threadBodyVisible":false}
previewComments messages posted to the page: 0
clicks on the commented passages: popovers 0
selection "cache is warmed": Comment button 0; after Ctrl+Alt+M compose box 0
previewCommentCreate {"selection":{"kind":"block","line":3,"endLine":3},"body":"Not written"} -> ok=false reason="Review comments are turned off (preview.showComments)."
previewCommentCreate {"selection":{"kind":"block","line":13,"endLine":13},"body":"Not written"} -> ok=false reason="Review comments are turned off (preview.showComments)."
previewCommentReply {"threadId":"t_visual01","body":"Not written"} -> ok=false reason="Review comments are turned off (preview.showComments)."
previewCommentReply {"threadId":"t_000000a1","body":"Not moved"} -> ok=false reason="Review comments are turned off (preview.showComments)."
previewCommentResolve {"threadId":"t_visual01","resolved":true} -> ok=false reason="Review comments are turned off (preview.showComments)."
previewCommentResolve {"threadId":"t_visual02","resolved":false} -> ok=false reason="Review comments are turned off (preview.showComments)."
previewCommentResolve {"threadId":"t_000000a1","resolved":true} -> ok=false reason="Review comments are turned off (preview.showComments)."
previewCommentDelete {"threadId":"t_visual01"} -> ok=false reason="Review comments are turned off (preview.showComments)."
previewCommentDelete {"threadId":"t_000000a1"} -> ok=false reason="Review comments are turned off (preview.showComments)."
previewCommentDelete {"threadId":"t_000000a2"} -> ok=false reason="Review comments are turned off (preview.showComments)."
previewThreadReply {"line":54,"endLine":60,"text":"Not written","editId":"probe-1"} -> ok=false reason="Review comments are turned off (preview.showComments)."
previewThreadDelete {"line":54,"endLine":60,"editId":"probe-2"} -> ok=false reason="Review comments are turned off (preview.showComments)."
buffer equals the written file: true; dirty: false; edits applied: 0
doc sha 87feb135d6dba2b1 -> 87feb135d6dba2b1; json sha 503c92d16211ecad -> 503c92d16211ecad; folder ["doc.comments.json","doc.md"] -> ["doc.comments.json","doc.md"]
block editor palette and /thread with false: {"palette":{"visibleActions":23,"threadButtons":1,"threadVisibleEnabled":0},"slash":["(no command)"]}
host notices: ["warning: The comment was not saved: Review comments are turned off (preview.showComments).","warning: The comment was not saved: Review comments are turned off (preview.showComments).","warning: The comment was not saved: Review comments are turned off (preview.showComments).","warning: The comment was not saved: Review comments are turned off (preview.showComments).","warning: The comment was not saved: Review comments are turned off (preview.showComments).","warning: The comment was not saved: Review comments are turned off (preview.showComments).","warning: The comment was not saved: Review comments are turned off (preview.showComments).","warning: The comment was not saved: Review comments are turned off (preview.showComments).","warning: The comment was not saved: Review comments are turned off (preview.showComments).","warning: The comment was not saved: Review comments are turned off (preview.showComments)."] errors: []

BOTH CELLS PASS
```

## Not run here: stays for CI (real VS Code)

Runs on a push to `main` or on `gh workflow run ci.yml --ref <branch> -f heavy=true`:

- `test/integration/commentWrite.test.ts`: select, Comment, dirty then saved, Undo, external rewrite, save and autosave conflicts.
- `test/integration/reviewComments.test.ts`: includes the shipped default as VS Code reports it and the setting-off refusals.
- `test/integration/inlineThread.test.ts` and `test/integration/commentAnchors.test.ts`.

So not proven here: VS Code's own reading of the contributed default and of a live settings change, its dirty marker, Undo and save, the `Ctrl+Alt+M` keybinding as VS Code routes it, and the webview's content security policy.
