# CR-716 verification: VERIFIED

Head: 89db563276becc0bd3aa6603a9f1e4be43f070e8
- UNVERIFIED (C11): plugin promotion not dispatched (owner's word pending); CI `static` red for that; local `just preflight` not passed at this head
- UNVERIFIED (C11): `audit`, ubuntu `sphinx-check`, `requirements-report` and CI `requirements-lint` not run at this head
- UNVERIFIED (C12, C13, C14, C15, C16): publication has not happened
- open, outside C7 and C10: the PR's test plan says "no code change", the diff changes a test file (see "PR description")

## Claims

Narrow pass on C7 and C10, ordered by the Site Manager. Interdiff, `git diff --stat bf714a153 89db56327`: `release-notes.md | 4 ++--`, `1 file changed, 2 insertions(+), 2 deletions(-)`. The two hunks are lines 130 and 158. `gh pr view 926`: open, draft, mergeable, head 89db563. `git ls-remote`: branch at 89db563, `main` at e5a8b1106, no `v1.19.0`.

C1 VERIFIED, carried from 063eba6: the history below the version commit is unchanged.

C2 VERIFIED, carried from 063eba6: same range on `main`; the two changed lines name no Excalidraw or draw.io.

C3 VERIFIED, carried from bf714a1: the version commit was amended for the two lines (now fc4ec69fe); `git rev-parse fc4ec69fe^` is still e5a8b1106, the head of heavy run 53029106976.

C4 VERIFIED, carried from bf714a1: the interdiff touches no version file and no `CHANGELOG.md`; `git log --format=%B e5a8b1106..89db563276 | grep -c Signed-off-by`: 0.

C5 VERIFIED, carried from 063eba6: `CHANGELOG.md` not in the interdiff.

C6 VERIFIED, carried from 063eba6: `CHANGELOG.md` unchanged.

C7 VERIFIED (was failed), judged at 89db563.
- `release-notes-check`: job `static-windows` (164259720195) of CI run 53046927966, on the merge of 89db563 into e5a8b1106: `check: release-notes-check passed (1.4 s)`, job `success` (`verifier/static-windows-job-89db563.log`).
- Q1 yes: subtitle "A feature release: ...", 12 words. Q2 yes: title "1.19.0".
- Q3 yes: the two new lines are fix lines in a fix's tone.
- Q4 yes (was no): lines 130 and 158 read "Fixed: a chart can no longer make an exported page contact a remote server." and "Fixed: a double-click just after a save no longer opens a label field that never saves." All 69 lines of "All fixes" were read: each starts "Fixed:" and says what works now. `grep -nE "^- Fixed: .*\bcould\b"`: no line.
- Q5 yes, carried from bf714a1: no restore line, and no line added.
- Q6 yes, carried from bf714a1: the visible part is unchanged (nine `Changed:`, four `Known issue:` lines).
- Q7 yes: `python -I verifier/count.py release-notes.md` prints no offender; visible part (246 of 250 words) and the 5-row table carried from bf714a1, unchanged.
- Q8 yes: the two lines give the consequence, with no internal identifier and no banned construction.
- Q9 yes, carried from bf714a1: no image changed, none reopened.
- Q10 yes, carried from bf714a1. Q11 yes, carried from bf714a1: highlights unchanged.

C8 VERIFIED, carried from bf714a1: no figure and no visible line changed.

C9 VERIFIED, carried from bf714a1: no image in the interdiff.

C10 VERIFIED, judged at 89db563.
- `gh pr view 926 --json body` (`verifier/body-posted-89db563.md`). Against the body at bf714a1, `diff` shows only the two "Fixed:" lines and the head SHA in the image links.
- The one line the body adds to the thread, "A draft that the owner posts.", removed with its blank line (`verifier/body-nointro-89db563.md`), then `verifier/body-compare.py`: `release-notes.md equal`, `tweet.md equal`, image links at 89db563.
- The five image links: `200 image/png` each.

C11 UNVERIFIED, carried from bf714a1: by design before the promotion, not judged again.
- Seen in passing at 89db563, run 53046927966 (still running): `static` failed at `copilot-plugin-release-check`, "The release PR head 89db563... has not been accepted for copilot-plugin-v1.19.0" (`verifier/static-job-89db563.log`); `static-unit`, `static-windows`, `security`, `embed`, `equality (2)` and `(3)` succeeded; the other jobs that run on a pull request had not finished.

C12 UNVERIFIED, carried from bf714a1: no version push, no tag `v1.19.0`.
C13 UNVERIFIED, carried from bf714a1: no Release VSIX run.
C14 UNVERIFIED, carried from bf714a1: nothing published.
C15 UNVERIFIED, carried from bf714a1: Pages not deployed from the tag.
C16 UNVERIFIED, carried from bf714a1: no `04-report.md` or `retro.md` yet.

A1 VERIFIED, carried from bf714a1: the line is unchanged.

N1 VERIFIED, carried from bf714a1: the `Known issue:` lines are unchanged.

## PR description (outside C7 and C10, not judged in the verdict)

Read while matching the body. These two go beyond wording: a description check would refuse them, because the body differs from the diff. `git diff --stat e5a8b1106 89db563276` holds `test/integration/acceptanceRunner.ts | 31 +++++++++++++++++++++++++------` (commit 89db56327), and commit 79c61dbee moves the catalog's pin in `.github/plugin/marketplace.json`.

Wording: Test plan: "New or changed tests: none, no code change" -> "New or changed tests: none added; the acceptance runner now installs the VSIX without a shell (`test/integration/acceptanceRunner.ts`)"
Wording: Changes: "" -> "- The acceptance tests install the VSIX without a shell. - The Copilot plugin catalog points to the prebuilt canvas of 1.19.0."

## Earlier pass at bf714a1, kept as written (also in `verifier/verify-bf714a1.md`)

