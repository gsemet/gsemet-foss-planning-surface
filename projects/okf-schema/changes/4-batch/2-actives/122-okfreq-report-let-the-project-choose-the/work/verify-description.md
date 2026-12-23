# CR-122 description check (PR #99, posted at b897228), short pass

Result: NOT VERIFIED
Head: b89722857240cbc5447e2b3b7f9da33c593c3ba6
Failed, 1: checked box with a claim that has no recorded proof (`they fail on the previous code`).
Wording: 4 (section 4).

Judged: what changed since the last check, on the body as posted (`gh pr view 99 --repo gsemet/okf-schema --json body,title,headRefOid,statusCheckRollup`). The posted body equals `work/pr-body.md` and `scratch/pr-body.checked-2.md` (compared, line ends and outer blanks apart).

## 1. Checked box without proof: back (b897228)

Posted: `- [x] New or changed tests (they fail on the previous code)`.
No record of a run of the new tests on the previous code: `verify.md`, the gate logs, the coder and inspector notes and `evidence/` were searched; the only hit is the earlier removal of this claim.
The last check's posted body (`scratch/pr-view.json`, at 0b9e655) read `- [x] New or changed tests`. The body posted now has the claim again, and has lost that check's two other fixes (section 4, first two lines): `work/pr-body.md` did not carry them.

Fix: `- [x] New or changed tests`.

## 2. What the new round owes: holds (b897228)

| Text | Proof |
| --- | --- |
| Release paragraph, macOS allowed to fail, Linux and Windows blocking | `verify.md` D2, D4 |
| Release notes block equals the notes file, once | `verify.md` D3, D5; release guideline rule 4 |
| Known gaps: macOS `UNVERIFIED`, job cancelled, run failed | `verify.md` D2; `statusCheckRollup` now: preflight 3.12, 3.13 and Windows SUCCESS, macos CANCELLED |
| Changes: `ci.yml`, `CONTRIBUTING.md`, version, notes, spec rows | `git diff --stat 24c205b..b897228` |
| Human decisions: macOS never holds a release; one pull request | `02-answers.md`, both additions of 2026-12-23; spec addenda |
| Local gates at `b897228` | `gates/20261223-171130.log`: `result: pass at b897228...` |
| Review box | `chantier log CR-122`: inspector approved at `a4698a9`, `a055544`, `ec1c51c`; move to `b897228` approved |
| Verified at `b897228` | `verify.md` head block; `verdict VERIFIED` at b897228 in the log |

## 3. Images (b897228)

The five posted URLs answer 200 `image/png`. Each download has the SHA-256 of its file in `evidence/` (01 to 05), looked at in `verify.md` claim 11: unchanged, not opened again.

## 4. Wording

Wording: Description: "and shows the requirement it would have picked." -> "and shows the requirement it would have picked, or no example when none qualifies."
Wording: Test plan: "Review: approved at `a4698a9` (code), `a055544` (changelog)" -> "Review: approved at `a4698a9` (reviewed head of the code, its last fix committed as `a055544`), at `a055544` (changelog)"
Wording: Test plan: "(screenshots carried from `0b9e655`)" -> "(screenshots carried from `0b9e655`: no file they exercise changed since)", and "after at `b897228`" -> "after at `0b9e655`"
Wording: Test plan: "(feature claims carried from `0b9e655`)" -> "(feature claims carried from `0b9e655`: no code, test or `docs/source` file changed since)"
