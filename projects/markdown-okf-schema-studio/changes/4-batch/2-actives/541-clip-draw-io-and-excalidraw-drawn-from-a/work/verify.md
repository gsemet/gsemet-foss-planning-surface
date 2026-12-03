# Verification of CR-541

Head: fea10a482f46d895c870955c84de86594ddb4c71

Base: origin/main a24b009b3cce1c4f30c613544c7628f4cca151df. PR #598 (draft). Commands ran from
the worktree (`<worktree>`) unless said. `<CR>` is the CR folder, `C` is
`docs/demo-video/clips/drawio-excalidraw-files`, `D` is `<CR>/work/clip/drawio-excalidraw-files`
(the approved draft). Second pass, after the move c2e6f23..fea10a4. The first judgment is kept in
`work/verifier/verify-c2e6f23.md`. Claims 1 and 7 are judged again at fea10a4; claims 2 to 6 are
carried. No new take and no preflight run.
Later passes: section 8, then section 9 (the description as reposted, current).

Result: the two claims that failed now pass, and the carried ones hold.

## 1. Head, move and commits: pass @ fea10a4

- `git rev-parse HEAD` -> fea10a482f46d895c870955c84de86594ddb4c71; `git status --porcelain | wc -l`
  -> 0; `git ls-remote origin 'refs/heads/chantier/batch-11/cr-541*'` -> fea10a48... (pushed head)
- Move: `git rev-parse c2e6f23^{tree} fea10a4^{tree}` -> 74f0bcb48a977cdfc86f5ae6e967cb5481152f08
  twice; `git diff --stat c2e6f23 fea10a4` -> empty; parent still 57a88c97.
- `diff <(git log -1 --format=%B c2e6f23) <(git log -1 --format=%B fea10a4)` -> only line 1:
  `< test: check the draw.io and Excalidraw clip's storyboard, stage and docs pages`,
  `> test: check the draw.io and Excalidraw clip, its stage and docs pages`
- Subject lengths (`git log --format=%s origin/main..HEAD`) -> 69 (test), 55 (docs): both within the
  71 of `git-commit-message.guidelines.md` rule 1. Body lines over 79 -> 0. Trailers:
  `Assisted-by: Claude:Sonnet-5.5` twice, no Co-Authored-By.
- `just check-no-merge-commits` -> "passed (2 commits since origin/main, no merge commit)"
- `git fetch origin main; git rev-parse origin/main` -> a24b009b...;
  `git merge-base --is-ancestor origin/main HEAD` -> contains
