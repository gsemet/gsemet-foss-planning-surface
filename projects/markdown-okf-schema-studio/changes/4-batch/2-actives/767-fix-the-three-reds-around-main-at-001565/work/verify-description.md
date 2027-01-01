# CR-767 description pass 2: VERIFIED

Head: 2b535795a588344595dff74c2e315463238c1be3
Judged: PR 940 body as posted (`gh pr view 940`, headRefOid 2b535795a), the failed items D1, D2 and the new CI run line only. Rest carried from 2b53579: same head, first description pass. No tests run, no CI re-run.
open: none

## D1: gap on the heavy run: closed (2b535795a)

The posted Test plan now states the run and its result, proven by the next section.

## D2: host-test statement without proof: closed (2b535795a)

`gh pr view 940`: the clause "the candidate fix does not pass the existing host tests" is gone. The bullet reads "...that the CI run took that path is not shown, and no fix is included."

## New line: "Full CI run 53187061928 at 2b53579 ... passed" (2b535795a)

`gh run view 53187061928 -R gsemet/markdown-okf-schema-studio --json headSha,event,status,jobs`:
- headSha 2b535795a588344595dff74c2e315463238c1be3, event workflow_dispatch, branch of this CR
- `acceptance (toolbar-navigation)`: completed, success
- `acceptance (theme-zoom)`: completed, success
- `static-windows-unit`: completed, success

At the time of reading the run was still in progress (visual, equality, `integration (2)`, `stress (1)`); no completed job had failed. The line claims only the three jobs, and "CI green" stays unchecked.
This also supplies the proof that `verify.md` Claim 5 lacked.
