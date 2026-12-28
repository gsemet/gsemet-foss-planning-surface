# CR-699 description pass (second, short)

Result: VERIFIED
Head: 7d614f28f2dac73a7294255316dbae0226cfd1ea
Failed: none
open: none
Wording: 4 entries below, none changes the verdict.

Judged: the body posted on https://github.com/gsemet/chantier/pull/761. Scope: the item the last pass failed (Human decisions) and the lines its 8 Wording entries changed. The rest is carried from the first description pass, judged at this same head.

## Claims (judged at 7d614f2)

Posted text and head:
- `gh pr view 761 --json headRefOid,isDraft,baseRefName`: `headRefOid` 7d614f28f2dac73a7294255316dbae0226cfd1ea, draft, base `main`. `git rev-parse HEAD` in the worktree: the same; `git status`: clean.
- `gh pr view 761 --json body -q .body` saved as `scratch/pr-body.posted.md`; `git diff --no-index --ignore-space-at-eol --ignore-blank-lines` against `work/pr-body.md`: no difference.
- `gh api .../pulls/761` (HTML accept): headings, lists, one `details` fold, the mermaid container and six checked task items render; no image, no username or home folder.

Human decisions (was failed): HOLDS. Posted: "No limit on the total wait." and "The rule is on trial: its effect on cost is measured in real use, along with any wait above 80 minutes, and the maintainer then decides whether to keep it." `02-answers.md` slices-choices (the owner, "Oui"): at the close the owner decides from the costs whether to keep the rule; slices-back: one real trial measured in cost; specification lines 15 to 17: the same.

The 8 Wording entries: all applied (`git diff --no-index scratch/pr-body.checked-1.md work/pr-body.md`: those lines and the Human decisions bullet, nothing else). Their facts:
- "capped at 2 hours", "A repeated clause": same facts as before, shortened.
- Known gaps, smaller than the simulated gain: specification lines 13 to 15 (the figure counts the waits on the long gate, which stay; how much smaller was not computed).
- Test plan, tests: `verifier/verify-142ffb2.md` C7: the phrase cases and the cards test fail on base, the gate-log test passes there.
- Local gates: `handoff` gate pass; `work/gates/20261228-164701.log`: `result: pass at 7d614f28f2dac73a7294255316dbae0226cfd1ea`, parts `over its budget`.
- Evidence: before at 142ffb2 = first push (`log CR-699`), C1 red test and C4 wait over 4 minutes in `verify-142ffb2.md`. Failing runs exit 3 and 7: `verify.md` C4, C5 at d6cdc0e. Passing runs, C6 worker, C10 hang: `verify.md`, carried from 142ffb2. `git diff 142ffb2 d6cdc0e -- .../worker-shell.md`: the loop's bound and a few sentences.
- Review and Verified: `log CR-699`: "r2 approved at 142ffb2, committed as d6cdc0e", `carry head=7d614f2 ... verdict_from=d6cdc0e`.
- CI green (line unchanged): `gh pr checks 761`: six `pass`.

## Wording

The three "carried from d6cdc0e" lines lost their reason when the previous pass's replacements were applied; that loss came from those replacements.

Wording: Test plan: "after at `7d614f2` (carried from `d6cdc0e`)" -> "after at `7d614f2` (carried from `d6cdc0e` over a clean rebase)"
Wording: Test plan: "(carried from `142ffb2`; since then the wait loop's bound and a few sentences of the page changed)" -> "(carried from `142ffb2`: the start form and the end line are unchanged; since then only the wait loop's bound and a few sentences of the page changed)"
Wording: Test plan: "Review: approved at `7d614f2` (carried from `d6cdc0e`)" -> "Review: approved at `7d614f2` (carried from `d6cdc0e` over a clean rebase)"
Wording: Test plan: "Verified at `7d614f2` (carried from `d6cdc0e`)" -> "Verified at `7d614f2` (carried from `d6cdc0e` over a clean rebase)"

## Verdict not recorded

`$CHANTIER verdict CR-699 VERIFIED` at 7d614f2, exit 2, exact text:

`error: CR-699: verdict VERIFIED needs C:/Users/gaeta/Projets/gsemet-foss-planning-surface/projects/chantier/changes/4-batch/2-actives/699-workers-wait-in-slices/work/verify.md with a line "Head: <full SHA>" for the head 7d614f2 it records: its Head: line names d6cdc0e`

`verify.md` is left as it was: this pass's brief says not to write it. The record still holds the earlier `NOT VERIFIED` at 7d614f2 (the description pass), which cancels the carried verdict until a `VERIFIED` is recorded.
