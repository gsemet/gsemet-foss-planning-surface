# CR-680 verification: VERIFIED

Head: 28e9ccbec5c730aff49abd9d834d987f547f8e70
open: none

Claims below are judged at 28e9ccb (`git rev-parse HEAD` gives the SHA above; `git status --short` is empty before and after the checks; merge base with origin/main is d24879a6, one commit on it). Paths are relative to the worktree; `<clips>` is `docs/demo-video/clips`.

## Claims

C1 VERIFIED (28e9ccb): picture-frame shows the whole picture, the frame drawn and saved, then the raw Markdown and the caption.
- Looked at `<clips>/comment-picture-frame/` contact sheet, first-last, poster, every file of `frames/`, and `ffmpeg -i <clip>.mp4|gif -vf "fps=2|1,scale=640:-1,tile=3x4"` sheets.
- Seen: dashboard on opaque white with a dark outline, four edges visible; frame dragged around the chart; message typed and saved, frame stays; last view zoomed on the raw text, `<target kind="image" image="1" src="dashboard.svg">` and `<frame x="213.99" y="234" width="487.99" height="351.99"/>` readable, the frame line outlined, caption "These numbers are pixels of the picture itself, from its top-left corner".

C2 VERIFIED (28e9ccb): the numbers fall on the framed area.
- `stage/dashboard.svg` is 960x600 (as the review notes of `clip.md` say); its chart box is x=224 y=244 w=468 h=332, so 224..692 by 244..576.
- The frame on screen is 214..702 by 234..586: the chart box with a 10 px margin. In `frames/saved.png` the picture is drawn at about 0.502 px per native px, which puts the frame where the highlight is.

C3 VERIFIED (28e9ccb): edge-grips goes from plain text to a comment to the same comment on another passage.
- Looked at contact sheet, first-last, poster, `frames/`, mp4 and gif sheets.
- Seen: `plain.png`, poster and first frame have no marker in the raw text and no highlight; then typed, saved (highlight and two markers), opened with grips; end moved ("one file per chapter and keeps the heading numbers"), start moved ("keeps the heading numbers"), the markers moving in the raw text each time.

C4 VERIFIED (28e9ccb): discussions-in-markdown tells the five beats in order, in 23.0 s.
- Looked at contact sheet, first-last, poster, `frames/`, mp4 and gif sheets; duration from `just clip discussions-in-markdown check` (C5).
- Seen: reader's comment saved; the agent's reply in the raw text; popover with 2 comments; reader's request; popover closed; the text says week 4 and the whole timeline is visible for several seconds with the thread still open; thread reopened, Resolve clicked, "Resolved" in Studio and `:thread resolved` in the raw text. No CFM page.
- Observed, already accepted in `02-answers.md`: the reopened popover covers part of the timeline at the end.

C5 VERIFIED (28e9ccb): the three checks pass and the committed `check.json` files are those of the committed outputs.
- `just clip comment-picture-frame check`, `just clip comment-edge-grips check`, `just clip discussions-in-markdown check`: every line ok, then "done"; durations 13.000, 15.533, 23.000 s; scenario verify passed true.
- `git status --short` afterwards: empty, so each rewritten `check.json` is identical to the committed one.
- `ffmpeg -i <kit render/master.mp4> -i <committed mp4> -lavfi ssim`: All:1.000000 for the three clips (same take).
- `git lfs` pointers: the sha256 of each committed png, gif, mp4 and webm equals its oid at HEAD.

C6 VERIFIED (28e9ccb): each caption matches its frames and none suggests a real model run.
- Captions: "Drag a frame on a picture to comment on that part", "Save: the frame stays, and the file holds the thread", "These numbers are pixels of the picture itself, from its top-left corner"; "Select a passage and comment it", "Open it and drag a grip to move where it ends", "...and where it starts: the markers move in the file"; "Comment on a passage: it is saved in the file", "An agent replies in the same Markdown file", "Answer: ask for a change and a picture", "The agent changes the file, and Studio shows it", "Resolve the thread: the file says so".
- `clip.md` of discussions: "The agent is scripted: the scenario writes the Markdown file on disk, as an external program would. No model runs. Its comment is labelled `Agent`."

C7 VERIFIED (28e9ccb): no username, home folder or person's name in the three folders.
- Images: every committed png of the three folders opened once (contact sheet, first-last, poster, all of `frames/`), plus mp4 and gif frame sheets. Window titles read "<file> - workspace - Visual Studio Code"; the only author labels are `Reviewer` and `Agent`; no path or name is readable.
- Text and binaries: a search (`grep -r -a -i`) for the login name, the maintainer's names, a Users folder path, AppData and the kit's scratch name over the three folders: no file (exit 1).

C8 VERIFIED (28e9ccb): the approval is recorded before the final takes.
- `02-answers.md`, "Storyboard approval": the three drafts are approved as they are.
- `chantier log CR-680`: "2026-12-25T09:17:46Z foreman take note=storyboards approved by the Chief of Staff", then "09:18:07Z driver round round=2 note=approved storyboards: real takes"; the dates shown in the committed takes are 09:24:36Z, 09:29:10Z and 09:30:41Z.

C9 VERIFIED (28e9ccb): the named test passes unchanged and the alt texts say what the clips show.
- `node --import <worktree>/scripts/register-myst-patches.mjs --test --test-name-pattern="shipped review comments page plays the comment clips" out/test/site/siteClips.test.js`: tests 1, pass 1, fail 0. Run alone, as the launch prompt asks: the CR changes the page this test covers. (A first run without that loader, which `scripts/node-test.mjs` passes, failed on a module import: my command, not the CR.)
- `test/site/siteClips.test.ts` is not in the diff.
- `git diff origin/main...HEAD -- docs/user/review-comments.md`: three alt texts rewritten, same image addresses, nothing else. Each one compared with its clip: discussions (comment, agent reply, request, changed sentence and timeline, resolve), edge grips (select, comment, save, end then start moved), picture frame (frame around the chart, saved, zoom on the frame line): they match.

C10 VERIFIED (28e9ccb): the diff stays in its scope.
- `git diff --name-status origin/main...HEAD`: 60 files, all under the three clip folders except `docs/user/review-comments.md`. The old stage files and unused frames are deleted; each file left in the three folders is added or changed by the diff.

C11 VERIFIED (28e9ccb): `just check` passed before the push and CI is green at the head.
- `gh pr checks 804` (head 28e9ccb): checks, static, static-unit, static-windows-unit, security, embed, equality 1-4, viewer-graph, visual-scope pass; the other jobs are skipping; none fails.
- `work/gates/check-rebased.log`, first line "check: format passed (0.4 s)", last "check: passed" (`unit` included). The log names no SHA; `chantier handoff CR-680` notes "before first push at a81cd9e: just check: pass", and `git rev-parse a81cd9e^{tree} 28e9ccb^{tree}` gives 705d3af9 twice (`git diff --stat a81cd9e 28e9ccb` is empty).
- No long gate is configured; none was run. No app window was opened.
