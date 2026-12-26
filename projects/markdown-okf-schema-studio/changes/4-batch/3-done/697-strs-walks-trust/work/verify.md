# CR-697 verification: VERIFIED

Head: faf5868e3da9e5797f2c2cc1c8c64514db5ab5c2

Second pass at the same head, delta only: the PR body as posted on PR 835. C4, C6 and C14, which failed for what the body lacked, now pass. The two earlier wording lines are applied. Every figure and checked box in the posted body has a proof. Three wording lines are left (a proof with no SHA); they do not change the verdict.

open: none

## Method, second pass

- Head: `git -C <worktree> rev-parse HEAD` = faf5868e3da9e5797f2c2cc1c8c64514db5ab5c2, `status --short` empty. `gh pr view 835 --json headRefOid,updatedAt`: same SHA, body updated 2026-12-26T16:35:39Z. No commit since the first pass.
- Posted body against `work/pr-body.md`: `diff -w` shows one trailing blank line only.
- `gh pr checks 835`: every job that ran passes; the real VS Code jobs are skipped on a pull request.
- No test, gate or lint was run in this pass. Specification read with "Correction for the whole series" of `02-answers.md`: the walks run by `test:walks` in job `visual-3`.
- Figures: `verifier/evidence/pr-body-figures.txt` (`gh run view` of runs 51949917311, 51970492335 and 51963048467, job steps, test times).

## Claims

C1: VERIFIED, carried from faf5868: same head and base.
`python -I verifier/count_paths.py <worktree> f9f3f08b faf5868e` (`verifier/evidence/count-paths.txt`):
base: 184 paths, without Tested by 177, without Accepted by 150; trust 9 paths, 0 with tests_req outside test/integration/, 5 with accepts_req.
head: 184 paths, without Tested by 168, without Accepted by 146; trust 9 paths, 9 and 9.

C2: VERIFIED, carried from faf5868: same head.
`just requirements-chunks` (exit 0), then `npm run site`. `verifier/site_paths.py` on `out/site/requirements/trust`: "9 paths, 0 empty lists" over the seven pages (`verifier/evidence/built-site-paths.txt`, screenshot `site-trust-005-paths.png`).

C3: VERIFIED, carried from faf5868: same head.
`STUDIO_REQUIRE_CHROMIUM=1 npm run test:walks` on Windows: tests 9, pass 9, fail 0, skipped 0 (`verifier/evidence/walks-local.txt`). CI job visual-3, run 51970492335: the same (`walks-ci.txt`).

C4: VERIFIED at faf5868.
Walks: carried, one temporary break of `src/` per walk, each restored (`verifier/evidence/breaks.txt`, `verifier/breaks.sh`).
PR body: the Evidence table names, for each of the seven bench walks, the break and what failed. Each row matches my run: save refused under restricted reads / "waiting for the save to write the edited text"; document folder not allowed / "no allowed folder holds"; unresolved remote resource kept / two images loaded; nothing written to the clipboard / timeout on "Copied"; old render identity kept / "the page does not carry the identity of the new render"; toolbar label naming Sphinx / the label reported; host request to 127.0.0.1 / "the host process opened a connection". The body does not name the sanitizer-keeps-scripts example, which does not fail its walk.

C5: VERIFIED, carried from faf5868: same head.
The bench checks "serves a file only from a folder the session allows" and "gives an untrusted workspace restricted reads" pass locally and in visual-3; both fail under my resource-root break (C4).

C6: VERIFIED at faf5868 (PR body); the run is carried from 73c9c54: of what the job runs, only a marker comment differs.
Run 51963048467 (workflow_dispatch, success), job `acceptance (trust-security)`: the log installs the VSIX and passes installed-offline, installed-visible-texts and installed-icon (`verifier/evidence/acceptance-heavy.txt`).
PR body: gives the run's link, job 95 s, test step 62 s, window 29 s, limits kept at 5 and 3 minutes. Checked: job 95 s and step `just ci-acceptance` 62 s (`gh api .../runs/51963048467/jobs`), "in 29 s" in the log, `timeout-minutes: 5` and `3` in `ci.yml` at the head. All integration, acceptance, perf and stress jobs of that run are success.

C7: VERIFIED, carried from 73c9c54: only a marker comment differs in the walk that shows the Extensions view.
`verifier/evidence/extensions-view-ci-73c9c54.png`: one installed entry with its icon, publisher masked, no user name, no home folder.

