# Verification of CR-541

Head: c2e6f23a0ae5f71d92a6b9dec0fe52de5881e35d

Base: origin/main a24b009b3cce1c4f30c613544c7628f4cca151df. PR #598 (draft). Commands ran from
the worktree (`<worktree>`) unless said. `<CR>` is the CR folder, `C` is
`docs/demo-video/clips/drawio-excalidraw-files`, `D` is `<CR>/work/clip/drawio-excalidraw-files`
(the approved draft). Every claim is judged at c2e6f23.

Result: two claims fail (1 and 7). The clip, its tests and its docs embed are proved.

## 1. Head and commits: FAILS (commit subject too long) @ c2e6f23

- `git rev-parse HEAD` -> c2e6f23a0ae5f71d92a6b9dec0fe52de5881e35d
- `git fetch origin main; git rev-parse origin/main` -> a24b009b3cce1c4f30c613544c7628f4cca151df;
  `git merge-base --is-ancestor origin/main HEAD` -> contains
- `git status --porcelain | wc -l` -> 0
- `git log --format='%h %s' origin/main..HEAD` ->
  `c2e6f23a test: check the draw.io and Excalidraw clip's storyboard, stage and docs pages`,
  `57a88c97 docs: add the draw.io and Excalidraw files feature clip`
- `just check-no-merge-commits` -> "passed (2 commits since origin/main, no merge commit)"
- LFS: `git cat-file -p HEAD:<f> | head -1` for each changed mp4/webm/gif/png -> 14 times
  "version https://git-lfs.github.com/spec/v1"; `git lfs fsck` -> "Git LFS fsck OK"
- Trailers and body: `git log --format='%b' origin/main..HEAD` -> `Assisted-by: Claude:Sonnet-5.5`
  twice, no Co-Authored-By; no body line over 79.
- FAIL: `git log --format='%s' origin/main..HEAD | while read s; do echo "${#s} | $s"; done` ->
  `78 | test: check the draw.io and Excalidraw clip's storyboard, stage and docs pages`,
  `55 | docs: add the draw.io and Excalidraw files feature clip`.
  `.agents/guidelines/git-commit-message.guidelines.md` line 20: "Keep it at most 71 characters."
  The specification (4.6) gives that exact 78-character subject "per the commit guideline"; the
  project rule wins, and the conflict was not reported.

## 2. Shipped storyboard, scenario and stage match the approved draft: pass @ c2e6f23

- `diff $D/clip.md $C/clip.md` -> the only changed on-screen table row is beat 3's Time cell
  ("3.83 s in take 4" -> "3.88 s in this take"); the other hunks are the alt text of
  `redrawn.png` and the rewritten Review notes. No text, time, zoom or mark changed.
- `diff $D/scenario.mjs $C/scenario.mjs` -> two comments, `readFileSync` and `read` replaced by
  literals STAGE, DRAWIO, EXCALIDRAW, CHANGED, and the unused constant `DOCUMENT_LINES` removed
  (`grep -n DOCUMENT_LINES $D/scenario.mjs` -> only its declaration, line 59). No action differs.
- `grep -nE '^(export )?const (AT|ZOOM_TARGET)' $C/scenario.mjs $D/scenario.mjs` -> both:
  `AT = { mark1: [0.3, 1.7], zoom: 1.7, mark2: [2.4, 3.3], write: 3.2, mark3: [4.4, 5.8],
  zoomOut: 6.0, end: 7.4 }`, `ZOOM_TARGET = 1.75`
- `diff -r $D/stage $C/stage && echo STAGE_SAME` -> STAGE_SAME

## 3. Committed outputs: pass @ c2e6f23

`stat`, `sha256sum`, `ffprobe -count_frames`, `git cat-file -p HEAD:<f> | grep oid`:

