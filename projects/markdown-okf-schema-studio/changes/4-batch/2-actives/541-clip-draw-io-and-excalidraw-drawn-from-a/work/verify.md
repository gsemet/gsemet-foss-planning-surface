# Verification of CR-541

Head: 146e768040e1accf25f223c748bb8f94fdb82c15

Base: origin/main 7b3a39948fe9d2e5df7d4d83a010cdd2296401d0. PR #598 (draft, as expected). Short
second pass at the same head, on the posted PR description alone. Claim 7 is judged again, whole,
on the edited body. Claims 1 to 6 are carried from the first judgment at 146e768
(`work/verifier/verify-146e768-first.md`): no take, test or gate was run, no VS Code window opened.
`<worktree>` is the CR worktree, `<CR>` the CR folder, `V` is `<CR>/work/verifier`, `H` is 146e768,
`C` is `docs/demo-video/clips/drawio-excalidraw-files`.

Result: every claim passes.

Move since the first judgment: none. `git rev-parse HEAD` -> 146e7680...; `git ls-remote origin
refs/heads/main refs/pull/598/head` -> main 7b3a3994, PR head 146e7680...; `git status
--porcelain=v1 --untracked-files=all | wc -l` -> 0.

## 1. Same tree as the pre-squash head: pass @ 146e768

Carried from 146e768: same pushed head, no new commit.

- `git rev-parse '146e768^{tree}'` and `'4cd2203^{tree}'` ->
  b81326487beaaf181f88a59e648832d53fe8fadb both (run again in this pass, same output).
- `git diff-tree -r 4cd2203 146e768 | wc -l` -> 0.

## 2. One commit, no merge, pushed head and PR head: pass @ 146e768

Carried from 146e768: same pushed head, no new commit.

- `git rev-list --count origin/main..HEAD` -> 1; with `--merges` -> 0; `git cat-file -p HEAD` -> one
  parent, 7b3a3994; `git merge-base origin/main HEAD` -> 7b3a3994.
- `git ls-remote origin ...` -> main 7b3a3994; the branch and PR head 146e7680...
- `just check-no-merge-commits` -> "passed (1 commits since origin/main, no merge commit)".
- `git merge-base --is-ancestor <c> 146e768` for d972a0b9, 77a68d6d, 4cd2203f -> exit 1 each.

## 3. No LFS object of the rejected clip referenced: pass @ 146e768

Carried from 146e768: same pushed head, no new commit.

- `python -I V/scripts/sq-lfs.py V/logs/sq-rejected-oids.txt` (output `V/logs/sq-lfs.log`): "rejected
  oids of d972a0b9: 13; referenced by a pointer of the new tree: 0" (340 LFS pointers in H).
- `git grep -a -F -f V/logs/sq-rejected-oids.txt 146e768 | wc -l` -> 0; control on d972a0b9 -> 14.
- `git cat-file -p 146e768 | grep -c -F -f ...` -> 0; `git lfs ls-files -l 146e768` -> 340 entries, 0
  matching a rejected oid.

## 4. Commit message: pass @ 146e768

Carried from 146e768: same pushed head, no new commit.

- `git log -1 --format=%B HEAD` -> "docs: add the draw.io and Excalidraw files feature clip", a body
  on what readers of the two pages see, trailer `Assisted-by: Claude:Sonnet-5.5`.
- Line lengths 55, 0, 75, 76, 43, 0, 30; `grep -ciE 'co-authored-by|generated with|signed-off-by'`
  -> 0.

## 5. `just preflight` at this head: pass @ 146e768

Carried from 146e768: same pushed head, no new commit; judged from the log, gate not run.

- `head -n 2 <CR>/work/gates/preflight-146e7680.log` -> 146e768040e1accf25f223c748bb8f94fdb82c15;
  "direct run of 'just preflight' by the cr-driver, not 'chantier gate' (chantier.yaml names no long
  gate)". Tail: "security-scan: passed for commit 146e7680... (blocking findings 0, failures 0)",
  "ci-security: passed", visual, viewer-graph, integration, acceptance, report and gallery stages
  skipped on Windows, "head after the run: 146e7680...; tracked or untracked changes: 0", "exit 0
  after 422 s" (read again in this pass).
- `out/reports/check/unit.log` -> tests 5889, pass 5881, fail 0, skipped 8; `clip-kit-test.log` ->
  70, 70, 0 (first judgment).

## 6. CI at the PR's head: pass @ 146e768

Carried from 146e768: same pushed head, no new commit.

- `gh api ".../actions/runs?head_sha=146e7680..."` -> one run, 47136436131, success, attempt 1.
- `gh pr checks 598` (run again in this pass): `checks`, `static`, `static-windows`, `security`,
  `viewer-graph`, `visual-scope` pass; visual, visual-2, integration, acceptance, stress and others
  skipping: not run, not counted as green.

## 7. The posted PR body: pass @ 146e768 (judged again, whole)

Fetched: `gh pr view 598 --json body --jq .body > V/sq2-pr-body-posted.md`; `gh api .../pulls/598 -H
"Accept: application/vnd.github.html+json" --jq .body_html > V/sq2-pr-body.html`. PR OPEN, draft,
base main, headRefOid 146e7680..., updatedAt 2026-12-03T15:31:21Z; the body hashed the same
(cefdd406...) at the end of the pass.

The point that failed, now fixed:

