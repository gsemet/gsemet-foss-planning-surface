# Verification of CR-541

Head: 146e768040e1accf25f223c748bb8f94fdb82c15

Base: origin/main 7b3a39948fe9d2e5df7d4d83a010cdd2296401d0. PR #598 (draft, as expected). Move:
4cd2203f05f0fa7b77ffad121ca6c41fbcdfe661 (three commits) -> 146e768 (one commit), a squash on the
same base, no conflict. Previous judgment: `work/verifier/verify-4cd2203-second.md` (VERIFIED).
`<worktree>` is the CR worktree, `<CR>` the CR folder, `V` is `<CR>/work/verifier`, `H` is 146e768,
`C` is `docs/demo-video/clips/drawio-excalidraw-files`. `work/squash/proof.txt` was not used as
proof.

Result: claims 1 to 6 pass. Claim 7 (the posted PR body) fails on one proof cell: it names the new
head for a take that did not run there, with no carry mark. No file of the project is at fault.

## 1. Same tree: pass @ 146e768 (judged)

- `git rev-parse '146e768^{tree}'` -> b81326487beaaf181f88a59e648832d53fe8fadb;
  `git rev-parse '4cd2203^{tree}'` -> b81326487beaaf181f88a59e648832d53fe8fadb.
- `git diff-tree -r 4cd2203 146e768 | wc -l` -> 0.

## 2. One commit, no merge, pushed head and PR head: pass @ 146e768 (judged)

- `git rev-list --count origin/main..HEAD` -> 1; with `--merges` -> 0; `git cat-file -p HEAD` ->
  one parent, 7b3a3994; `git merge-base origin/main HEAD` -> 7b3a3994.
- `git ls-remote origin refs/heads/main refs/heads/chantier/batch-11/cr-541-... refs/pull/598/head`
  -> main 7b3a3994; branch 146e7680...; PR head 146e7680...
- `gh pr view 598 --json ...` -> OPEN, isDraft true, base main, headRefOid 146e7680...,
  MERGEABLE, CLEAN, mergedAt null, commits: that one only.
- `just check-no-merge-commits` -> "passed (1 commits since origin/main, no merge commit)".
- `git merge-base --is-ancestor <c> 146e768` for d972a0b9, 77a68d6d, 4cd2203f -> exit 1 each.
- `git status --porcelain=v1 --untracked-files=all | wc -l` -> 0.

## 3. No LFS object of the rejected clip referenced: pass @ 146e768 (judged)

Own script, `python -I V/scripts/sq-lfs.py V/logs/sq-rejected-oids.txt` (output `V/logs/sq-lfs.log`):

- Whole tree of H: 3571 blobs, 340 LFS pointers, 332 distinct oids; 13 added or changed against
  the parent.
- d972a0b9 added or changed 14 LFS pointer paths, all 14 differing from the final file (or the
  path gone): 13 distinct oids (`06-mark-3.png` and `redrawn.png` shared one).
- 77a68d6d added no LFS pointer; the 13 of 4cd2203f all equal the final files.
- "rejected oids of d972a0b9: 13; referenced by a pointer of the new tree: 0".
- `git grep -a -F -f V/logs/sq-rejected-oids.txt 146e768 | wc -l` -> 0 (any file content, not only
  pointers); control on d972a0b9 -> 14.
- `git cat-file -p 146e768 | grep -c -F -f ...` -> 0; `git lfs ls-files -l 146e768` -> 340 entries,
  0 matching a rejected oid.

## 4. Commit message: pass @ 146e768 (judged)

`.agents/guidelines/git-commit-message.guidelines.md` and `git-commit-allowed-scopes.md` read.

- `git log -1 --format=%B HEAD` -> "docs: add the draw.io and Excalidraw files feature clip", a body
  on what readers of the two pages see, trailer `Assisted-by: Claude:Sonnet-5.5`.
- Line lengths: 55, 0, 75, 76, 43, 0, 30 (subject at most 71, body at most 79).
- `grep -ciE 'co-authored-by|generated with|signed-off-by'` on the message -> 0.
- Type `docs`, no scope. The body names no file, function or test.

## 5. `just preflight` at this head: pass @ 146e768 (judged from the log, not run again)

- `<CR>/work/gates/preflight-146e7680.log`, line 1: 146e768040e1accf25f223c748bb8f94fdb82c15; line
  2: "direct run of 'just preflight' by the cr-driver, not 'chantier gate' (chantier.yaml names no
  long gate)".
- Ends: "check: passed", "ci-static: passed", "security-scan: passed for commit 146e7680...
  (blocking findings 0, failures 0)", "ci-security: passed", "head after the run: 146e7680...;
  tracked or untracked changes: 0", "exit 0 after 422 s". It says the visual, viewer-graph,
  integration, acceptance, report and gallery stages are skipped on Windows.
- Cross-check: `<worktree>/out/reports/` written 16:16 to 16:23 local, after the commit (16:15:12),
  log last written 16:23:03. `out/reports/check/unit.log` -> tests 5889, pass 5881, fail 0, skipped
  8; `clip-kit-test.log` -> 70, 70, 0.
- Those logs hold the change's tests as passed: the drawio-excalidraw storyboard and stage tests,
  the scenario checks test naming the clip, and "the shipped draw.io page plays ..." and "the
  shipped Excalidraw page plays the drawio and Excalidraw clip as video".