| File | Probe | Duration | Bytes | sha256 (equals the LFS oid) |
| --- | --- | --- | --- | --- |
| mp4 | h264 yuv420p 1280x720 24/1, 178 frames, one video stream | 7.416667 | 514636 | f6b464c2... |
| webm | vp9 1280x720 24/1, 178 frames, one video stream | 7.417 | 359766 | 9ae3a76a... |
| gif | 960x540, r_frame_rate 12/1, 89 frames | 7.41 | 1426162 | 4a257ee3... |

- GIF loop: bytes after `NETSCAPE2.0` -> `0301000000` (loop count 0).
- Budgets 10/3/3 MB: met.
- `C/check.json`: `passed: true`, 20 of 20 lines ok, `extensionSource` "marketplace",
  `extensionVersion` "1.14.1", `vscodeVersion` "1.147.0" pinned, device scale 1.75, win32.
- `grep -rniE '<user name>|C:[\\/]|/Users/|/home/' C/check.json C/clip.md C/scenario.mjs C/stage`
  -> 0 lines.

## 4. Frames and look: pass @ c2e6f23

ffmpeg frames from the committed MP4 and GIF, each opened
(`<CR>/work/verifier/evidence/mp4-*.png`, `committed-*.png`):

- 0.0 s both directives left, both drawings in Studio; 1.0 s mark 1 around both directive blocks;
  2.85 s zoomed, mark 2 around both drawings; 3.6 s old flow, caption 3 fading in; 4.0 s the
  Review step is there with no mark; 5.1 s mark 3 around the flow; 7.0 s whole window with Review.
- The sketch does not change. No pointer, tooltip, dirty tab, personal name, user name or path.
- New flow first at 3.875 s; mark 3 fades in from about 4.42 s.

## 5. The real flow, run once independently: pass @ c2e6f23

Copy of `C` in `<CR>/work/scratch/verify-take/drawio-excalidraw-files` (`diff -r` -> identical).

- `fnm exec -- node docs/demo-video/clip-kit/clip.mjs <copy> setup` -> "setup done: VS Code 1.147.0
  (pinned), extension 1.14.1 from marketplace, device scale 1.75", exit 0
- `... clip.mjs <copy> take` -> exit 0 at the first attempt, "filmed 7.45 s, 2 screencast frames"
  (logs `setup.log`, `take.log` in `work/scratch/verify-take/`, home paths replaced by `<home>`)
- `verify.json` (copy: `work/verifier/evidence/take-verify.json`): `passed: true`, redrawMs 682,
  mark1At 0.31, zoomAt 1.71, mark2At 2.41, writtenAt 3.21, redrawnAt 3.9, mark3At 4.41,
  readingMode "off", editor groups 579/581 of 1161 before and after, draw.io picture signature
  7540:1166866272 -> 10255:1128441921, Excalidraw signature 101964:1997131905 unchanged,
  unchanged files design-notes.md and diagrams/flow.excalidraw, changed diagrams/flow.drawio.
- Screencast frames (`take-frame1.jpg`, `take-frame2.jpg`): original flow, then Review flow.
- `git status --porcelain` empty before and after; HEAD unchanged. No process stopped.
- Note: this take overwrote the kit's scratch `<tmp>/okfclip/drawio-excalidraw-files`. Take again
  before any later `render` of the shipped clip.

## 6. Docs pages and tests: pass @ c2e6f23

- `git diff origin/main..HEAD -- docs/user` -> one GIF image line each in `drawio.md` and
  `excalidraw.md` (after the directive example of a file); no other text.
- `git diff --shortstat origin/main..HEAD` -> 26 files, 1535 insertions, 1 deletion; none under
  `src/`, `sphinx/`, `docs/releases-notes/`, and not `CHANGELOG.md` or README (count 0).
- `just clip-kit-test` -> tests 58, pass 58, fail 0
- `just compile` -> exit 0; `fnm exec -- node scripts/node-test.mjs unit
  out/test/site/siteClips.test.js` -> 25 of 25 pass, with "the shipped draw.io page plays..." and
  "the shipped Excalidraw page plays..."
