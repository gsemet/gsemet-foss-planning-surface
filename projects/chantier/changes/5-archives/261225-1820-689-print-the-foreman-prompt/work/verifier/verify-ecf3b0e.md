# CR-689 verification (first pass, PR 739)

Result: VERIFIED. C1 to C11 hold. No real Foreman was started (spec).

Head: ecf3b0e2a8e98d026bc1dcb7643a5cf1d28bce2d

open: none

## How it was run

- Judged SHA for every claim: ecf3b0e2a8e98d026bc1dcb7643a5cf1d28bce2d ("head"). "Base" is origin/main, 78da27884dbee56c4bd4265a3a59196ae1bf0ff8.
- No worktree was created: head is the CR worktree's own `.venv` (no tracked change), base is the main checkout's `.venv`, at 78da278 with no tracked change. The first two lines of the log show both, and the path each one imports.
- All commands ran on a throwaway planning repository under `work/scratch/v` (removed at the end), never on the real surface. Its planning-sync record was faked so that `open` could publish.
- Script: `work/verifier/probe.py` (home paths replaced by `<home>`). Output: `work/verifier/evidence/probe.log` ("log" below, with line numbers).

## Claims

C1 VERIFIED at ecf3b0e. `brief foreman --batch batch-01 --epoch 1` on claude, copilot and t3code (with `--offered`/`--provider`, and without): three lines above `=== start` (log 58, 212, 369, 682-690).
```
chantier Foreman n°1 of batch batch-01, for the Chief of Staff chief-cl.
session title: [Battle] ⚙️ Cl · Foreman (Batch 01)
Read <home>/.../.git/chantier/briefs/cl/batch-01/none-foreman.md whole, first.
=== start (not part of the prompt)
```
`--epoch 7` prints `n°7` and the file holds `epoch: 7`; without `--epoch`, the current number 1. Against base, stdout differs only by the added first line (`@@ -0,0 +1 @@`) and the start block is equal.

C2 VERIFIED at ecf3b0e. No seat (`seat leave`, then the same command), exit 0 on the three hosts (log 132-139, 288-294, 443-450):
```
chantier Foreman n°1 of batch batch-01, for the Chief of Staff.
```
No batch: `brief foreman` with no seat, with a seat and with `--epoch 3` gives "stdout equal=True", exit 0 on head and base (log 842-905). The brief file differs only by the compaction line of the card foreman.md, which spec section 4 asks for. `--batch batch-09` gives `error: unknown batch batch-09`, exit 2, on both.

C3 VERIFIED at ecf3b0e. The same command from session `foreman-<p>` and from `third-session` printed the seat's id `chief-<p>`, not the caller's (log 76-83, 233-239, 387-394):
```
$ [head host=claude session=third-session project=cl] chantier brief foreman --batch batch-01 --epoch 1
chantier Foreman n°1 of batch batch-01, for the Chief of Staff chief-cl.
```

C4 VERIFIED at ecf3b0e. Direct batch, claude (`dir`) and t3code (`dt3`): the prompt holds one title, the Foreman's; the file holds both labelled lines (log 718-841, at 770-771 and 834-835). Base printed both in the prompt.
```
session title (the Chief of Staff, steering): [Battle] 💬 Dir · CoS (Batch 01)
session title (a Foreman you start): [Battle] ⚙️ Dir · Foreman (Batch 01)
```

C5 VERIFIED at ecf3b0e. Project with two review steps and `coder` skills, on the three hosts: the brief file holds `CLI ($CHANTIER):`, `Repository:` and these lines; the prompt holds none (log 59-73, 213-230, 370-384). Base had no review step line.
```
team: coder skills=jira [repository]
team: review step docs-review: `docs-reviewer`, after the Inspector: every new option is documented in README.md
team: review step style-review: `strict-reviewer`, after the Inspector: the house style
```
Project with neither: CLI and Repository, no `team:` line, no `Needs:` (log 519-527). Declared gap checked: `playbook` and `open` refuse Foreman skills or tools, exit 2 (log 945-967):
```
projects/nsk/.repo/chantier.yaml:5: role "foreman": "skills" is not set on a session, which is not an agent: one of model, effort
projects/nto/.repo/chantier.yaml:5: role "foreman": "tools" is not set on a session, which is not an agent: one of model, effort
```
The unchanged conditional line still works when batch.json is edited by hand (not a supported setting): `Needs: skills jira; tools gh` (log 969-1004).

