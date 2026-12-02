# Description pass 2, CR-560 PR 548

Head: a9707e089aebb17da71d50c9fc7efb3ca11cc634

Judged on the posted body alone: `gh pr view 548 --repo gsemet/chantier --json body,headRefOid` returned `headRefOid` a9707e089aebb17da71d50c9fc7efb3ca11cc634, equal to `git rev-parse HEAD` in the worktree. Diff `git diff 23187bd..HEAD`: 9 files, 47 insertions, 7 deletions. Template audit: `skills/chantier/references/pr-template.md`. Not rerun: the evidence plan, `verdict` (the record already holds VERIFIED at a9707e0 from the first full pass, `verify.md`).

## First pass's failure: fixed, judged at a9707e0

- Summary no longer states the run's figures as fact: "An evaluation run on T3 Code reported 9 of its 50 wakes as such heartbeats, about 18 % of its cache-read tokens (**UNVERIFIED:** figures from that run's report, not reproducible from this repository)". The claim is narrowed to "reported by" and marked.
- "for a check that rarely finds anything" is gone (searched the body: absent).
- Known gaps has the bullet the template asks for ("every UNVERIFIED claim has its bullet"): "**UNVERIFIED:** the evaluation run's figures (9 of 50 wakes, about 18 % ...)". It adds "the config comment quotes the wake count": true, the diff of `config/chantier.defaults.yml` line 20 reads "eval run 6 measured 9 of 50 Foreman wakes as 15-minute heartbeats". The Summary's "9 of 50" and the 18 % match the specification (section 1) and that comment.
- The other UNVERIFIED claim (the forge's HTTP 422) keeps its mark and bullet; `verify.md` section 4 and `evidence/probe.out` show the 422 came from a stand-in forge, as the bullet says.

## What the edit could have broken: checked, nothing

- Layout: Summary, Deliverables, Blast radius, Autonomous decisions, Known gaps visible in order; one `<details><summary>Details</summary>` block with a blank line after `</summary>` and before `</details>`, holding Changes, Human decisions, Impacts, Test plan, Internal references (last); nothing after `</details>`. No `issue:` line, no Issues References section.
- No internal reference outside Internal references: "CR-560 ..." appears only there; the body says "an evaluation run", not "eval run 6". "Foreman" appears as the product's own session defined on first use (the diff changes its wake). `CR-103` and `batch-01` appear only inside the quoted CLI refusal of the prepared probe batch (`evidence/probe.out`), not as this CR's names.
- Deliverables: the before/after table (T3 Code 15m to 30m; Claude Code 55m and Copilot 4m unchanged) matches `config/chantier.defaults.yml`, the diff and `verify.md` section 1; the two quoted `help stack` lines are the two `+` lines of `topics/stack.md` verbatim.
- Measured sentence: refusal text, `no ask:` from `judge`, `alone asks: refused`, and the accepted `stack-ready-to-merge` ask are all in `evidence/probe.out`; the "base's code, CLI source the same at head" statement holds (the diff touches no CLI source).
- Known gaps bullet on `forge-stack rebuild`/`create`: probe.out shows rebuild ends "run `forge-stack create`" and create ends "(`forge-stack rebuild` replaces a stack)", both on the single PR's 422. Holds.
- Changes and Impacts match the diff (config value and comment, five text files, `stack.md`, two test files); "six lines and no other quote" is `verify.md` section 5. Human decisions match `02-answers.md` Q2, Q3, Q4. Blast radius has one grade with an explanation.
- Test plan against the record: tests fail on the base and pass at the head (`verify.md` section 6); `just check` 3577 passed, 39 skipped, long gate pass at a9707e0 (`verify.md` section 7); Review "approved at a9707e0 (carried from 30a84bc)" matches the notes; Verified at a9707e0 matches `verdict VERIFIED` recorded in STATUS.md; CI green matches `gh pr checks 548` at a9707e0.

No defect found.

VERIFIED