- The specification (4.6) still prescribes the 78-character subject: the project rule wins, and the
  departure is now reported (CR note of 2026-12-03, and the body's "Autonomous decisions").

## 2. Shipped storyboard, scenario and stage match the approved draft: pass @ c2e6f23
carried from c2e6f23: tree 74f0bcb4 is identical at fea10a4, so every file compared is the same; the CR drafts did not move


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
carried from c2e6f23: identical tree: same committed outputs and LFS oids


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
carried from c2e6f23: identical tree: same MP4 and GIF the frames came from


ffmpeg frames from the committed MP4 and GIF, each opened
(`<CR>/work/verifier/evidence/mp4-*.png`, `committed-*.png`):

- 0.0 s both directives left, both drawings in Studio; 1.0 s mark 1 around both directive blocks;
  2.85 s zoomed, mark 2 around both drawings; 3.6 s old flow, caption 3 fading in; 4.0 s the
  Review step is there with no mark; 5.1 s mark 3 around the flow; 7.0 s whole window with Review.
- The sketch does not change. No pointer, tooltip, dirty tab, personal name, user name or path.
- New flow first at 3.875 s; mark 3 fades in from about 4.42 s.

## 5. The real flow, run once independently: pass @ c2e6f23
carried from c2e6f23: identical tree: same clip folder, kit and Marketplace take; no new take asked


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
carried from c2e6f23: identical tree and same base a24b009: same docs, tests and their inputs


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

## 7. PR #598 and its description: pass @ fea10a4

### Forge state, rendering and media

- `gh pr view 598 --json ...` -> draft true, OPEN, base main, head fea10a48..., MERGEABLE, title
  "docs: add the draw.io and Excalidraw files feature clip"
- What changed in the body: GraphQL `userContentEdits` of PR 598, diff of the 08:17:21Z and
  08:29:36Z versions -> raw and storyboard links moved to fea10a4; the five checked Test plan lines
  renamed to fea10a4 with their carry; SHAs added in "What the clip proves" (paragraph and Windows
  Proof cell); one sentence on a second take; a new "Autonomous decisions" section. Nothing else.
- `gh api ... Accept: application/vnd.github.full+json --jq .body_html` -> 9 h2 headings (Summary,
  Deliverables, Changes, Impacts, Blast radius, Test plan, What the clip proves, Known gaps,
  Autonomous decisions), 1 img, 2 tables, 6 checkboxes of which 5 checked.
- `curl -L` of the gif, mp4, webm at fea10a4 -> http 200, sha256 equal to the LFS oids
  (4a257ee3..., f6b464c2..., 9ae3a76a...); the storyboard link -> http 200.
- `grep` of the body for CR ids, batch, role names, STALE, UNVERIFIED -> 0. Only difference with
  `<CR>/work/pr-body.md` is a trailing blank line.
- `gh pr checks 598` -> security and visual-scope pass; static, static-windows, viewer-graph
  pending. The "CI green" box is unchecked: CI is not claimed.

### "Autonomous decisions" (was missing): present and true

- One clip, both directives, draw.io flow and Excalidraw sketch, violet Review step, sketch
  unchanged: `diff C/stage/diagrams/flow.drawio C/stage/changed/flow.drawio` -> adds cell "Review"
  (fillColor #e5dbff, strokeColor #7048e8) between draft and publish; claim 5: Excalidraw signature
  and file unchanged. Agent ruling: `<CR>/02-answers.md` A1.
- Installed from the Marketplace: `git show HEAD:C/check.json` -> extensionSource "marketplace",
  extensionVersion "1.14.1" (A2).
- GIF on the two pages under the file example: `git diff origin/main..HEAD -- docs/user` -> one
  image line in each, right after the directive example of a file (A4).
- No requirement added or changed: `git diff --name-only origin/main..HEAD -- requirements src
  sphinx CHANGELOG.md docs/releases-notes skills README.md | wc -l` -> 0 (A6).
- The script writes out the demo texts for the test: `C/scenario.mjs` exports STAGE, DRAWIO,
  EXCALIDRAW, CHANGED as literals; `storyboard.test.mjs` compares each with its stage file.
- Test commit title shortened for the 71 characters: claim 1 (69; spec 4.6 planned 78).

### "What the clip proves" (proofs had no SHA): named, and true

- The section now names fea10a4 for the committed results, the second take (carried from c2e6f23,
  identical tree: claim 1) and the Windows Proof cell. macOS and Linux say "not proved".
- `git show HEAD:C/check.json` -> passed true, 20 checks all ok, verifyPassed true, VS Code
  "1.147.0". `git show HEAD:C/clip.md` -> groups 579 and 581 of 1161, new picture 0.61 s after the
  write (609 ms in `<CR>/evidence/take-notes.json`), "passed, all 20 lines ok".
- Second take, 682 ms: `<CR>/work/verifier/evidence/take-verify.json` -> passed true, redrawMs 682,
  drawio signature changed, excalidraw signature unchanged. It ran on a copy of C:
  `diff` of its stage and scenario.mjs with HEAD's -> STAGE_SAME, SCENARIO_SAME.

### Test plan boxes renamed to fea10a4: carry true

- "same files, only a commit title differs": claim 1 (same tree, message differs in its subject).
- Gate, not run again (identical tree): `head -1 <CR>/work/gates/preflight-c2e6f23a.log` ->
  c2e6f23a0ae5f71d92a6b9dec0fe52de5881e35d; "check: passed", "ci-static: passed",
  "security-scan: passed for commit c2e6f23... (blocking findings 0, failures 0)",
  "ci-security: passed", "exit 0 after 641 s". Unit counts 5879/8/0 and clip kit 58: read at
  c2e6f23, carried from c2e6f23: identical tree.
- Tests, Requirements, Changelog lines: carried from c2e6f23: identical tree (claim 6).
- Review box (`help verifier-review-box`): `chantier log CR-541` -> 08:05:28Z "r5 inspector approved
  at a24b009...", 08:17:11Z "r5 approved at a24b009..., committed as c2e6f23...", 08:29:35Z
  "move c2e6f23..fea10a4 (commit message only, tree 74f0bcb4 identical) inspector approved at
  a24b009 and preflight pass carry". The box names a24b009: proved.

### Rest of the body

- Summary, Deliverables table and alt text, Changes, Impacts, Blast radius, Known gaps: text
  unchanged between the two versions; carried from c2e6f23: identical tree (claims 2 to 6).

## 8. Closing pass on the posted description: pass @ fea10a4

The description alone, read from the forge. No take, no test or gate run.

- `git rev-parse HEAD` and `gh pr view 598 --json headRefOid` -> fea10a482f46d895c870955c84de86594ddb4c71;
  `git status --porcelain` empty; `git rev-parse origin/main` -> a24b009b..., equal to the merge base.
- `gh api graphql ... userContentEdits` -> lastEditedAt 2026-12-03T08:29:36Z, the version judged in
  claim 7; `diff <posted body> <CR>/work/pr-body.md` -> one trailing blank line only.
- `body_html` -> 9 h2, 1 img, 2 tables, 6 checkboxes, 5 checked; the unchecked one is "CI green".
- `curl -sL <raw url> | sha256sum` -> gif 4a257ee3..., mp4 f6b464c2..., webm 9ae3a76a..., equal to
  `git cat-file -p HEAD:<f>` oids (the GIF opened in claim 4 is the one shown); storyboard -> 200.
- `grep -niE 'CR-[0-9]|batch|driver|coder|inspector|verifier|foreman|chief|STALE|UNVERIFIED|<user>'`
  on the body -> no line.
- Requirements box, its command: carried from c2e6f23: identical tree.
  `work/verifier/verify-c2e6f23.md` -> `just requirements-lint` exit 0, "0 indexes would change",
  "0 files would change", status empty after; `work/coder/r5.md` -> `just requirements-update` ran,
  0 files updated.
- Review box: `chantier log CR-541` -> 08:05:28Z "r5 inspector approved at a24b009...": proved.
- Figures: `<CR>/evidence/take-notes.json` -> redrawMs 609, newFlowFirstFrameInFinalMp4Seconds 3.875,
  newFlowUnmarkedSeconds 0.525; beat times equal `git show HEAD:<C>/clip.md`.
- `gh pr checks 598` -> security and viewer-graph and visual-scope pass; static and static-windows
  pending. CI is not claimed by the body nor by this verdict.

## 9. Short pass on the reposted description: pass @ fea10a4

The description alone (posted 2026-12-03T08:59:25Z). Supersedes what sections 7 and 8 say about the
unchecked "CI green" box, the carried "Local gates" box and the pending checks. No test, build,
preflight or take run; nothing posted or edited on the forge.

- Head: `git rev-parse HEAD` and `gh pr view 598 --json headRefOid` ->
  fea10a482f46d895c870955c84de86594ddb4c71; `git status --porcelain | wc -l` -> 0;
  `git merge-base --is-ancestor origin/main HEAD` (origin/main a24b009b, just fetched) -> exit 0;
  PR OPEN, draft, base main, mergeStateStatus CLEAN.
- Posted text equals `work/pr-body.md`: `gh pr view 598 --json body --jq .body`, CR stripped from
  both, `diff` -> only `67a68`, one trailing blank line (5925 against 5924 bytes).
- Changes since the version of section 8: GraphQL `userContentEdits`, 08:29:36Z against 08:59:25Z
  -> only the "Local gates" line, the "CI green" line, and the removed "Generated with Claude Code"
  footer (removed on purpose, by instruction: not a finding). All other text is unchanged, so the
  judgments of sections 7 and 8 on it hold: carried from fea10a4: same head, same text.
- "Local gates" box, `just preflight` run at fea10a4: `head -1 work/gates/preflight-fea10a48.log` ->
  fea10a482f46d895c870955c84de86594ddb4c71; line 2 "direct run of 'just preflight' ..., not
  'chantier gate' (chantier.yaml names no long gate)"; "check: passed", "ci-static: passed",
  "security-scan: passed for commit fea10a48... (blocking findings 0, failures 0)",
  "ci-security: passed", "preflight: visual, viewer-graph, integration, acceptance, report and
  gallery stages skipped on Windows; CI runs them", "head after the run: fea10a48...; tracked or
  untracked changes: 0", "exit 0 after 849 s".
- Its counts, from the step logs that run left in the worktree: `out/reports/check/unit.log` ->
  tests 5887, pass 5879, fail 0, skipped 8; `out/reports/check/clip-kit-test.log` -> tests 58,
  pass 58, fail 0. The log's semgrep listing prints "14 blocking" for its WARNING rules; the scan's
  own verdict is "0 ERROR, 14 WARNING" and "blocking findings 0", as the box says.
- "CI green" box: `gh pr checks 598` -> static, static-windows, security, viewer-graph pass (also
  visual-scope and checks); visual, visual-2, integration, acceptance, stress, report, gallery
  skipping. `gh run view 47066946321 --json headSha,conclusion,attempt` -> headSha fea10a48...,
  success, attempt 1.
- Rendering: `body_html` -> 9 h2, 1 img, 2 tables, 6 checkboxes, 6 checked. `curl -sL` of the gif,
  mp4, webm and storyboard links at fea10a4 -> http 200; media sizes 1426162, 514636, 359766 bytes,
  equal to claim 3.
- PR rules: `grep -niE` for CR ids, batch, role names, STALE, UNVERIFIED, user name, local paths on
  the posted body -> no line. Sections follow `.github/PULL_REQUEST_TEMPLATE.md`; "Deliverables",
  "Impacts" (no visual change, with its reason) and "Autonomous decisions" are as
  `pull-request.guidelines.md` asks. Both changed boxes name fea10a4.

VERIFIED
