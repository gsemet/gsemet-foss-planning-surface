# Description pass, CR-560 PR 548

Head: a9707e089aebb17da71d50c9fc7efb3ca11cc634

Judged on the posted body alone: `gh pr view 548 --repo gsemet/chantier --json body,headRefOid` returned `headRefOid` a9707e089aebb17da71d50c9fc7efb3ca11cc634 (equals `git rev-parse HEAD` in the worktree). The body equals `work/pr-body.md` apart from line endings. Diff: `git diff --stat 23187bd..HEAD` = 9 files, 47 insertions, 7 deletions (config default, host row, heartbeat card, `stack.md`, three docs, two test files). Template audit: `skills/chantier/references/pr-template.md`; failing conditions: `help verifier-description`.

## Holds, judged at a9707e0

- Sections: Summary, Deliverables, Blast radius, Autonomous decisions, Known gaps visible in order; one `<details><summary>Details</summary>` block with a blank line after `</summary>` and before `</details>`, holding Changes, Human decisions, Impacts, Test plan, Internal references (last); nothing after `</details>`. No `issue:` line in the specification, so no Issues References section: correct.
- Deliverables: a before/after table (T3 Code 15m to 30m, Claude Code 55m and Copilot 4m unchanged) and the two added `help stack` lines, quoted. Both match the diff of `config/chantier.defaults.yml` and `topics/stack.md` (the quoted lines are byte-for-byte the two `+` lines). The table agrees with verify.md section 1.
- Changes matches the diff: config value plus comment, the five text files, `stack.md`, the two test files. "Six lines and no other quote" is verify.md section 5.
- Human decisions: Q2, Q3, Q4 of `02-answers.md`; nothing invented, no internal reference.
- Internal references: "CR-560 ..." appears only there. Elsewhere no CR, batch, round or order name. "Foreman" appears as the session the diff changes (its steering wake), defined on first use ("the session that steers a batch (the Foreman)"): a product term, allowed.
- Known gaps: one bullet for the one `**UNVERIFIED:**` claim (the forge's HTTP 422), one for the CLI gap left unfixed (the notes record the `msg` about filing it), one for the host row staying `untested`.
- Test plan boxes against the notes and `log CR-560`: tests fail on base and pass at head (verify.md section 6); `just check` 3577 passed, 39 skipped and the long gate pass at a9707e0 (notes: "before first push at a9707e0: just check: pass"; gate result=pass head=a9707e0); Review "approved at a9707e0 (carried from 30a84bc)" matches the note "r1 approved at 55215b48, committed as 30a84bca" and a rebase to a9707e0 (carried proof reads as the template asks); Verified at a9707e0 matches the recorded `verdict result=VERIFIED head=a9707e0`; CI green matches the note `gh pr checks 548 at a9707e0`.

## Fails

1. Summary states as fact, with no mark and no proof anywhere, "In a real run on T3 Code, 9 of its 50 wakes were such heartbeats, about 18 % of its cache-read tokens, for a check that rarely finds anything."
   - Source: the owner's report of eval run 6, copied into `01-intent.md` line 3 and `03-change-spec.md` lines 11-12, and into the new comment of `config/chantier.defaults.yml`. No run-6 result is in the repository: `git grep -n -i -E "18 ?%|9 of 50" -- evals docs scenario` finds nothing; `docs/proofs/t3code.md` line 288 names run 6 for another observation only. verify.md has no section on this measure, and its "Cannot be shown" list does not name it.
   - `help verifier-description`: it fails when "a claim stated as fact has no proof in `verify.md`, the gates or the evidence (the Driver marks it `UNVERIFIED` or narrows it)". The body does exactly that for the HTTP 422 claim (marked, with a Known gaps bullet), not for this one. "for a check that rarely finds anything" has no source at all.
   - Fix, either: mark the sentence `**UNVERIFIED:**` (or narrow it: "the specification reports, from an eval run, that 9 of its 50 wakes ...") and add a Known gaps bullet saying the figures come from the specification and were not re-measured here; drop "for a check that rarely finds anything" or source it.

No other defect found.

NOT VERIFIED
