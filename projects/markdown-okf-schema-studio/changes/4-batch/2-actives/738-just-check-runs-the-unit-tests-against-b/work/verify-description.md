# CR-738 description check: VERIFIED

Head: d306f80f62f04ceeda2888fd366ec702f4665e53

Failed: none (D1 and D2 are fixed).
open: none
Posted body of PR #894, read with `gh pr view 894`: same text as `work/pr-body.md` (`diff`: only a last empty line),
`headRefOid` d306f80f. No test or build run. No image in the body.

## D1: fixed

`git diff --no-index work/scratch/pr-body.checked-1.md work/pr-body.md`: "and up to about 2 minutes seen on other Windows
machines" is gone. The posted Impacts keeps the measured figures only (6.9 s, 3.7 s, 3.2 s, 927 s).

## D2: fixed

The posted body has "## Autonomous decisions" before "## Blast radius", three bullets. Each matches its record:
the web host rebuilt only where it exists (`02-answers.md`), no staleness check (section 3 of the specification),
duplicate CI builds and `out/requirements-chunks` left out (`02-answers.md`). No decision invented or dropped.

## Other changed lines (same diff)

- "followed by 927 s ... measured before the commit": `verify.md` C8.
- New tests "shown at d306f80f": C4. "the last two pass in CI at d306f80f": C10.
- "Review: approved on the uncommitted change over c83b8613, committed as d306f80f": the CR's notes "r1 inspector approved
  at c83b8613" and "r1 approved at c83b8613, committed as d306f80f".

## Wording (does not change the verdict)

Wording: Autonomous decisions: "there is no staleness check, which could bring the fault back." -> "no staleness check was added, because a wrong one would bring the fault back."
