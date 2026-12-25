# CR-689 verification (third pass: clean restack on CR-688, PR 739)

Result: VERIFIED. C1 to C11 hold. C1 to C10 are carried (same patch); C11, failed at 2fefcfc, now passes.

Head: da23d6f9aa55534f39778f8faa1eefa48e8029c7

open: none

## How it was run

- Judged SHA da23d6f9aa55534f39778f8faa1eefa48e8029c7 ("head"), base CR-688 05ae198c8d959eac50808cb3033bff2233a0d511. The worktree's HEAD and the PR's head are both that SHA; `git status --short` printed nothing.
- Interdiff: `git range-diff 313e908..2fefcfc 05ae198..da23d6f` gives `10: 2fefcfcb = 1: da23d6f9 feat(brief): print the Foreman's whole start prompt`. The other 9 lines are CR-688's commits, now below the base.
- What the base added (`git diff --stat d4fbaed 05ae198`): `launcher.py`, `chantier.py` (docstring), `clients/gate_step.py`, `playbook/edit.py`, one `CONSTITUTION.md` paragraph on the launcher, three test files. None is on the path of the Foreman's prompt (`brief`, `brief_foreman`, `seat`, `opening`, `roles.yaml`, the cards, `evals/kit/behaviour.py`).
- Previous pass's proof, kept whole: `work/verifier/verify-2fefcfc.md`. Its log: `work/verifier/evidence/probe-r2.log` ("log" below).

## Claims

C1 VERIFIED, carried from 2fefcfc: same patch, base changes off the prompt's path. `brief foreman --batch batch-01 --epoch 1` on claude, copilot and t3code (log 33-58, 186-212, 345-369): three lines above `=== start`, the number given (`--epoch 7` prints `n°7`, log 85-116).
```
chantier Foreman n°1 of batch batch-01, for the Chief of Staff chief-cl.
session title: [Battle] ⚙️ Cl · Foreman (Batch 01)
Read <home>/.../.git/chantier/briefs/cl/batch-01/none-foreman.md whole, first.
=== start (not part of the prompt)
```

C2 VERIFIED, carried from 2fefcfc: same patch. No seat, exit 0 on the three hosts (log 120-156, 289, 444); no batch, "stdout equal=True" against the base (log 857-909); unknown batch, exit 2 (log 913-921).
```
chantier Foreman n°1 of batch batch-01, for the Chief of Staff.
error: unknown batch batch-09
```

C3 VERIFIED, carried from 2fefcfc: same patch. Run from `foreman-<p>` and `third-session`, the line names the seat's `chief-<p>` (log 33-34, 76-77, 233-234).

C4 VERIFIED, carried from 2fefcfc: same patch. Direct batch, claude and t3code (log 756-771, 818-835):
```
titles in prompt: ["session title: [Battle] ⚙️ Dir · Foreman (Batch 01)"]
```

C5 VERIFIED, carried from 2fefcfc: same patch. The brief file holds `CLI ($CHANTIER):`, `Repository:` and the `team:` lines, the prompt none (log 59-73, 214-229, 519-527, 945-1003).
```
team: coder skills=jira [repository]
team: review step docs-review: `docs-reviewer`, after the Inspector: every new option is documented in README.md
```

C6 VERIFIED, carried from 2fefcfc: same patch. `brief foreman` warns at 60/5 and 30/5, not at 55/60, 4/5 or 5/5 (log 71, 526, 587, 648, 714).
```
timing: Claude Code session: steering wake 60 min is above the cache TTL 5 min: each wake starts cold
```

C7 VERIFIED, carried from 2fefcfc: same patch. The `next:` lines carry the words of spec section 3 (log 15, 22, 933).
```
next: read whole the brief your prompt names, if not done yet; with no such prompt (you steer in direct mode), run $CHANTIER brief foreman --batch batch-01 --epoch 1 and read its file whole
```

C8 VERIFIED, carried from 2fefcfc: same patch, cards untouched by the base. `help foreman-start`, step 4: "Run `$CHANTIER brief foreman --batch <batch> --epoch <n>` (on T3 Code with `--offered` and `--provider`) before the start call and pass its output above `=== start`, unchanged, as the whole prompt: never compose, add or edit a line."

C9 VERIFIED, carried from 2fefcfc: same patch, `evals/kit/behaviour.py` not in either diff. `role_of` on the CLI's own first line, three hosts (log 74, 231, 385): `-> 'foreman'`.

C10 VERIFIED at da23d6f, sizes read again. `git diff --stat 05ae198..da23d6f` holds neither `test_help_topics.py` nor `test_brief_bytes.py`, so neither total is raised. `git ls-tree -l da23d6f`:
```
6461  skills/chantier/references/foreman.md
2761  skills/chantier/references/topics/foreman-start.md
```
`foreman-start.md` before, at d4fbaed: 3151 (carried from 2fefcfc; the base's later commit does not touch it).

C11 VERIFIED at da23d6f.
- CI at this head: `gh pr view 739 --json headRefOid,statusCheckRollup`, after `gh pr checks 739 --watch`:
```
da23d6f9aa55534f39778f8faa1eefa48e8029c7
just check (ubuntu-latest): COMPLETED SUCCESS
just check (windows-latest, 1/2): COMPLETED SUCCESS
just check (windows-latest, 2/2): COMPLETED SUCCESS
just scenario (ubuntu-latest): COMPLETED SUCCESS
just eval-dry-run (ubuntu-latest): COMPLETED SUCCESS
just eval-dry-run (windows-latest): COMPLETED SUCCESS
```
- Local Windows long gate, cited, not run again by this pass. Log `work/gates/20261225-175848.log`, first and last lines:
```
gate CR-689 branch chantier/batch-37/cr-689-print-the-foreman-s-whole-start-prompt-f head da23d6f9aa55534f39778f8faa1eefa48e8029c7
result: pass at da23d6f9aa55534f39778f8faa1eefa48e8029c7
```
- `handoff CR-689`: `[x] long gate passed`.
- All 10 units passed all their checks, `surface-board` 413/413 included; 8 are marked "over budget" (wall 1710.3 s), a warning that does not fail the gate.
