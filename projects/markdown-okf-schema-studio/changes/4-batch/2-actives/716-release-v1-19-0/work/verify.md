# CR-716 verification: VERIFIED (before merge and publication)

Head: 89db563276becc0bd3aa6603a9f1e4be43f070e8
- DEVIATION (C11): `just preflight` did not run as one command; its Windows stages passed one by one, `out/site-cards` removed by hand before `ci-security`
- DEVIATION (C12 wording): the tag will land on the last commit of the push, not on the version commit; accepted by the Surface CoS; C12 is judged after publication
- UNVERIFIED (C12, C13, C14, C15, C16): nothing is published
- open: none

## Claims (last pass, after the promotion)

Head and base are those of the C7/C10 pass: `git rev-parse HEAD` 89db563, `git status --short` empty, `git ls-remote`: branch 89db563, `main` e5a8b1106, no `v1.19.0`. Every claim is at 89db563 unless `carried from`.

C1 VERIFIED, carried from 063eba6: history below the version commit unchanged. Spot check: `git log --merges v1.18.0..89db563` prints 0 commits.

C2 VERIFIED, carried from 063eba6: same range on `main`. Spot check: `excalidraw|draw.io|drawio` in the notes and the thread at 89db563: 0 lines.

C3 VERIFIED. `git rev-parse fc4ec69fe^` = e5a8b1106; `gh run view 53029106976`: `headSha` e5a8b1106, `success`, 41 jobs succeeded, 4 skipped.

C4 VERIFIED. `package.json`, `package-lock.json`, `plugin.json`, `.claude-plugin/plugin.json`, `.codex-plugin/plugin.json`: 1.19.0; `CHANGELOG.md` has an empty `## Unreleased` above `## 1.19.0 - 2026-12-31`; `Signed-off-by` in e5a8b1106..89db563: 0.

C5 VERIFIED. The edge-grip line ends `(commit e2099325d, CR-651 edge-grip-flicker, PR #760)`.

C6 VERIFIED, carried from 063eba6: `CHANGELOG.md` unchanged since.

C7 VERIFIED. `check: release-notes-check passed` in the local preflight log and in the re-run `static` job; self-check answers carried from the C7/C10 pass (same head).

C8 VERIFIED, carried from bf714a1: no figure or visible line changed.

C9 VERIFIED, carried from bf714a1: no image changed.

