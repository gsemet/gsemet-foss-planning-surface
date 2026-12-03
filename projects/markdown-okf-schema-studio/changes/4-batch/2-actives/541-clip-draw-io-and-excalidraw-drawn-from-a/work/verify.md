# Verification of CR-541

Head: 4cd2203f05f0fa7b77ffad121ca6c41fbcdfe661

Base: origin/main 7b3a39948fe9d2e5df7d4d83a010cdd2296401d0. PR #598 (draft). Short second pass at
the same head, on the posted PR description alone. Claim 7 is judged again, whole, on the edited
body. Claims 1 to 6 and 8 are carried from the first judgment at 4cd2203
(`work/verifier/verify-4cd2203-first.md`): no take, test or gate was run again. `<worktree>` is the
CR worktree, `<CR>` the CR folder, `C` is `docs/demo-video/clips/drawio-excalidraw-files`, `T` is
the approved trial `<CR>/work/clip/rework/drawio-excalidraw-files`, `V` is `<CR>/work/verifier`.

Result: every claim passes.

## 1. The shipped clip against the approved trial: pass @ 4cd2203

Carried from 4cd2203: same pushed head, no new commit; no take, test or gate run again in this pass.

- `C/clip.md`: Length 6.8 s, 1280x720, 24 fps, captions word for word "Include **Excalidraw** and
  **draw.io** from external files" (0 to 2.8 s) and "Agent or human edit files, they are **rendered
  directly** in your Markdown" (2.8 to 6.8 s); zoom directives held to 6.8 s; mark 1 1.0-2.2 s; pan
  2.4-3.2 s; mark 2 4.1-6.0 s. `C/scenario.mjs`: `ZOOM_TARGET = 2`; font 14 (the kit's, unset).
- `diff T/scenario.mjs C/scenario.mjs` -> only the scrollbar tweak (a transparent `scrollbar-color`
  painted in `setup`, with a same-layout check, and checked again at the end).
  `diff -r T/stage C/stage` -> same.
- `ffprobe -count_frames` on C: mp4 `h264,1280,720,24/1,163` 6.792 s; webm `vp9,1280,720,24/1,163`
  6.792 s; gif `960,540,12/1,82` 6.83 s.
- Every frame of trial and head compared (`V/scripts/r7-cmp.py`, then `r7-blur.py`, 8x8 block mean,
  left of the scrollbar strip; output in `V/logs/r7-trial-vs-head.log`):
  - mp4: over 12 only on frames 96 and 97 (the redraw); the other 161 frames max 8.5.
  - webm: 96 and 97; and 14-15 on 1 to 4 blocks of frames 51, 142, 157, 161 (encoder noise).
  - gif: frame 48 (the redraw); frames 35, 36, 79, 80 differ in tint only (below).
- Redraw jitter: new flow first at frame 98 (4.083 s) in the head, frame 96 (4.000 s) in the trial;
  head frames 94-97 identical to each other (old flow).
- `r7-time.py` on the head mp4: camera moves frames 7-20 (zoom 0.29-0.83 s) and 59-76 (pan 2.46-3.17
  s), loop cross-fade from 157 (6.54 s); mark 1 full from frame 29, gone after 52; mark 2 full from
  102 to 140, gone by 144. No mark on the old flow (no orange pixel on frames 52-100; 94-97 equal
  frame 95, which has none).
- Opened: `V/evidence/r7-head-sheet.png` (28 head frames), `r7-mp4-a.png`, `r7-mp4-b.png` (trial |
  head | difference): same pictures but the strip; zoomed to the end.
- Observation, judged not a content change: in the GIF the caption pill (frames 35, 36) and the
  Sketch/Share overlap of the loop cross-fade (79, 80) differ slightly in shade
  (`r7-gif-flagged.png`, `r7-gif-crops.png`). MP4 and WebM match at those times, so it is the GIF's
  128-colour palette.

## 2. No scrollbar at Studio's right edge: pass @ 4cd2203

Carried from 4cd2203: same pushed head, no new commit; no take, test or gate run again in this pass.

- `r7-crop.py`: the right-edge strip of every mp4, webm and gif frame of the head, opened: no thumb,
  no arrows. Reference strips trial | head: `V/evidence/r7-mp4-right-ref.png`,
  `r7-webm-right-ref.png`, `r7-gif-right-ref.png` (a dark bar in the trial strips where Studio's edge
  is in view, none in the head's).
- `r7-arrow.py`, contrast inside the arrow boxes on whole-window frames: mp4 trial 71 and 64, head 4
  and 11; webm trial 63 and 56, head 7-8 and 8.
- Opened: `C/poster.png`, `contact-sheet.png`, `first-last.png`, the 7 `C/frames/*.png`
  (`V/evidence/r7-keyframes.png`): no scrollbar.

## 3. No username or home folder: pass @ 4cd2203

Carried from 4cd2203: same pushed head, no new commit; no take, test or gate run again in this pass.

- Pictures looked at (claims 1 and 2): the title bar reads "design-notes.md - workspace - Visual
  Studio Code"; no user name, no path.
- `grep -IniE` for the user's names, `C:\Users`, `/Users/`, `/home/`, `AppData` over the 25 changed
  files -> no hit; the same over the clip binaries -> no hit. `ffprobe` format tags: encoder and
  "Made with Remotion 4.0.539" only.
- Every picture kept in `V/evidence/` (r7-*) was opened: none shows either. Kept logs have home paths
  replaced by `<home>`.

## 4. A take of the committed clip folder from the head: pass @ 4cd2203

Carried from 4cd2203: same pushed head, no new commit; no take, test or gate run again in this pass.

- Not a separate detached worktree: the kit ran from the clean CR worktree at 4cd2203, on a copy of
  `C` in `<CR>/work/scratch/verify-take-r7/` (`diff -r` identical before the take),
  `CLIP_SCRATCH=<tmp>/okfclip-v541`, no `--vsix`. The round's take data was not touched.
- Before the take, a read-only process list: no Code.exe, node or ffmpeg running. After: none.
  No process stopped; no background task started.
- `node docs/demo-video/clip-kit/clip.mjs <copy> setup` -> exit 0, "setup done: VS Code 1.147.0
  (pinned), extension 1.14.1 from marketplace, device scale 1.75"; `take` -> exit 0 at the first
  attempt, "filmed 6.76 s, 2 screencast frames"; `render` -> exit 0, "storyboard ok: 6.8 s, playback
  rate 0.99"; `check` -> exit 0, 20 ok lines (loop seam 0.99101, playback 0.994). Logs in the same
  folder.
- `V/evidence/r7-take-verify.json`: `passed: true`, redrawMs 767, redrawnAt 4.08, mark1At 1.01, panAt
  2.41, writtenAt 3.31, mark2At 4.18, zoom scale 2, readingMode "off", groups 579 and 581 of 1161;
  draw.io picture signature changed, Excalidraw's unchanged.
- The tweak took effect: `scrollbarsBefore` html gutter 13, clientWidth 568, color
  "rgb(207, 197, 178) rgb(245, 241, 232)"; `scrollbarsHidden` same gutter and width, color
  "rgba(0, 0, 0, 0) rgb(245, 241, 232)". No scrollbar in the render.
- Render against the committed clip (`V/logs/r7-take-vs-committed-cmp.txt`): redraw time and GIF
  palette noise only.
- Observation, for a later retake (not a defect of the committed clip): in this take the new flow
  showed at frame 100 (4.167 s), not 98, so mark 2's faint fade-in began over the old flow for about
  two frames (`V/evidence/r7-redraw-committed-vs-take.png`), and the take and `check` still passed.
  `C/clip.md`, "Review notes", already says to look at frame 98 and take again.

## 5. Tests: pass @ 4cd2203

Carried from 4cd2203: same pushed head, no new commit; no take, test or gate run again in this pass.

- `just clip-kit-test` -> exit 0, tests 70, pass 70, fail 0 (`V/logs/r7-clip-kit-test.log`).
- `just compile` -> exit 0; `fnm exec -- node scripts/node-test.mjs unit
  out/test/site/siteClips.test.js` -> tests 27, pass 27, with the draw.io and Excalidraw page tests
  (`r7-siteclips.log`).
- Updated storyboard test on a `git archive HEAD` copy: `node --test
  --test-name-pattern="drawio-excalidraw" .../storyboard.test.mjs` -> 2 of 2 pass
  (`r7-storyboard-copy-head.log`); with `C/clip.md` replaced by `git show 77a68d6:C/clip.md` -> exit
  1, "the shipped drawio-excalidraw-files clip.md reads as the clip the owner reviews", `7.4 !== 6.8`
  (`r7-storyboard-old-clipmd.log`).
- On a copy with the clip folder removed: the two site tests (run on an ignored copy under `out/`,
  removed after) pass with the folder, then fail 2 of 2 without it, "the page holds the clip's video"
  (`r7-noclip-site-control.log`, `r7-noclip-site.log`); `storyboard.test.mjs` ->
  ERR_MODULE_NOT_FOUND on `scenario.mjs`; `check.test.mjs` -> tests 8, pass 7, fail 1
  (`r7-noclip-storyboard.log`, `r7-noclip-check.log`).
- `git status --porcelain | wc -l` -> 0 afterwards; HEAD unchanged.
- Gate, not run again: `head -1 <CR>/work/gates/preflight-4cd2203f.log` ->
  4cd2203f05f0fa7b77ffad121ca6c41fbcdfe661; line 2 "direct run of 'just preflight' by the cr-driver,
  not 'chantier gate' (chantier.yaml names no long gate)"; "check: passed", "ci-static: passed",
  "security-scan: passed for commit 4cd2203f... (blocking findings 0, failures 0)", "ci-security:
  passed", "head after the run: 4cd2203f...; tracked or untracked changes: 0", "exit 0 after 574 s".
  `out/reports/check/unit.log` -> tests 5889, pass 5881, fail 0, skipped 8; `clip-kit-test.log` ->
  70, 70, 0. `out/reports/check/requirements-lint.log` -> "0 files would change".
- `chantier log CR-541` shows no `chantier gate` pass: the driver's note "before push at 4cd2203:
  just preflight: pass" and the ship line "no long gate passed at 4cd2203".

## 6. CR-542's clip unchanged, main contained, commits: pass @ 4cd2203

Carried from 4cd2203: same pushed head, no new commit; no take, test or gate run again in this pass.

- `git diff --name-only origin/main HEAD -- docs/demo-video/clips/diagram-files-mermaid-plantuml-vega
  | wc -l` -> 0; `git rev-parse <both>:<that folder>` -> 01f0e72e2d1f01e5f4b67257b231af5add4e487a
  twice. The hunks of the three shared test files only add or extend this change's lines; CR-542's
  tests pass (claim 5).
- `git rev-parse HEAD` = `git ls-remote origin 'refs/heads/chantier/batch-11/cr-541*'` = 4cd2203f...;
  after `git fetch origin main`, `git merge-base --is-ancestor origin/main HEAD` -> contains
  7b3a3994.
- `just check-no-merge-commits` -> "passed (3 commits since origin/main, no merge commit)".
- `git log --format=%s origin/main..HEAD` lengths 50, 69, 55; each commit has `Assisted-by:
  Claude:Sonnet-5.5`; none has "Generated with Claude Code".

## 7. PR #598 and its description: pass @ 4cd2203 (judged again, whole)

Head and branch:

- `gh pr view 598 --json ...` -> OPEN, draft, base main, headRefOid 4cd2203f..., MERGEABLE, CLEAN,
  updatedAt 2026-12-03T13:49:39Z.
- `git rev-parse HEAD` = `git ls-remote origin 'refs/heads/chantier/batch-11/cr-541*'` ->
  4cd2203f...; after `git fetch origin main`, `merge-base --is-ancestor origin/main HEAD` ->
  contains-main (7b3a3994); `git status --porcelain | wc -l` -> 0.

The point that failed, now fixed:

- `gh pr view 598 --json body --jq .body > V/r7-pr-body-posted2.md`;
  `diff V/r7-pr-body-posted.md V/r7-pr-body-posted2.md` -> two lines changed, both in "What the clip
  proves": the paragraph now says "with its results committed at `4cd2203`" and adds the second take
  "at `4cd2203`"; the Windows Proof cell reads "the take and `check.json` at `4cd2203`".
- The added sentence, "A second, separate take ... also drew both files and drew the draw.io file
  again (767 ms after the write)": `V/evidence/r7-take-verify.json` -> passed true, setupDrawings
  drawio and excalidraw "rendered", drawioAfter differs from drawioBefore, excalidraw signature
  unchanged, redrawMs 767. The copy filmed was identical to `C` at 4cd2203 (claim 4).

Rendering:

- `gh api .../pulls/598 -H "Accept: application/vnd.github.full+json" --jq .body_html >
  V/r7-pr-body2.html` -> 9 h2, 1 img, 2 tables, 6 checkboxes all checked, no stray `<br>`.
- `curl -sL <raw url> | sha256sum` -> gif a3f3f89e..., mp4 bf2f26d0..., webm 309be596..., each equal
  to the LFS oid of `git cat-file -p HEAD:<file>`; the storyboard link -> 200. The GIF is the file
  looked at in claims 1 to 3 (no username or home folder).

Against the diff and the proofs:

- `git diff --name-status origin/main HEAD` -> the clip folder, `docs/user/drawio.md` and
  `excalidraw.md`, `check.test.mjs`, `storyboard.test.mjs`, `test/site/siteClips.test.ts`; nothing
  under `src/` or `sphinx/`. Changes, Impacts and Blast radius say this and no more. The GIF line in
  each docs page follows the "kept in its own file" example (Grep of the two pages).
- Table captions and times: equal to `C/clip.md` at the head.
- "What the clip proves": `C/check.json` -> passed true, 20 checks all ok, VS Code 1.147.0, extension
  1.14.1, marketplace, win32. Half widths, Cream and both drawings drawn are refusals of
  `C/scenario.mjs` (lines 677, 695, 704) with `verifyPassed` true; "705 ms" is in `C/clip.md`,
  "Review notes".
- Test plan, each box naming 4cd2203: tests fail without the clip files and counts (claim 5); gate
  `head -1 <CR>/work/gates/preflight-4cd2203f.log` -> 4cd2203f..., then "check: passed",
  "security-scan: passed ... (blocking findings 0, failures 0)", "exit 0 after 574 s"; commits are
  docs, test, docs (no feat or fix).
- Review box: `chantier log CR-541` -> "r7 inspector approved at 77a68d6...", "r7 approved at
  77a68d6..., committed as 4cd2203f..." (`help verifier-review-box`: the round's `committed as`).
- CI box: `gh pr checks 598` -> checks, static, static-windows, security, viewer-graph, visual-scope
  pass; visual, visual-2, integration, acceptance, stress skipping.
- Host matrix and Known gaps: Windows proved; macOS and Linux "not proved" in both places. No
  `UNVERIFIED` mark, no `before-after.md` pair, no failed claim left accepted.
- Autonomous decisions: each matches a ruling not made by the user (`02-answers.md` A1, A2, A4, A6)
  or the diff and claim 4 (scrollbar).
- `grep -noE` over the posted body for `STALE`, `UNVERIFIED`, CR ids, batch, role names, "rejected",
  "Generated with" -> no hit. No `issue:` line in the intent, so no `Fixes #N`.
- The sections follow `.github/PULL_REQUEST_TEMPLATE.md`, which ranks above chantier's template (no
  fold in it).

## 8. Host matrix: pass @ 4cd2203

Carried from 4cd2203: same pushed head, no new commit; no take, test or gate run again in this pass.

- Windows proved: claim 4 (own take) and `C/check.json` (`platform: win32`).
- macOS and Linux: not proved here; the posted body's host table says "not proved" for both and
  "Known gaps" says "macOS and Linux are not proved: the clip was filmed and checked on Windows only."

## Not claimed

Motion, rhythm, reading time and the loop as watched were not judged: still frames and measurements
only (first judgment). The loop's cross-fade shows two pictures over each other, as `C/clip.md` says
and as the approved trial did. Nothing was posted or edited on the forge; no commit, push or merge;
no background task or process started in this pass.

VERIFIED
