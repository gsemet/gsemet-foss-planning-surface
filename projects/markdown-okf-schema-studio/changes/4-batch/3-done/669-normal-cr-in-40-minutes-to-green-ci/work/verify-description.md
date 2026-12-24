# CR-669 description pass 2: VERIFIED

Head: cc2e3a2b43be19862d6c615d3474696340e3ee84

PR 790, the three failed items and the five Wording lines of pass 1 (NOT VERIFIED) only.
open: none

## Posted text (judged at cc2e3a2)

`gh pr view 790 --json body` saved as `work/scratch/pr-posted-2.md`. `diff -B` with `work/pr-body.md`: exit 0, none. `diff` with the text of pass 1 (`work/scratch/pr-body.checked-1.md`): only the lines below changed, plus one trailing blank line. `headRefOid` and `git rev-parse HEAD`: `cc2e3a2b...`; `git status --short` empty.

## Item 1: Known gaps and Local gates wording (judged at cc2e3a2)

Posted: "it failed under that load, on time limits and time budgets and on four comparisons of results. Three of those passed when run alone; the fourth (an example page of the specification) passes in CI at this commit." Local gates: "red under full CPU load, see Known gaps".

- `work/gates/check-head2.log`: release tests 1 failed of 946 (a `< 4` s budget); `unit` `fail 10`, `cancelled 4`: time-outs, three time budgets and four comparisons (`diagReq` at most 2 processes, `browserRenderWorker` same HTML, `commentThenEdit` CR-632, `cfmSpec.browser` Cream theme). The `16416 characters` assertion is a `todo` test, not a failure.
- `work/gates/unit-failed-alone.log`: the first three of the four show a pass mark. It also ends with a failure mark on the whole file `commentInContainerInChromium.test.js` after 325.8 s, each case listed before it passed; not one of the four comparisons, and the posted text claims nothing about it.
- Fourth: carried from cc2e3a2 (pass 1: `viewer-graph`, 57 pass); `gh pr view 790 --json statusCheckRollup` at the head: `viewer-graph` and `checks` SUCCESS, no failure.
- "`just ci-static` and `just ci-security` passed earlier at `10d6b62`": `work/gates/ci-static-10d6b623.log` ends `ci-static: passed`; `ci-security-10d6b623.log` ends `ci-security: passed`, scan "passed for commit 10d6b623...".

## Item 2: box unchecked and saying so (judged at cc2e3a2)

Posted: `- [ ] New or changed tests (they fail on the previous code): not run against the previous code`. No checked box without proof left there.

## Item 3: added autonomous decision (judged at cc2e3a2)

Posted under "Autonomous decisions": "Each attempt of a re-run workflow counts as one of the five timed runs." It matches decision 12 of the Griller's technical list in `03-change-spec.md` (read in pass 1).

## The five Wording lines (judged at cc2e3a2)

All five are applied, as the diff with the text of pass 1 shows: time limits sentence, "(carried to `cc2e3a2`: the measured files are unchanged)", Deliverables lead, "A run started while other branches were running", `10d6b62` in the Test plan.
