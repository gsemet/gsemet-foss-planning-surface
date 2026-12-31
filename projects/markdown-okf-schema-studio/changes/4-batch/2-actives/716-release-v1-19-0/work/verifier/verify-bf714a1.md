# CR-716 verification: NOT VERIFIED

Head: bf714a153c3d22613f9dd154e5ffedd2175a1cb7
- FAILED (C7): self-check question 4 is "no" for two "Fixed:" lines (two one-line wording fixes)
- UNVERIFIED (C11): plugin promotion not dispatched (owner's word pending); CI `static` and `checks` red for that only; local `just preflight` not passed at this head
- UNVERIFIED (C11): `audit`, ubuntu `sphinx-check`, `requirements-report` and CI `requirements-lint` not run at this head
- UNVERIFIED (C12, C13, C14, C15, C16): publication has not happened

## Claims

All judged at bf714a153c3d22613f9dd154e5ffedd2175a1cb7 unless a line says `carried from`. Previous proof: `verifier/verify-063eba6.md`. Interdiff: `git diff --stat 063eba6b8 bf714a153`: `release-notes.md`, `hidden-comments.png`, `test/integration/acceptanceRunner.ts` only. `git rev-parse bf714a153^{tree} 35f5a342a^{tree}`: both 32254df0e. `git ls-remote`: branch at bf714a153, `main` at e5a8b1106, no `v1.19.0`. `gh pr view 926`: open, draft, mergeable, head bf714a153.

C1 VERIFIED, carried from 063eba6: the history below the version commit is unchanged. `git log --merges v1.18.0..bf714a153 | wc -l`: 0.

C2 VERIFIED, carried from 063eba6: same range on `main`. New notes and thread: `grep -ciE "excalidraw|draw\.io|drawio"`: 0 and 0.

C3 VERIFIED. New version commit 03187f25a: `git rev-parse 03187f25a^` = e5a8b1106, the `headSha` of heavy run 53029106976 (job results carried from 063eba6).

C4 VERIFIED. `git log e5a8b1106..bf714a153`: 03187f25a `chore: version 1.19.0`, 2a95cfe78 `build:` pin, bf714a153 `test:`; `Signed-off-by` count: 0. Version files and `CHANGELOG.md` are not in the interdiff.

C5 VERIFIED, carried from 063eba6: `CHANGELOG.md` not in the interdiff.

C6 VERIFIED, carried from 063eba6: `CHANGELOG.md` unchanged; the one new commit is `test:`, which needs no line.

C7 FAILED. `release-notes-check` passes: `check: release-notes-check passed` in job `static-windows` of run 53044801711 (`verifier/evidence/ci-53044801711.txt`). Self-check:
- Q4 NO: `grep -nE "^- Fixed: .*\bcould\b" release-notes.md` gives lines 130 and 158, which state the old fault, not what works now. Both were there at 063eba6; the earlier pass missed them. Suggested text:
  - 130: "Fixed: a chart can no longer make an exported page contact a remote server."
  - 158: "Fixed: a double-click just after a save no longer opens a label field that never saves."
- Q4, the three earlier lines: fixed (now "Fixed:" lines in "All fixes").
- Q6 yes (was no): two new `Changed:` lines, copied local image and external link in edit mode.
- Q9 yes (was no): `hidden-comments.png` shows no toolbar.
- Q7 yes: `verifier/count.py` prints no offender; visible part without highlights 246 words of 250; performance table 5 rows.
- Q1, Q2 yes (read). Q3, Q5, Q8, Q10, Q11 yes, carried from 063eba6 for unchanged text; new lines read.

C8 VERIFIED (both earlier findings fixed). `grep` of the 1.19.0 CHANGELOG lines (`scratch/changelog-119.md`):
- "0.2 s, was 5.0 s or 10.8 s" matches CR-701.
- "3,000 ... (1,000 in Markdown, Haml, `HAML` heredocs; 20,000 in JSON)" matches CR-678.
- "19 ms to 11 ms" (CR-726), "7.9 s to 7 ms, 8,000 labels, step timed alone" (CR-686), "17 s to 2 ms" (CR-693) match.
- The four required lines are in the visible part; "Details" now says December 2026, not 1.19.0, and names runs and load. Table rows unchanged: carried from 063eba6.
- Remark: the 0.2 s line omits the size measured (100 KB).

C9 VERIFIED. `hidden-comments.png` opened: before with four chips, after with one, no toolbar, no user name or home folder; 1000 x 387. PNG sizes read: 900 to 1100 wide, 570 high at most. Other four images unchanged: carried from 063eba6. No clip or docs diagram in the folder.

C10 VERIFIED (content only; the description is not judged). `gh pr view 926 --json body` then `verifier/body-compare.py`: notes equal; thread equal once "A draft that the owner posts." is removed; image links at bf714a153.

C11 UNVERIFIED, by design before the promotion.
- CI run 53044801711 (`verifier/evidence/ci-53044801711.txt`): every job that ran succeeded but `static` and `checks`. `static` stops at `copilot-plugin-release-check`: "has not been accepted for copilot-plugin-v1.19.0". `checks` only aggregates: its one `failure` result is `static`. Heavy jobs skipped (pull request).
- The same log lists the guards passed: versions match the tag, build files, "immutable tag matches rebuilt tree", catalog references the tag.
- Earlier security finding (`test/integration/acceptanceRunner.ts`, `semgrep.js-shell-command`): resolved. CI `security`: passed, 0 blocking, merge of this head into e5a8b1106. Local `work/security-scan.log`: passed for 35f5a342a (same tree).
- Local `just preflight`: last run at 063eba6 (`work/preflight.log`, failed); not run at this head, and it cannot pass before the promotion. No gate pass is recorded (`chantier log CR-716`).
- Not run at this head: `audit`, ubuntu `sphinx-check`, `requirements-report` (after the stop in `static`), `requirements-lint` in CI. Indications only: `static` of the `main` run 53029106976 (runs `audit`) succeeded at e5a8b1106, and `package.json` and the lock differ from it only in the version; `static-windows` ran 304 Sphinx tests, passed; `work/check-fixes-2.log` (first line `check: format passed (0.3 s)`) ends `check: passed` with `requirements-lint`, but names no SHA.
- UNVERIFIED: promotion, not dispatched.

C12 UNVERIFIED: no version push, no tag `v1.19.0`. Remark: `scripts/version.py:129` tags the pushed `HEAD`, so the tag will sit on the last commit (today bf714a153), not on the version commit as C12 words it.
C13 UNVERIFIED: no Release VSIX run.
C14 UNVERIFIED: nothing published.
C15 UNVERIFIED: Pages not deployed from the tag.
C16 UNVERIFIED: no `04-report.md` or `retro.md` yet.

A1 VERIFIED (was failed). `release-notes.md` now has "Fixed: inserting a sample no longer takes the label of a block directly under a list, quote, table or footnote." The other lines of "Release notes to add" carried from 063eba6.

N1 VERIFIED. The #787 gap still holds: probe `verifier/n1/probe.ts` (built by `verifier/n1/build.mjs`) calls `planNewThread`: "percent line directly after the block => refused", "blank line between block and percent line => placed". Its `Known issue:` line is in the notes. "Known gaps" sections of the release's merged pull requests read with `verifier/gaps.py` and `gaps-user.py` (test and security bullets filtered out past 420 characters). Judgement, not proof: the narrower limits left out of the notes (skipped files of a partly refused drop, #897; further PlantUML element cases, #906; sample placement by a label line, #912) do not each need a line.

## Remarks (no claim fails on them)

- The new `acceptanceRunner.ts` code has had no real VS Code run in CI (no heavy run after 063eba6). The changed path is the Windows branch; on Linux, where CI's heavy jobs run, the call is the same as before (`git diff 063eba6b8 bf714a153 -- test/integration`).
- "223 changes since 1.18.0" is the count up to `main`; with the tag on the last commit the procedure's `vX.Y.Z^` formula gives 224 (the pin commit).
- "Smoother editing" now heads only `Changed:` and `Known issue:` lines.
