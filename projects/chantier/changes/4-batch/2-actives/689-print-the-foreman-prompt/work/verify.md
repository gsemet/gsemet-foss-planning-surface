# CR-689 verification (second pass: restack with a conflict, PR 739)

Result: NOT VERIFIED. C1 to C10 hold. C11 fails: the local Windows long gate did not pass at this head. No code fault found.

Head: 2fefcfcba50b24d66bf86d40a58855161b4da159

failed: C11 (see "C11" below): 1 unit failed and 3 timed out on a loaded machine; CI is green at this head.

## How it was run

- Judged SHA: 2fefcfcba50b24d66bf86d40a58855161b4da159 ("head"). "Base" is the PR's new base, d4fbaed8bb2d386f37e6b8e2e02b5d8917a72de4.
- The base moved by 11 commits and `brief.py`, `roles.yaml` and `CONSTITUTION.md` conflicted or shifted, so C1 to C10 were judged again, not carried.
- Head is this CR's worktree and its `.venv`; base is CR-688's worktree and its `.venv`, read only. Both were at those SHAs with no tracked change when the probe ran (log lines 1-2). CR-688's worktree was edited later (17:40), after the log was written (16:53).
- Probe: `work/verifier/probe-r2.py`, on a throwaway planning repository (removed). Output: `work/verifier/evidence/probe-r2.log` ("log" below). First pass's proof: `work/verifier/verify-ecf3b0e.md`.
- Interdiff: `git range-diff 78da278..ecf3b0e d4fbaed..2fefcfc` shows context changes only (`CONSTITUTION.md` wording merged, `brief.py` imports and docstring, `environments` in the Foreman's commands). The new base added nothing to the Foreman's facts that the move to `brief_foreman.py` lost: the lines removed from the base's `_foreman_lines` are all in `_lines`.

## Claims

C1 VERIFIED at 2fefcfc. `brief foreman --batch batch-01 --epoch 1` on claude, copilot and t3code (log 33-58, 186-212, t3code 345-369): three lines above `=== start`.
```
chantier Foreman n°1 of batch batch-01, for the Chief of Staff chief-cl.
session title: [Battle] ⚙️ Cl · Foreman (Batch 01)
Read <home>/.../.git/chantier/briefs/cl/batch-01/none-foreman.md whole, first.
=== start (not part of the prompt)
```
`--epoch 7` prints `n°7` and the file holds `epoch: 7`; no `--epoch` prints the current number 1 (log 85-116). Against base, stdout differs by the added first line only and "start block equal=True".

C2 VERIFIED at 2fefcfc. No seat, exit 0 on the three hosts (log 120-156, 289, 444):
```
chantier Foreman n°1 of batch batch-01, for the Chief of Staff.
```
No batch (no seat, seat, `--epoch 3`): "stdout equal=True", exit 0 on both (log 857-909); the brief file differs by the card's compaction line only. `--batch batch-09`: `error: unknown batch batch-09`, exit 2, on both (log 913-921).

C3 VERIFIED at 2fefcfc. Run from `foreman-<p>` and `third-session`, the line names the seat's `chief-<p>` (log 33-34, 76-77, 233-234).

C4 VERIFIED at 2fefcfc. Direct batch, claude and t3code (log 756-771, 818-835):
```
titles in prompt: ["session title: [Battle] ⚙️ Dir · Foreman (Batch 01)"]
title lines in file: ["session title (the Chief of Staff, steering): [Battle] 💬 Dir · CoS (Batch 01)", "session title (a Foreman you start): [Battle] ⚙️ Dir · Foreman (Batch 01)"]
```

C5 VERIFIED at 2fefcfc. Project with two review steps and `coder` skills: the file holds `CLI ($CHANTIER):`, `Repository:` and these lines; the prompt none (log 59-73, 214-229).
```
team: coder skills=jira [repository]
team: review step docs-review: `docs-reviewer`, after the Inspector: every new option is documented in README.md
team: review step style-review: `strict-reviewer`, after the Inspector: the house style
```
Project with neither: CLI and Repository, no `team:`, no `Needs:` (log 519-527). Foreman `skills`/`tools` in `chantier.yaml` are refused, exit 2 (log 945-967); on a hand-edited record: `Needs: skills jira; tools gh` (log 1003).

C6 VERIFIED at 2fefcfc. 60/5 on three hosts and the t3code defaults 30/5 warn (log 71, 714); claude defaults 55/60, 4/5 and 5/5 do not (log 526, 587, 648).
```
timing: Claude Code session: steering wake 60 min is above the cache TTL 5 min: each wake starts cold
```

C7 VERIFIED at 2fefcfc. The words of spec section 3 (log 15, 22, 933):
```
next: read whole the brief your prompt names, if not done yet; with no such prompt (you steer in direct mode), run $CHANTIER brief foreman --batch batch-01 --epoch 1 and read its file whole
next: complete the brief ..., then start the Foreman with the output of `brief foreman --batch <b> --epoch <n>` above `=== start`, passed unchanged
```
`brief foreman` appears in the CLI's source only in `seat.py` and `opening.py`.

C8 VERIFIED at 2fefcfc. `help foreman-start` served by head's CLI, step 4: "Run `$CHANTIER brief foreman --batch <batch> --epoch <n>` (on T3 Code with `--offered` and `--provider`) before the start call and pass its output above `=== start`, unchanged, as the whole prompt: never compose, add or edit a line." No `Team:`, `Needs:`, `CLI:` or `Repository:` line asked for. `foreman.md` as served (log 52): "Compacted: run `$CHANTIER brief foreman --batch <batch> --epoch <n>` again and read its file whole".

C9 VERIFIED at 2fefcfc. `role_of` of `evals/kit/behaviour.py` (not in the diff) on the CLI's own first line, three hosts (log 74, 231, 385): `-> 'foreman'`.

C10 VERIFIED at 2fefcfc. `git diff --stat d4fbaed..2fefcfc` holds neither `test_help_topics.py` nor `test_brief_bytes.py` (393_700 and 749_800 are the base's). `git ls-tree -l`:
```
foreman-start.md  d4fbaed 3151  2fefcfc 2761
foreman.md        d4fbaed 6391  2fefcfc 6461
```

C11 FAILED at 2fefcfc. CR-689 is the top of the stack, so it owes the local Windows run.
- CI at this head, green (`gh pr view 739 --json headRefOid,statusCheckRollup`):
```
2fefcfcba50b24d66bf86d40a58855161b4da159
just check (ubuntu-latest): COMPLETED SUCCESS
just check (windows-latest, 1/2): COMPLETED SUCCESS
just check (windows-latest, 2/2): COMPLETED SUCCESS
just scenario (ubuntu-latest): COMPLETED SUCCESS
just eval-dry-run (ubuntu-latest): COMPLETED SUCCESS
just eval-dry-run (windows-latest): COMPLETED SUCCESS
```
- Local: `gate CR-689 scenario`, run by this pass, exit 4. Log `work/gates/20261225-164441.log`, first line `gate CR-689 branch ... head 2fefcfcba50b24d66bf86d40a58855161b4da159`:
```
timed out  release (github): 0/0 checks, 2340.1 s
timed out  gates (github): 0/0 checks, 2440.1 s
     FAIL  surface-board (github): 408/409 checks, 2805.6 s
timed out  stack (github): 0/0 checks, 3000.0 s
wall time: 3815.1 s
result: FAIL just scenario (exit 1) at 2fefcfc
```
- The other 6 units passed all their checks. The failed check is `several_boards ran to the end`: a 10 s HTTP read of a scratch board timed out (`surface-board-github.md`, line 1381). The 3 timed-out units left no output, so where they stopped is not known.
- Cause, likely and not proven: machine load. CPU read 100% with 2.4 GB free just after the run. The units that finished took 1.9 to 4.2 times as long as in the pass at ecf3b0e (wall 1257 s then, `work/gates/20261225-151039.log`, `result: pass at ecf3b0e...`). The CR changes no board or scenario file, and CI's `scenario` passes at this head.
- Not run again: CR-682's gate took the slot at 17:48, under the same load.
- `handoff CR-689` at this head: `[ ] long gate passed`.
- Way out: `gate CR-689 scenario` again when the machine is less loaded, then a short pass on C11 alone. CR-688's worktree below holds uncommitted edits, so this head will probably move first.