C8: VERIFIED, carried from faf5868 (bench) and 73c9c54 (installed window).
Bench walk "showing code, maths and diagrams opens no connection" passes and fails under a planted fetch; its recorder must report a deliberate connection (`trust.test.ts` 158-175). Installed window: "connections while the document was shown: []", and the walk requires the deliberate ones to be recorded.

C9: VERIFIED, carried from faf5868: same head.
Run 51970492335, `static` and `static-windows`: "Node.js 24.24.0: npm ci succeeded on the files git tracks", "VSIX read: ... (14548902 bytes)". Local run of `installAndPackage.test.js`: 2 pass, `git status` unchanged (`verifier/evidence/install-package.txt`).

C12: VERIFIED, carried from faf5868: same head.
`count_paths.py`: 25 live trust SwRS, 112 scenarios, 112 with a test marker. One marker corrected (`chartCsp.test.ts`, TRUST-006 S3 to S2); the posted body names it.

C13: VERIFIED, carried from faf5868: same head.
"before first push at faf5868: just check: pass"; `gates/check-pushed-r2.log` ends "check: passed"; no baseline file in the diff.

C14: VERIFIED at faf5868.
CI green at the head (Method). PR body table, checked against `gh run view` (base run 51949917311 at f9f3f08b, head run 51970492335): visual 413 to 353 s, visual-3 274 to 291 s, static 161 to 274 s, static-windows 338 to 363 s; limits 12, 12, 8 and 11 minutes as in `ci.yml`.
Walk times in the body match `walks-ci.txt`: 1.9, 0.2, 0.2, 1.7, 0.3, 0.2, 0.8 s, bench checks 0.2 and 0.4 s. Install and package test: 106.7 s in `static` (`tests-security.xml` of artifact `reports-static-attempt-1`), 203.1 s in `static-windows` (`check/security.log`). Installed window: 29 s (C6).

C15: VERIFIED, carried from faf5868: same head and base.
`git diff --name-only f9f3f08b faf5868e -- src test/site/requirementsSite`: 0 files; no `acceptance_exemption: true` in `requirements/tiers`.

C16: VERIFIED, carried from faf5868: same head.
The test prints 'product name "Markdown OKF-Schema Studio", icon images/logo.png, 256 by 256 pixels' and passes only if a copy without the icon and one with a 128 by 128 icon are refused.

## PR body as posted

- Renders: headings, tables and code blocks are well formed; the Mermaid diagram renders (`verifier/render_mermaid.js`, image `verifier/evidence/pr-body-diagram.png`). No image in the body.
- Diff: the Changes section matches the 30 files (`test:walks` in `ci-visual` part 3, the scope paths, the installed window, the install and package test, the marker, the documents). `src/` untouched.
- Boxes. Tests fail on the previous code: the seven breaks (C4). Requirements: DELIV-035, markers and `project.guidelines.md` in the diff. Changelog: no `src/` change. Local gates: Driver's note and log at faf5868. Review: note "r2 inspector approved at 73c9c547", then the move's head faf5868; the `+`/`-` lines of `scratch/inspector-diff-2.patch` (blank ones aside) equal those of `git diff f9f3f08b faf5868e`. CI green: `gh pr checks 835`.
- Autonomous decisions: both are in the Coder's record and in `test/walks/bench.ts` (save key read from `package.json`; Windows paths handled on the test side).
- Gaps: no claim is failed or unverified. The heavy run at the commit before the head is stated, and `git diff 73c9c547 faf5868e` supports the sentence about it. No `issue:` line.
- Earlier wording lines, both applied: "of what the real VS Code jobs run, ..." and "two to three minutes more on a developer machine" (my local run of the install test at this head: 166 s).

Wording: Evidence: "| CI job | Before | After | Limit |" -> "| CI job | Before (f9f3f08) | After (faf5868) | Limit |"
Wording: Evidence: "The real VS Code jobs passed in [a full run]" -> "The real VS Code jobs passed in [a full run at 73c9c54]"
Wording: Evidence: "product code, since reverted:" -> "product code, since reverted (checked at faf5868):"

## Images

Looked at in this pass: `verifier/evidence/pr-body-diagram.png` (new): no user name, no home folder. The others are unchanged since the first pass and passed then.
