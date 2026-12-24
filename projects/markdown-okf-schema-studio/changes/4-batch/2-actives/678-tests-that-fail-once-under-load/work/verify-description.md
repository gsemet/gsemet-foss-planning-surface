# Description check CR-678, PR 801, short pass
VERIFIED
Head: 31f60ba6d8987a0b09bc86ddf00e479015ef2c43
open: none. F1, F2, F3 and the two wording lines of the first pass are fixed in the posted body.

Checked: the body as posted (`gh pr view 801`), same text as `work/pr-body.md` (`diff`, no difference). No code edited.
`git rev-parse HEAD` and the PR head are both 31f60ba; `git status --porcelain` is empty.
`diff work/scratch/pr-body.checked-1.md work/pr-body.md`: only the lines below changed. The rest is carried from
31f60ba: same head, same text as the first pass.

## Failed items of the first pass

F1, fixed. The abort requirement bullet is now under "Autonomous decisions" and gone from "Human decisions", which
keeps only the fixed-length decision (`02-answers.md`, answer 1, "Owner"; answer 2 is the Chief of Staff's).

F2, fixed. Posted: "at least 191 runs of the gesture and 5 of the failing test alone, under load; the whole test
file 6 times, one of them under load".
- `imgrepro-run2.log`: "191 runs done, failures=0", "load: 64 busy processes".
- `c7-load.log`: 5 runs of `tests 1`, pass 1.
- Whole file: `c7-load-b.log` 1 run (under load), `c7-external.log` 4 runs (other load only, `coder/r1.md`), and 1
  in the page suite (`coder/r1.md`; the failing test is in `gates/tests-unit-after-b.xml`). That is 6.

F3, fixed. Posted: "1,080 version checks on a busy machine". `gitleaks-a.log`: "asks 1080, failures 0".

## Wording lines of the first pass

- "CI green": now checked, "at `31f60ba`". `gh pr view 801 --json statusCheckRollup` at head 31f60ba: every check
  that ran is SUCCESS (static, static-unit, static-windows, static-windows-unit, security, visual-scope,
  viewer-graph, embed, visual 1 to 4, equality 1 to 4, report, checks); the others are SKIPPED.
- Deliverables, failure 10: "The runner no longer stops an overdue process id that now belongs to another parent"
  is posted (verify.md P6; the unreadable-parent case stays in "Known gaps").