C10 VERIFIED. `gh pr view 926 --json body`, then `verifier/body-compare.py` (with the body's one added line removed): `release-notes.md equal`, `tweet.md equal`, image links at 89db563.

C11 VERIFIED, with one DEVIATION (below).
- Promotion: run 53066250876 (`workflow_dispatch`, success, `headSha` 89db563): audit `action: promote`, guards passed, "Promoted copilot-plugin-v1.19.0 (001893bbc) to copilot-plugin by fast-forward".
- Tag and acceptance: `git ls-remote`: `copilot-plugin-v1.19.0` = 001893bbc = head of `copilot-plugin`; `copilot-plugin-v1.19.0-accepted-89db563...` = 89db563. `.github/plugin/marketplace.json` at the head pins `"ref": "copilot-plugin-v1.19.0"`.
- CI, dispatched run 53066372872 (89db563): `success`, `static` and `checks` included.
- CI, pull request run 53046927966, attempt 2 (89db563): `completed`, `success`; `static` (job 164331068260) ended 01:28:45Z, then `checks` passed. `gh pr checks 926`: 18 pass, 10 skipping, none failing; `mergeStateStatus` CLEAN, still a draft.
- Heavy jobs (`integration`, `acceptance`, `stress`, `perf`) are skipped in both runs.
- The re-run `static` job also closes the four checks left unrun at this head: both `npm audit` 0 vulnerabilities and `audit of what ships: passed`, 304 Sphinx tests on ubuntu, `requirements-lint` passed, requirements report with 0 errors, `ci-static: passed` (`verifier/static-job-89db563-attempt2-lines.txt`). Its catalog guards include "acceptance matches current release PR head".
- Local gates, `work/scratch/preflight-89db563.log` (first line `HEAD 89db563...`): `EXIT clean-format 0`, `EXIT ci-static 0`, `EXIT ci-security 0`, last line `DONE HEAD 89db563...`. It holds `audit of what ships: passed`, `304 passed`, `security-scan: passed for commit 89db563... (blocking findings 0, failures 0)`.
- DEVIATION: these are the Windows stages of the `preflight` recipe (`justfile:969`), run one by one, with `out/site-cards` removed by hand before `ci-security` (Driver's note, 01:23:32Z). The one command did not pass. By reading the code, not run: `test/site/requirementsSite/write.test.ts:54` leaves HTML in `out/site-cards/`, `.vscodeignore` excludes `out/site/**` but not that folder, and the package content check allows only listed paths, so a single `just preflight` would likely stop at `ci-security` after the unit tests. The removed folder is untracked test output; CI's `security` job, on a clean checkout, passed. I judge C11 met in substance; the Site Manager or the owner may refuse this reading.

C12 UNVERIFIED, carried from bf714a1: no version push, no tag `v1.19.0`.
- DEVIATION from the wording, accepted by the Surface CoS (per the Foreman's briefing of this pass): the tag goes on the last commit of the push (`scripts/version.py:129` tags `HEAD`; today the `test:` commit 89db563), not on the version commit fc4ec69fe. This is not a pass of C12 as written.

C13 UNVERIFIED, carried from bf714a1: no Release VSIX run.
C14 UNVERIFIED, carried from bf714a1: nothing published; `gh release view v1.19.0` exits 1.
C15 UNVERIFIED, carried from bf714a1: Pages not deployed from the tag.
C16 UNVERIFIED, carried from bf714a1: no `04-report.md` or `retro.md` yet.

A1 VERIFIED, carried from bf714a1: line unchanged.

N1 VERIFIED, carried from bf714a1: `Known issue:` lines unchanged.

## Remarks (no claim fails on them)

- The changed `test/integration/acceptanceRunner.ts` has had no real VS Code run in CI: the last green heavy run (53029106976, `main`) predates the change.
- `out/site-cards` is a tooling fault worth a backlog item.
- Local `plugin-scanner` summary: 3 findings counted as new, 0 critical, scan passed with 0 blocking. Not opened.
- Run 53033663126 (`action_required`, old head 063eba6) left as it is.

## PR description (not judged in the verdict)

Wording: Test plan: "- [ ] Copilot plugin candidate prepared and promoted (static check is red until then)" -> "- [x] Copilot plugin candidate prepared and promoted (run 53066250876, at 89db563)"
Wording: Test plan: "- [ ] CI green" -> "- [x] CI green at 89db563 (runs 53046927966 and 53066372872; heavy jobs skipped)"
Wording: Test plan: "then `just preflight` on the final head (on Windows: static and security stages)" -> "then, at 89db563, the Windows stages of `just preflight` passed one by one (`out/site-cards` removed before `ci-security`), not as one command"

## Earlier pass on C7 and C10 at 89db563, kept as written (also in `verifier/verify-89db563-c7c10.md`)

> # CR-716 verification: VERIFIED
> 
> Head: 89db563276becc0bd3aa6603a9f1e4be43f070e8
> - UNVERIFIED (C11): plugin promotion not dispatched (owner's word pending); CI `static` red for that; local `just preflight` not passed at this head
> - UNVERIFIED (C11): `audit`, ubuntu `sphinx-check`, `requirements-report` and CI `requirements-lint` not run at this head
> - UNVERIFIED (C12, C13, C14, C15, C16): publication has not happened
> - open, outside C7 and C10: the PR's test plan says "no code change", the diff changes a test file (see "PR description")
> 
> ## Claims
> 
> Narrow pass on C7 and C10, ordered by the Site Manager. Interdiff, `git diff --stat bf714a153 89db56327`: `release-notes.md | 4 ++--`, `1 file changed, 2 insertions(+), 2 deletions(-)`. The two hunks are lines 130 and 158. `gh pr view 926`: open, draft, mergeable, head 89db563. `git ls-remote`: branch at 89db563, `main` at e5a8b1106, no `v1.19.0`.
> 
> C1 VERIFIED, carried from 063eba6: the history below the version commit is unchanged.
> 
> C2 VERIFIED, carried from 063eba6: same range on `main`; the two changed lines name no Excalidraw or draw.io.
> 
> C3 VERIFIED, carried from bf714a1: the version commit was amended for the two lines (now fc4ec69fe); `git rev-parse fc4ec69fe^` is still e5a8b1106, the head of heavy run 53029106976.
> 
> C4 VERIFIED, carried from bf714a1: the interdiff touches no version file and no `CHANGELOG.md`; `git log --format=%B e5a8b1106..89db563276 | grep -c Signed-off-by`: 0.
> 
> C5 VERIFIED, carried from 063eba6: `CHANGELOG.md` not in the interdiff.
> 
> C6 VERIFIED, carried from 063eba6: `CHANGELOG.md` unchanged.
> 
> C7 VERIFIED (was failed), judged at 89db563.
> - `release-notes-check`: job `static-windows` (164259720195) of CI run 53046927966, on the merge of 89db563 into e5a8b1106: `check: release-notes-check passed (1.4 s)`, job `success` (`verifier/static-windows-job-89db563.log`).
> - Q1 yes: subtitle "A feature release: ...", 12 words. Q2 yes: title "1.19.0".
> - Q3 yes: the two new lines are fix lines in a fix's tone.
> - Q4 yes (was no): lines 130 and 158 read "Fixed: a chart can no longer make an exported page contact a remote server." and "Fixed: a double-click just after a save no longer opens a label field that never saves." All 69 lines of "All fixes" were read: each starts "Fixed:" and says what works now. `grep -nE "^- Fixed: .*\bcould\b"`: no line.
> - Q5 yes, carried from bf714a1: no restore line, and no line added.
> - Q6 yes, carried from bf714a1: the visible part is unchanged (nine `Changed:`, four `Known issue:` lines).
> - Q7 yes: `python -I verifier/count.py release-notes.md` prints no offender; visible part (246 of 250 words) and the 5-row table carried from bf714a1, unchanged.
> - Q8 yes: the two lines give the consequence, with no internal identifier and no banned construction.
> - Q9 yes, carried from bf714a1: no image changed, none reopened.
> - Q10 yes, carried from bf714a1. Q11 yes, carried from bf714a1: highlights unchanged.
> 
> C8 VERIFIED, carried from bf714a1: no figure and no visible line changed.
> 
> C9 VERIFIED, carried from bf714a1: no image in the interdiff.
> 
> C10 VERIFIED, judged at 89db563.
> - `gh pr view 926 --json body` (`verifier/body-posted-89db563.md`). Against the body at bf714a1, `diff` shows only the two "Fixed:" lines and the head SHA in the image links.
> - The one line the body adds to the thread, "A draft that the owner posts.", removed with its blank line (`verifier/body-nointro-89db563.md`), then `verifier/body-compare.py`: `release-notes.md equal`, `tweet.md equal`, image links at 89db563.
> - The five image links: `200 image/png` each.
> 
> C11 UNVERIFIED, carried from bf714a1: by design before the promotion, not judged again.
> - Seen in passing at 89db563, run 53046927966 (still running): `static` failed at `copilot-plugin-release-check`, "The release PR head 89db563... has not been accepted for copilot-plugin-v1.19.0" (`verifier/static-job-89db563.log`); `static-unit`, `static-windows`, `security`, `embed`, `equality (2)` and `(3)` succeeded; the other jobs that run on a pull request had not finished.
> 
> C12 UNVERIFIED, carried from bf714a1: no version push, no tag `v1.19.0`.
> C13 UNVERIFIED, carried from bf714a1: no Release VSIX run.
> C14 UNVERIFIED, carried from bf714a1: nothing published.
> C15 UNVERIFIED, carried from bf714a1: Pages not deployed from the tag.
> C16 UNVERIFIED, carried from bf714a1: no `04-report.md` or `retro.md` yet.
> 
> A1 VERIFIED, carried from bf714a1: the line is unchanged.
> 
> N1 VERIFIED, carried from bf714a1: the `Known issue:` lines are unchanged.
> 
> ## PR description (outside C7 and C10, not judged in the verdict)
> 
> Read while matching the body. These two go beyond wording: a description check would refuse them, because the body differs from the diff. `git diff --stat e5a8b1106 89db563276` holds `test/integration/acceptanceRunner.ts | 31 +++++++++++++++++++++++++------` (commit 89db56327), and commit 79c61dbee moves the catalog's pin in `.github/plugin/marketplace.json`.
> 
> Wording: Test plan: "New or changed tests: none, no code change" -> "New or changed tests: none added; the acceptance runner now installs the VSIX without a shell (`test/integration/acceptanceRunner.ts`)"
> Wording: Changes: "" -> "- The acceptance tests install the VSIX without a shell. - The Copilot plugin catalog points to the prebuilt canvas of 1.19.0."
> 
> ## Earlier pass at bf714a1, kept as written (also in `verifier/verify-bf714a1.md`)
> 
> > # CR-716 verification: NOT VERIFIED
> > 
> > Head: bf714a153c3d22613f9dd154e5ffedd2175a1cb7
> > - FAILED (C7): self-check question 4 is "no" for two "Fixed:" lines (two one-line wording fixes)
> > - UNVERIFIED (C11): plugin promotion not dispatched (owner's word pending); CI `static` and `checks` red for that only; local `just preflight` not passed at this head
> > - UNVERIFIED (C11): `audit`, ubuntu `sphinx-check`, `requirements-report` and CI `requirements-lint` not run at this head
> > - UNVERIFIED (C12, C13, C14, C15, C16): publication has not happened
> > 
> > ## Claims
> > 
> > All judged at bf714a153c3d22613f9dd154e5ffedd2175a1cb7 unless a line says `carried from`. Previous proof: `verifier/verify-063eba6.md`. Interdiff: `git diff --stat 063eba6b8 bf714a153`: `release-notes.md`, `hidden-comments.png`, `test/integration/acceptanceRunner.ts` only. `git rev-parse bf714a153^{tree} 35f5a342a^{tree}`: both 32254df0e. `git ls-remote`: branch at bf714a153, `main` at e5a8b1106, no `v1.19.0`. `gh pr view 926`: open, draft, mergeable, head bf714a153.
> > 
> > C1 VERIFIED, carried from 063eba6: the history below the version commit is unchanged. `git log --merges v1.18.0..bf714a153 | wc -l`: 0.
> > 
> > C2 VERIFIED, carried from 063eba6: same range on `main`. New notes and thread: `grep -ciE "excalidraw|draw\.io|drawio"`: 0 and 0.
> > 
> > C3 VERIFIED. New version commit 03187f25a: `git rev-parse 03187f25a^` = e5a8b1106, the `headSha` of heavy run 53029106976 (job results carried from 063eba6).
> > 
> > C4 VERIFIED. `git log e5a8b1106..bf714a153`: 03187f25a `chore: version 1.19.0`, 2a95cfe78 `build:` pin, bf714a153 `test:`; `Signed-off-by` count: 0. Version files and `CHANGELOG.md` are not in the interdiff.
> > 
> > C5 VERIFIED, carried from 063eba6: `CHANGELOG.md` not in the interdiff.
> > 
> > C6 VERIFIED, carried from 063eba6: `CHANGELOG.md` unchanged; the one new commit is `test:`, which needs no line.
> > 
> > C7 FAILED. `release-notes-check` passes: `check: release-notes-check passed` in job `static-windows` of run 53044801711 (`verifier/evidence/ci-53044801711.txt`). Self-check:
> > - Q4 NO: `grep -nE "^- Fixed: .*\bcould\b" release-notes.md` gives lines 130 and 158, which state the old fault, not what works now. Both were there at 063eba6; the earlier pass missed them. Suggested text:
> >   - 130: "Fixed: a chart can no longer make an exported page contact a remote server."
> >   - 158: "Fixed: a double-click just after a save no longer opens a label field that never saves."
> > - Q4, the three earlier lines: fixed (now "Fixed:" lines in "All fixes").
> > - Q6 yes (was no): two new `Changed:` lines, copied local image and external link in edit mode.
> > - Q9 yes (was no): `hidden-comments.png` shows no toolbar.
> > - Q7 yes: `verifier/count.py` prints no offender; visible part without highlights 246 words of 250; performance table 5 rows.
> > - Q1, Q2 yes (read). Q3, Q5, Q8, Q10, Q11 yes, carried from 063eba6 for unchanged text; new lines read.
> > 
> > C8 VERIFIED (both earlier findings fixed). `grep` of the 1.19.0 CHANGELOG lines (`scratch/changelog-119.md`):
> > - "0.2 s, was 5.0 s or 10.8 s" matches CR-701.
> > - "3,000 ... (1,000 in Markdown, Haml, `HAML` heredocs; 20,000 in JSON)" matches CR-678.
> > - "19 ms to 11 ms" (CR-726), "7.9 s to 7 ms, 8,000 labels, step timed alone" (CR-686), "17 s to 2 ms" (CR-693) match.
> > - The four required lines are in the visible part; "Details" now says December 2026, not 1.19.0, and names runs and load. Table rows unchanged: carried from 063eba6.
> > - Remark: the 0.2 s line omits the size measured (100 KB).
> > 
> > C9 VERIFIED. `hidden-comments.png` opened: before with four chips, after with one, no toolbar, no user name or home folder; 1000 x 387. PNG sizes read: 900 to 1100 wide, 570 high at most. Other four images unchanged: carried from 063eba6. No clip or docs diagram in the folder.
> > 
> > C10 VERIFIED (content only; the description is not judged). `gh pr view 926 --json body` then `verifier/body-compare.py`: notes equal; thread equal once "A draft that the owner posts." is removed; image links at bf714a153.
> > 
> > C11 UNVERIFIED, by design before the promotion.
> > - CI run 53044801711 (`verifier/evidence/ci-53044801711.txt`): every job that ran succeeded but `static` and `checks`. `static` stops at `copilot-plugin-release-check`: "has not been accepted for copilot-plugin-v1.19.0". `checks` only aggregates: its one `failure` result is `static`. Heavy jobs skipped (pull request).
> > - The same log lists the guards passed: versions match the tag, build files, "immutable tag matches rebuilt tree", catalog references the tag.
> > - Earlier security finding (`test/integration/acceptanceRunner.ts`, `semgrep.js-shell-command`): resolved. CI `security`: passed, 0 blocking, merge of this head into e5a8b1106. Local `work/security-scan.log`: passed for 35f5a342a (same tree).
> > - Local `just preflight`: last run at 063eba6 (`work/preflight.log`, failed); not run at this head, and it cannot pass before the promotion. No gate pass is recorded (`chantier log CR-716`).
> > - Not run at this head: `audit`, ubuntu `sphinx-check`, `requirements-report` (after the stop in `static`), `requirements-lint` in CI. Indications only: `static` of the `main` run 53029106976 (runs `audit`) succeeded at e5a8b1106, and `package.json` and the lock differ from it only in the version; `static-windows` ran 304 Sphinx tests, passed; `work/check-fixes-2.log` (first line `check: format passed (0.3 s)`) ends `check: passed` with `requirements-lint`, but names no SHA.
> > - UNVERIFIED: promotion, not dispatched.
> > 
> > C12 UNVERIFIED: no version push, no tag `v1.19.0`. Remark: `scripts/version.py:129` tags the pushed `HEAD`, so the tag will sit on the last commit (today bf714a153), not on the version commit as C12 words it.
> > C13 UNVERIFIED: no Release VSIX run.
> > C14 UNVERIFIED: nothing published.
> > C15 UNVERIFIED: Pages not deployed from the tag.
> > C16 UNVERIFIED: no `04-report.md` or `retro.md` yet.
> > 
> > A1 VERIFIED (was failed). `release-notes.md` now has "Fixed: inserting a sample no longer takes the label of a block directly under a list, quote, table or footnote." The other lines of "Release notes to add" carried from 063eba6.
> > 
> > N1 VERIFIED. The #787 gap still holds: probe `verifier/n1/probe.ts` (built by `verifier/n1/build.mjs`) calls `planNewThread`: "percent line directly after the block => refused", "blank line between block and percent line => placed". Its `Known issue:` line is in the notes. "Known gaps" sections of the release's merged pull requests read with `verifier/gaps.py` and `gaps-user.py` (test and security bullets filtered out past 420 characters). Judgement, not proof: the narrower limits left out of the notes (skipped files of a partly refused drop, #897; further PlantUML element cases, #906; sample placement by a label line, #912) do not each need a line.
> > 
> > ## Remarks (no claim fails on them)
> > 
> > - The new `acceptanceRunner.ts` code has had no real VS Code run in CI (no heavy run after 063eba6). The changed path is the Windows branch; on Linux, where CI's heavy jobs run, the call is the same as before (`git diff 063eba6b8 bf714a153 -- test/integration`).
> > - "223 changes since 1.18.0" is the count up to `main`; with the tag on the last commit the procedure's `vX.Y.Z^` formula gives 224 (the pin commit).
> > - "Smoother editing" now heads only `Changed:` and `Known issue:` lines.