C6 VERIFIED at ecf3b0e. Wake 60 min, TTL 5 min (claude, copilot, t3code) and the t3code defaults 30/5: the brief file warns (log 68, 714). Claude defaults 55/60, 4/5 and 5/5: no warning (log 525-526, 586-587, 647-648). Base had no warning line.
```
timing: Claude Code session: steering wake 60 min is above the cache TTL 5 min: each wake starts cold
```

C7 VERIFIED at ecf3b0e. The words of spec section 3 (log 20-23, 15, 931-934; direct mode 729, 773-776):
```
foreman set -> next: read whole the brief your prompt names, if not done yet; with no such prompt (you steer in direct mode), run $CHANTIER brief foreman --batch batch-01 --epoch 1 and read its file whole
open        -> ... then start the Foreman with the output of `brief foreman --batch <b> --epoch <n>` above `=== start`, passed unchanged
open, no CR -> the same, then "(direct mode: steer it yourself); each CR joins it by `order add --note <folder> --batch batch-01`"
```
A grep of the skill and the CLI found no wording left that tells a Foreman to run `brief` at its first start.

C8 VERIFIED at ecf3b0e. Head's `help foreman-start`, step 4, served by the CLI:
```
Run `$CHANTIER brief foreman --batch <batch> --epoch <n>` (on T3 Code with `--offered` and `--provider`) before the start call and pass its output above `=== start`, unchanged, as the whole prompt: never compose, add or edit a line. Only these may follow it: a `Resume:` line a topic gives, and the user's own words...
```
It asks for no `Team:`, `Needs:`, `CLI:` or `Repository:` line, and keeps the sentence "one the user allows for that batch only is passed to the Foreman in their words, never made a rule". foreman.md as served in the brief file, line 10: "Compacted: run `$CHANTIER brief foreman --batch <batch> --epoch <n>` again and read its file whole". concepts.md agrees.

C9 VERIFIED at ecf3b0e. `role_of` of `evals/kit/behaviour.py` (`git diff origin/main...HEAD` has nothing under `evals/kit`), fed the first line the CLI printed, on the three hosts (log 74, 231, 385):
```
C9 role_of(first printed line='chantier Foreman n°1 of batch batch-01, for the Chief of Staff chief-cl.') -> 'foreman'
```

C10 VERIFIED at ecf3b0e. `tests/test_help_topics.py` is not in the diff: `TOPICS_TOTAL = 391_500`, `REFERENCES_TOTAL = 740_300` (lines 57-58). `tests/test_brief_bytes.py` is not in it either. `git cat-file -s <rev>:<file>`:
```
foreman-start.md  origin/main 3151  head 2761
foreman.md        origin/main 5892  head 5962
```

C11 VERIFIED at ecf3b0e. `gh pr view 739 --repo gsemet/chantier --json headRefOid,statusCheckRollup`:
```
ecf3b0e2a8e98d026bc1dcb7643a5cf1d28bce2d
just check (ubuntu-latest): COMPLETED SUCCESS
just check (windows-latest, 1/2): COMPLETED SUCCESS
just check (windows-latest, 2/2): COMPLETED SUCCESS
just scenario (ubuntu-latest): COMPLETED SUCCESS
just eval-dry-run (ubuntu-latest): COMPLETED SUCCESS
just eval-dry-run (windows-latest): COMPLETED SUCCESS
```
Local Windows long gate, not run again: `work/gates/20261225-151039.log`, first line `gate CR-689 ... head ecf3b0e2a8e98d026bc1dcb7643a5cf1d28bce2d`, `$ just scenario`, then `result: pass at ecf3b0e2a8e98d026bc1dcb7643a5cf1d28bce2d` (some units over their time budget, warnings only). `handoff CR-689`: `[x] long gate passed`; its notes hold "long gate before the first push" and "local scenario pass at ecf3b0e".

## Also checked

- `playbook`, `brief chief-of-staff` and `brief griller` give the same output on base and head (log 1007-1010). `help --for foreman` differs only by the added command `brief`.
- Note, not a failed claim: `playbook` prints lines (`long gate:`, `ci:`, `prices:`, `agent=`) that a hand-written "Team:" could have carried and the brief file does not. The spec lists exactly what is added.