## 6. CI at the PR's head: pass @ 146e768 (judged)

- `gh api "repos/gsemet/markdown-okf-schema-studio/actions/runs?head_sha=146e7680..."` -> one run,
  47136436131, CI, pull_request, completed, success, attempt 1, 15:15:54Z to 15:27:06Z.
- `gh pr checks 598` and the commit's 19 check runs: `checks`, `static`, `static-windows`,
  `security`, `viewer-graph`, `visual-scope` success. The other 13 are skipped (visual, visual-2,
  integration, acceptance, stress and others): not run, not counted as green.

## 7. The posted PR body: FAIL @ 146e768 (judged)

Fetched with `gh pr view 598 --json body` -> `V/sq-pr-body-posted.md`; HTML ->
`V/sq-pr-body.html`.

### Failed point

- Host matrix, Windows row, "Proof" cell: "the take and `check.json` at `146e768`".
- No take ran at 146e768: since the squash no VS Code window was opened and no take or render was
  made (the order forbids it; `chantier log CR-541` after 15:14Z holds only the draft, squash,
  push, preflight and CI entries). `check.json` is in 146e768; the take is not of that head.
- `diff V/r7-pr-body-posted2.md V/sq-pr-body-posted.md` -> this cell read "the take and
  `check.json` at `4cd2203`" and its SHA was replaced with no `(carried from ...)`.
- Rule not met: the order's "those not run again are marked carried from 4cd2203"; chantier
  `help retake` (evidence whose SHA left the head's history reads `at <new head7> (carried from
  <sha7>)`). The body's own Test plan sentence tells the reader that carried checks are marked.
- Fix (body only, no file, no take): "the take and `check.json` at `146e768` (carried from
  `4cd2203`)". Not required, same fix for clarity: the paragraph above ("Proved by the take ...
  with its results committed at `146e768`") is true as written, but could carry the same mark.
  Then run the description pass again.

### The rest of claim 7: passes

- Links: every URL of the body is at 146e768 and answers 200. `curl -sL <url> | sha256sum`: GIF
  a3f3f89e..., MP4 bf2f26d0..., WebM 309be596..., each equal to the LFS oid of `git cat-file -p
  146e768:<file>`; `clip.md` 84d969f5... equal to the head blob.
- HTML: 9 h2, 1 img (the GIF raw URL at 146e768), 2 tables, 6 checkboxes all checked, no `<br>`.
- Test plan: tests "pass at 146e768" (claim 5), their failure without the clip files marked carried
  from 4cd2203; Requirements: `git diff origin/main HEAD` adds two `@tests_req
  SwRS-MDOKFSTUDIO-CORE-095#S1` markers; Changelog: one `docs` commit, `CHANGELOG.md` unchanged;
  Local gates: counts equal claim 5; Review marked carried: log "r7 inspector approved at
  77a68d6..." and "r7 approved at 77a68d6..., committed as 4cd2203..."; CI: claim 6.
- The second take is marked "(carried from `4cd2203`)". `C/check.json` -> passed true, 20 of 20
  checks ok, VS Code 1.147.0, extension 1.14.1, marketplace, win32; "705 ms" is in `C/clip.md`.
- `git diff --name-only origin/main HEAD -- src sphinx CHANGELOG.md requirements | wc -l` -> 0.
- Known gaps kept: macOS and Linux not proved; motion, rhythm and loop judged by watching. The
  `diff` above shows no change there, nor in Autonomous decisions.
- No internal reference: `grep -noE` for STALE, UNVERIFIED, CR ids, batch, role names, rejected,
  Generated with, Co-Authored, chantier, home paths, user name -> no hit.

## Claims of the previous verify.md (the 4cd2203 judgment)

The tree is identical (claim 1) and the base is the same, so what depends only on the files holds.

| Previous claim | Status at 146e768 |
| --- | --- |
| 1. Clip against the approved trial | carried from 4cd2203: depends on the files only |
| 2. No scrollbar at Studio's right edge | carried from 4cd2203: files only |
| 3. No username or home folder | carried from 4cd2203: files only; the body's image is the same GIF (hash above) and the new body has no home path |
| 4. A take of the committed clip folder | carried from 4cd2203: files only; no take run again, none allowed |
| 5. Tests | passing tests and preflight judged again (claim 5); the fail-without-the-clip controls carried from 4cd2203: files only |
| 6. CR-542's clip unchanged, main contained, commits | judged again: `git diff --name-only origin/main HEAD -- docs/demo-video/clips/diagram-files-mermaid-plantuml-vega` -> 0 lines; main 7b3a3994 is the parent; commits in claims 2 and 4 |
| 7. PR #598 and its description | judged again, whole: claim 7 above |
| 8. Host matrix (Windows proved, macOS and Linux not) | proof carried from 4cd2203: files only; how the body words it is the failed point of claim 7 |

## Not claimed

Motion, rhythm, reading time and the loop as watched were not judged. No VS Code window was opened,
no take, render, gate or test was run in this pass. No project file was changed; nothing was
committed, pushed, merged, posted or edited on the forge; no background task or process started.
Written in this pass: this file, `V/scripts/sq-lfs.py`, `V/logs/sq-lfs.log`,
`V/logs/sq-rejected-oids.txt`, `V/sq-pr-body-posted.md`, `V/sq-pr-body.html`.

NOT VERIFIED
