# Verify CR-560

Head: a9707e089aebb17da71d50c9fc7efb3ca11cc634

Base: 23187bd33976af8d51900b3f944de87b2e977e46 (the CR-559 branch). All claims below judged at a9707e0.
The diff base..head touches 9 files: config default, host row, heartbeat card, `stack.md`, three docs, two test files. No CLI source.

How the runs were set up: a scratch git repository under `work/scratch/v1` (removed at my end), `CHANTIER_HOST=<host>`, and the CLI of the worktree
(`uv run --no-sync --project <worktree> chantier ...`, which prints `chantier.__file__` inside the worktree). Tests and the probe were run from PowerShell with
`PYTHONPATH=<worktree>/skills/chantier/scripts/cli/tests;<...>/src` (first attempt from Git Bash mangled the path and loaded the main checkout's code: discarded, redone).

## 1. Shipped default on T3 Code is 30 minutes, others unchanged. Judged at a9707e0

Command, in the scratch repository, no project file: `CHANTIER_HOST=t3code chantier playbook` (also `claude`, `copilot`).

```
t3code:  timing: T3 Code subagent: cache TTL 5 min, CI re-runs 1
         timing: T3 Code session: steering wake 30 min, cache TTL 5 min
         timing: T3 Code session: steering wake 30 min is above the cache TTL 5 min: each wake starts cold
claude:  timing: Claude Code session: steering wake 55 min, cache TTL 60 min
copilot: timing: Copilot claude models: steering wake 4 min, cache TTL 5 min, CI re-runs 1   (gpt, other: same)
```
Claim holds (the live batch's recorded `timing:` line still says 15 min: a batch keeps the timing it opened with, as the PR says).

## 2. The host row and the heartbeat card say 30m. Judged at a9707e0

`CHANTIER_HOST=t3code chantier host steering-wake-bound`:
```
host: t3code (this session)
steering-wake-bound: Steering wake bound (60 minutes) (untested)
  T3 Code schedules accept cron expressions (`schedule_task` or `schedule`), with no 60-minute cap enforced by the CLI.
  The shipped `steering_wake` default for `t3code` is `30m`.
  This path was never tried for real here.
```
`CHANTIER_HOST=t3code chantier help host-heartbeat` prints: "... at the configured `steering_wake` interval (`30m` by default, read from `timing: T3 Code session:`)." The row's mark stays `untested`. Claim holds.

## 3. `help stack`: two added lines, in place, nothing else changed. Judged at a9707e0

`git diff 23187bd..HEAD -- skills/chantier/references/topics/stack.md | grep -c '^+[^+]'` gives `2`; the same with `'^-[^-]'` gives `0`.
`chantier help stack` printed whole: the two new bullets ("A stack is rebuilt ... (HTTP 422) ..." and "When one PR remains, the CLI does not give the plain `ready-to-merge` ask ...")
come after "The stack as it stands: ..." and before "The other asks: `help stack-outside`." Claim holds.
The forge's HTTP 422 itself is quoted from the specification and was not observed (cannot be shown; the PR marks it UNVERIFIED in Known gaps).

## 4. The second bullet's claims about the CLI are true at this head. Judged at a9707e0

Probe `work/scratch/test_stack_of_one_probe.py` (the investigator's), run against the worktree's code (`chantier.__file__` and `stack_world.__file__` printed inside the worktree);
full output in `work/verifier/evidence/probe.out`. Stack batch of three CRs, two merged, the third (still `stacked`) handed back ready:

```
shape stack: ... native stack: present (CR-103); alone asks: refused
judge  -> exit 0, "no ask: CR-103 is in batch-01's stack and not alone (open: CR-103); its readiness goes up with the stack's: `forge-stack show`, then `asks "stack-ready-to-merge ..."`"
asks "ready-to-merge CR-103 <pr>" -> exit 2, "error: refused: batch-01 is a stack and CR-103 is not alone (open: CR-103 (stacked)): ... `--outside-stack "O-<k>: <why>"` records this ask on an open order on CR-103 that carries the user's word"
asks ready-to-merge --outside-stack "O-3: ..." (after an order note) -> exit 0, ask A-1 recorded
asks "stack-ready-to-merge CR-103 <pr>" -> exit 0, ask A-2 recorded
1 passed
```
Every token of the new bullet (`asks "ready-to-merge <cr>"` refused, `not alone (open: <cr> (stacked))`, `judge` prints `no ask:`, `stack-ready-to-merge` accepted, `--outside-stack` on an open order with the user's word) is what the CLI printed. Claim holds.
The stand-in forge in the probe returns a 422 for a one-PR stack; that is a stand-in, not the real forge.

## 5. No remaining quote of 15 minutes as T3 Code's wake. Judged at a9707e0

`git grep -n -i -E "15m|15 min|fifteen|15-min" -- skills docs config README.md scenario evals ':!evals/results' ':!scenario/results'` gives only:
- `config/chantier.defaults.yml:20`: the new comment ("eval run 6 measured 9 of 50 Foreman wakes as 15-minute heartbeats"), history, not a quote of the default;
- `docs/tutorial-claude-code.md:33`: "fifteen" skills; unrelated;
- two binary PNG matches (`docs/web-board/*.png`); unrelated.
A second search (`\b900\b|every 15|15 minutes|15-minute`, also over `hooks`) finds only SVG coordinates and the board pane's 15 s refresh. Claim holds.

## 6. The two new tests fail on the base and pass at the head. Judged at a9707e0

Base: a detached worktree of 23187bd (scratch, removed afterwards) with the head's `test_t3code_host.py` and `test_help_topics.py` copied in; the head: the worktree.
Command (both): `pytest tests/test_t3code_host.py::test_the_shipped_wake_agrees_with_the_t3code_row_and_card tests/test_help_topics.py::test_help_stack_explains_a_stack_of_one -q`, with `chantier.__file__` printed to show the code under test.

```
base 23187bd: FAILED test_the_shipped_wake_agrees_with_the_t3code_row_and_card[t3code-1800]   (row says `15m`)
              FAILED test_help_stack_explains_a_stack_of_one   (ValueError: substring not found)
              2 failed, 2 passed in 0.88s   (the claude and copilot cases pass on both)
head a9707e0: 4 passed in 0.36s
```
Claim holds.

## 7. Gates and the PR description. Judged at a9707e0

- Long gate: `work/gates/scenario.log` first line `pass just scenario at a9707e0`; log `20261202-231523.log` first line `gate CR-560 branch ... head a9707e089aebb17da71d50c9fc7efb3ca11cc634`, last line `result: pass at a9707e089aebb17da71d50c9fc7efb3ca11cc634`.
- `work/gates/check-a9707e0.log`: `All checks passed!`, `3577 passed, 39 skipped`, as the PR says.
- `gh pr checks 548`: just check (ubuntu, macos, windows) pass, just eval-dry-run pass, just scenario (ubuntu) pass; PR head `a9707e089aebb17da71d50c9fc7efb3ca11cc634`.
- The PR description matches the diff (the five files plus the config comment, the two lines, the two tests); its before and after table agrees with section 1; the UNVERIFIED claim (the real 422) has its Known gaps bullet; the open boxes (Evidence, Verified, CI) are the process's. Windows long gate of the AGENTS.md rule is the Driver's/Foreman's, not claimed here.

## Cannot be shown

The real forge's HTTP 422 for a stack of one PR; a real T3 Code Foreman waking at 30 minutes (the row stays `untested`).

VERIFIED