- `diff V/sq-pr-body-posted.md V/sq2-pr-body-posted.md` -> one line, the Windows "Proof" cell: now
  "the take and its `check.json` at `146e768` (carried from `4cd2203`)". No other line changed.

Rendering and links:

- HTML: 9 h2, 2 tables, 1 img, 0 `<br>`; the 6 task-list inputs are all `checked=""`.
- `curl -sL <url> | sha256sum` for every URL of the body -> 200 each, all at 146e768. GIF
  a3f3f89e..., MP4 bf2f26d0..., WebM 309be596..., each equal to the LFS oid of `git cat-file -p
  146e768:<file>`; `clip.md` page 200, head blob present.
- The attached GIF (worktree file, sha256 a3f3f89e..., the same object): frame sheet
  `V/evidence/sq2-gif-sheet.png` opened; title bar "design-notes.md - workspace - Visual Studio
  Code", no user name, no home folder, no path.

Against the diff:

- `git diff --stat origin/main HEAD` -> 25 files: the clip folder, `docs/user/drawio.md` and
  `excalidraw.md`, `check.test.mjs`, `storyboard.test.mjs`, `test/site/siteClips.test.ts`. Changes,
  Impacts ("No visual change in the extension", with its reason) and Blast radius (grade 1) say this
  and no more. `git diff --name-only origin/main HEAD -- src sphinx CHANGELOG.md requirements
  package.json skills | wc -l` -> 0.
- The docs diff adds the GIF line under the "kept in its own file" example on both pages.
- Table times and captions, and Summary's 6.8 s and two directives: equal to `C/clip.md`.

Against the proofs, each with its SHA:

- "What the clip proves": `C/check.json` -> passed true, 20 checks all ok, "scenario verify passed"
  true, VS Code 1.147.0, extension 1.14.1, marketplace, win32; "705 ms" is in `C/clip.md`, "Review
  notes". The paragraph says the results are committed at 146e768, which is so.
- Second take, "(carried from `4cd2203`)": `V/evidence/r7-take-verify.json` -> passed true,
  redrawMs 767, both drawings "rendered", draw.io signature changed, Excalidraw's unchanged; run at
  4cd2203 on a copy identical to `C` (`V/verify-4cd2203-second.md`, claim 4).
- Host table: Windows proved, marked carried from 4cd2203 (tree identical, claim 1); macOS and Linux
  "not proved", the same in Known gaps.
- "The branch is one commit ... squashed into it without changing a file": claims 1 and 2.
- Test plan: tests pass at 146e768 (claim 5); their failure without the clip files marked carried
  from 4cd2203, where it was run (`verify-4cd2203-second.md`, claim 5: site tests fail 2 of 2,
  storyboard ERR_MODULE_NOT_FOUND, check test 7 of 8). Requirements: the test diff adds two
  `@tests_req SwRS-MDOKFSTUDIO-CORE-095#S1` lines, `requirements/` unchanged. Changelog: the one
  commit is `docs`. Local gates: counts equal claim 5. CI: claim 6.
- Review box, "carried from `4cd2203`": `chantier log CR-541` -> "r7 inspector approved at
  77a68d6...", "r7 approved at 77a68d6..., committed as 4cd2203..." (`help verifier-review-box`).
- Autonomous decisions: match `02-answers.md` A1, A2, A4, A6, the diff and the scrollbar tweak.
- No `issue:` line in the change folder, so no `Fixes #N`.
- `grep -noiE` for STALE, UNVERIFIED, CR ids, batch, role names, "rejected", "Generated with",
  "Co-Authored", "chantier", home paths, the user name -> no hit.
- Sections follow `.github/PULL_REQUEST_TEMPLATE.md` and
  `.agents/guidelines/pull-request.guidelines.md`.

## Claims of the 4cd2203 judgment

Tree identical (claim 1) and same base, so what depends only on the files holds. Commands and outputs
are in `V/verify-4cd2203-first.md` and `V/verify-4cd2203-second.md`.

| Claim at 4cd2203 | Status at 146e768 |
| --- | --- |
| 1. Clip against the approved trial (frame comparison, only the scrollbar strip and redraw jitter) | carried from 4cd2203: files only |
| 2. No scrollbar at Studio's right edge | carried from 4cd2203: files only |
| 3. No username or home folder | carried from 4cd2203: files only; the body's GIF opened again here |
| 4. A take of the committed clip folder (setup, take, render, check exit 0, 20 ok) | carried from 4cd2203: files only; no take run |
| 5. Tests | passes at this head in claim 5; fail-without-the-clip controls carried from 4cd2203: files only |
| 6. The other clip unchanged, main contained, commits | `git diff --name-only origin/main HEAD -- docs/demo-video/clips/diagram-files-mermaid-plantuml-vega` -> 0 lines (first judgment at 146e768); commits in claims 2 and 4 |
| 7. PR and description | judged again: claim 7 above |
| 8. Host matrix (Windows proved, macOS and Linux not) | carried from 4cd2203: files only |

## Not claimed

Motion, rhythm, reading time and the loop as watched were not judged. No VS Code window was opened,
no take, render, gate or test was run. No project file was changed; nothing was committed, pushed,
merged, posted or edited on the forge; no background task or process started. Written in this pass:
this file, `V/sq2-pr-body-posted.md`, `V/sq2-pr-body.html`, `V/evidence/sq2-gif-sheet.png`.

VERIFIED