- Fail without the shipped clip files (copy of HEAD in a temp folder, clip folder removed): the two
  site tests -> tests 2, pass 0, fail 2 ("AssertionError: the page holds the clip's video");
  `storyboard.test.mjs` -> ERR_MODULE_NOT_FOUND on `clips/drawio-excalidraw-files/scenario.mjs`;
  `check.test.mjs` -> tests 7, pass 6, fail 1 (same missing module).

## 7. PR #598 and its description

### Forge state and media: pass @ c2e6f23

- `gh pr view 598 --json ...` -> draft=true OPEN base=main
  head=c2e6f23a0ae5f71d92a6b9dec0fe52de5881e35d MERGEABLE,
  title "docs: add the draw.io and Excalidraw files feature clip"
- `curl -L` of the raw gif, mp4, webm at the head -> http 200; sha256 4a257ee3..., f6b464c2...,
  9ae3a76a..., equal to the committed files. `gh api` `body_html` renders the GIF `<img>`, 8
  headings and 2 tables.
- `gh pr checks 598` -> security, static, visual-scope, viewer-graph pass; static-windows pending.
  The CI box is unchecked; CI is not claimed.

### Facts stated in the body: true @ c2e6f23

- Formats and file list: claim 3 and the diff. No `src/`/`sphinx/` change, no CHANGELOG: claim 6.
- Tests fail without the clip files; two markers on SwRS-MDOKFSTUDIO-CORE-095: claim 6 and the diff.
- Requirements: `just requirements-lint` -> exit 0, "1250 requirements, 0 errors, 38 warnings",
  "0 indexes would change", "0 files would change"; `git status --porcelain` empty after.
- Gate (not run again): `head -1 <CR>/work/gates/preflight-c2e6f23a.log` ->
  c2e6f23a0ae5f71d92a6b9dec0fe52de5881e35d; "check: passed", "ci-static: passed",
  "security-scan: passed for commit c2e6f23... (blocking findings 0, failures 0)",
  "ci-security: passed", "exit 0 after 641 s". `grep` of `out/reports/check/unit.log` of that run
  -> tests 5887, pass 5879, fail 0, skipped 8; `clip-kit-test.log` -> 58 pass.
- Redraw 609 ms, 3.88 s against 4.4 s: `<CR>/evidence/take-notes.json` -> redrawMs 609,
  redrawnAt 3.82, mark3At 4.41, newFlowFirstFrameInFinalMp4Seconds 3.875.
- Review: `<CR>/STATUS.md` lines 27-29 -> "r5 approved at a24b009..., committed as c2e6f23a...".
- macOS and Linux stated as not proved.

### FAILS: no "Autonomous decisions" section @ c2e6f23

- `gh pr view 598 --json body` -> headings: Summary, Deliverables, Changes, Impacts, Blast radius,
  Test plan, What the clip proves, Known gaps; `test("Autonomous decisions")` -> false.
- `.agents/guidelines/pull-request.guidelines.md`, "PR body for an external reader": "A decision an
  agent took without the user is listed in the PR body under "Autonomous decisions"."
- Such decisions exist: `<CR>/02-answers.md`: "There was no grill with the owner for A1 to A6" (an
  agent's rulings), among them what the clip shows (A1), the Marketplace version path (A2), the GIF
  on the two docs pages (A4) and no requirements change (A6).

### FAILS: proofs of "What the clip proves" name no SHA @ c2e6f23

- Same body: the section's text and the host table's Proof cell ("the take, `check.json`") name no
  commit. `help verifier-description`: it fails when "a proof does not name its SHA: the head, or
  `carried from <sha7>` with its reason".

## What a fix needs

- Reword the `test:` commit to 71 characters or fewer (new head; the body's three raw links, the
  storyboard link and the SHAs follow it), and report the specification's conflict.
- Add "Autonomous decisions" to the body, name the SHA of the clip's proofs, and, if the long
  subject is kept instead, list it under Known gaps.

NOT VERIFIED
