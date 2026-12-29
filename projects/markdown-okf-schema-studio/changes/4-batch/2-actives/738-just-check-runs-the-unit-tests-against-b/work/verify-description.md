# CR-738 description check: NOT VERIFIED

Head: d306f80f62f04ceeda2888fd366ec702f4665e53

Failed: D1, "up to about 2 minutes seen on other Windows machines" has no proof, and its source says other worktrees, not machines.
Failed: D2, decisions taken without the user are not listed under "Autonomous decisions" (project rule).
Posted body of PR #894, read with `gh pr view 894`: same text as `work/pr-body.md` (`diff`: only a last empty line).
No test or build run. No image in the body. Code claims of `verify.md` are not judged again.

## D1: the two-minute figure (Impacts)

Posted: "and up to about 2 minutes seen on other Windows machines."
`verify.md` C8, `evidence/` and `work/gates/` record no such figure (C8: 2.8 to 3.7 s per build, one machine).
The only source is section 5 of the specification: "15 to 50 s in seven worktrees of batch-16, 76 s and 113 s in two others
(Windows) | Times of the output files". "Two others" are worktrees. `git worktree list` shows the batch-16 worktrees as
folders of this one PC. The posted words "other Windows machines" are not supported.
Fix: "and up to about 2 minutes seen on other Windows machines" -> "" (empty removes). To keep a range instead, record its
proof in `evidence/` first and say "in other checkouts on the same machine, estimated from the output file times".

## D2: no "Autonomous decisions" section

`.agents/guidelines/pull-request.guidelines.md`: "A decision an agent took without the user is listed in the PR body under
"Autonomous decisions"." Recent PRs carry that section (869, 877, 890). `02-answers.md` records decisions the user did not
take (rebuild only an existing web host; duplicate CI builds and `out/requirements-chunks` left out), and section 3 of
the specification adds "no staleness check of our own". The body describes the first as behaviour and lists none.
Fix: add before "## Blast radius":

```markdown
## Autonomous decisions

- The web host is rebuilt only where one was already built. Elsewhere `just unit` builds nothing and its tests stay with CI.
- A web host already built is rebuilt on every run, changed or not: there is no staleness check, which could bring the fault back.
- The builds CI already runs twice are kept, and `out/requirements-chunks`, which unit tests read when present, is not rebuilt.
```

(Third line: `test/site/requirementsSite/chunks.test.ts` reads that folder and skips without it.)

## Checked and matching

- Title and Changes against `git diff origin/main...HEAD` (7 files, no `src/`): every change is mentioned, none is claimed and missing.
- Code block: the `unit` recipe of the justfile, exactly.
- Summary and table: `verify.md` C1, C3, C5, C7.
- 6.9 s, 3.7 s, 3.2 s, 927 s: `work/coder/times-with-host.txt`, `evidence/local-runs.md`, C8.
- CI adds nothing: C6; both `unit.log` of `work/scratch/artifacts-52480512815/` read again, no `bundle` script header.
- Known gaps: `work/check.log` (`release-tests` FAILED, stopped at 62%); CI `release-tests passed` in `static` and `static-windows`. The one UNVERIFIED claim is stated.
- New tests, three of four: C4. Requirements box: CI `check-markers` and `requirements-lint` passed; the lint runs the `--check` forms of the two `requirements-update` steps.
- Local gates: `work/check.log`; rerun alone: the note "before first push at d306f80f" in the CR's log.
- Review: note "r1 approved at c83b8613, committed as d306f80f". CI green: `gh pr checks 894`, no failure; run head is d306f80f.
- No `issue:` line in the intent; no internal reference in the body; the sections render.

## About the proof file (verify.md not edited, no effect on the body)

- C11 cites `work/gates/release-tests.txt` as the run of that step alone. The file is dated 08:56, before the 09:01 commit
  and the 09:17 `check.log`. The rerun after `check` has the Driver's note only; I found no log of it.
- C11 says "the 18 other steps": `check.log` has 18 steps in all, 17 passed.

## Wording (does not change the verdict)

Wording: Impacts: "before 927 s of `test:unit`; one Windows run" -> "followed by 927 s of `test:unit`; one Windows run, measured before the commit"
Wording: Test plan: "Review: committed as d306f80f" -> "Review: approved on the uncommitted change over c83b8613, committed as d306f80f"
Wording: Test plan: "the fourth keeps the no-web-host case unchanged)" -> "the fourth keeps the no-web-host case unchanged), shown at d306f80f"
Wording: Test plan: "`just requirements-lint`, `just check-markers`" -> "`just requirements-lint`, `just check-markers` (the last two pass in CI at d306f80f)"
