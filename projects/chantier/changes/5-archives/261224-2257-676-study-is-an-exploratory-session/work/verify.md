# CR-676: VERIFIED, with one claim unverified and one defect outside the claims

Head: 2fcf020a25e9f4679c069756d85a6927d4fe9927
open:
- C9 UNVERIFIED: no real T3 Code run.
- Defect (fails no claim): on Claude Code, `note` and `phase` on a study an earlier version left working crash with `KeyError: 'study-driver'`.
- C11, PR sentence owed: the posted description gives no reference sizes (730,899 before, 730,216 after). A full pass does not judge the description.

## Proof common to the claims

PR 724 head `2fcf020a25e9...`, base `98be76df`; worktree `git status --porcelain` empty at the start and after `just roles` and `just mod`.

`gh pr checks 724 --repo gsemet/chantier` (run 51615985575): `just check` ubuntu 13m33s, windows 1/2 21m28s, windows 2/2 21m21s, `just eval-dry-run` ubuntu 3m48s, windows 11m27s, `just scenario` ubuntu 9m29s: all `pass`.

Long gate, `work/gates/20261224-173121.log`, first line `gate CR-676 branch chantier/batch-37/cr-676-a-study-is-an-exploratory-session-not-a- head 2fcf020a25e9f4679c069756d85a6927d4fe9927`, last `result: pass at 2fcf020a...`. `handoff CR-676`: `[x] long gate passed`.

Run by me under the card's way out (the CR changes what these cover): `just roles`, `just mod`, and `tests/test_study.py` against the base code. No other suite or gate was run.

Probes: the real CLI, head (the worktree's) and base (the main checkout at `98be76df`), on throwaway projects. Transcripts and reproduction in `verifier/evidence/before-after.md`.

## Claims (all judged at 2fcf020a)

C1 PASS: `brief researcher` with no folder, an inbox folder and a backlog folder, on claude, copilot and t3code (`evidence/c1-c6-briefs.txt`).

```text
brief researcher [<folder>] -> exit 0; card whole: True | floor whole: True
session title: [Battle] 💬 B · Researcher
worktrees: <scratch>/b.worktrees/study-inbox-one[-<n>]     (study-<slug> with no folder)
CR folder: <scratch>/b/.agents/changes/1-inbox/inbox-one   (only when given)
issue facts: []
base: brief researcher -> exit 2, "error: brief: unknown role 'researcher'"
```

C2 PASS: `open`, `open --release`, `order add` and `order add --fix-for` refuse with the specification's text (`evidence/c2-join-refusal.txt`).

```text
error: refused: look-into-it is a study (kind: study in its specification); a batch runs no study: run it in a Researcher session (/chantier:researcher look-into-it), or remove the line if it is a change
[exit 2]
planning tree: changed: none (the first refused `open` creates an empty changes/4-batch/ folder; no file moves)
line removed -> `order add --note` -> added CR-103, queued, kind change
base: the same `open` joins it as CR-101 kind study
```

C3 PASS: a batch recorded by the base CLI (7 CRs, studies queued, working, ready with and without a PR, done, merged), then read by the head (`evidence/c3-*.txt`).

```text
take CR-101 --epoch 1 -> exit 2: "... `order drop CR-101 --note P1..P4` on the user's word, then run it in a Researcher session (/chantier:researcher 101-look-into-it)"
status -> exit 0; order merged CR-103 -> "moved to 3-done"; order accept CR-102 -> "done CR-102: accepted with no PR"
order drop CR-101 -> "dropped CR-101 to 2-backlog/P2"; a live one: cancel CR-104 -> exit 0
pause -> exit 0; close --unpriced --yes -> "closed batch-01 ... 2 CRs archived"
board history: batch-01 closed, every study CR listed with kind study; batch times: runs for the worked ones
```

Costs: the scratch batch has no transcript (`Spent: unknown`). `git diff --stat 98be76df..2fcf020a -- '*driver_roles.py' '*/cost*' '*history*' '*batch_times*'` is empty, and `test_cost_shares.py` (the `study-driver` label) is in the passing CI `just check`.

C4 PASS: `validate` on head and base, and `kind: pruning` at the join and take (`evidence/c4-validate-pruning.txt`).

```text
head: gap .../03-change-spec.md: `kind: study`: a batch runs no study: run it in a Researcher session (...)
head: gap .../03-change-spec.md: `pr: yes` has no effect on any CR
a `kind: study` line in a later section, and a done study: not reported
base: "`pr: yes` has no effect without a `kind: study` line"; kind: study not reported
kind: pruning, base and head alike: release join refused, open joins as pruning, take gives the pruning-driver brief
```

C5 PASS: claude, copilot and t3code (`evidence/c5-config.txt`).

```text
chantier.yaml sets study-driver -> brief researcher keeps the shipped Opus;
playbook: config warning: chantier.yaml:4: role "study-driver" is gone, ignored: set its models under "researcher"
chantier.yaml sets researcher -> brief researcher start block: model: sonnet (claude-sonnet-5-6) (copilot: claude-sonnet-5.6)
```

C6 PASS: `brief study-reviewer` on an inbox and a backlog study folder without `03-change-spec.md`, three hosts (`evidence/c1-c6-briefs.txt`).

```text
chantier study-reviewer for the Researcher, in the project <scratch>/b.      (base: "for the Chief of Staff")
t3code --offered codex/gpt-6.2-astra -> model codex/gpt-6.2-astra
--offered claudeAgent/claude-opus-5-6 -> that model; --offered codex/gpt-9 -> refused, naming the list
```

C7 PASS: `just roles` -> `roles: 22 roles, 17 wrappers on 2 hosts agree`, exit 0; the two `study-reviewer` wrapper bodies compare equal (704 characters).

`git grep -n -i "study-driver|study-pr|study_pr_steps|study driver|STUDY_WRITE|STUDY_HANDBACK|study_step" -- . ':!evals/results' ':!docs/releases' ':!CHANGELOG*'`, every hit and why it stays:

```text
docs/release-notes/2026-12-12-v0.18.0/release-notes.md:34,70   published release notes
skills/chantier/roles.yaml:23                                  `gone` (study-driver: researcher)
core/driver_roles.py:12                                        reader of past records
core/phases.py:5                                               comment on the kept `study` phase, for those records
tests: test_brief_bytes.py:40,57, test_cost_shares.py:87, test_help_topics.py:32, test_study.py:349-355   history comments, past records, the `gone` case
```

C8 PASS: `just mod` at head, exit 0, `137 pass, 0 fail`, with `(pass) a compaction after loading chantier, researcher names the last role`. With the base `register.tsx` under the head tests (a scratch copy): that case fails, `1 fail` (`evidence/c8-*.txt`).

C9 UNVERIFIED: a real T3 Code run (a Researcher thread started from another session, corrected midway, reviewed on demand, worktrees gone, no commit) was not made. The three `start-researcher` host rows print, each marked `(untested)` with the block to paste (`evidence/card-host-rows.txt`). The posted PR declares this gap.

C10 PASS: the three ends with the card's commands, on an idle project and beside an open batch, plus a backlog folder (`evidence/c10-three-ends.txt`).

```text
nothing: triage --done --note -> archived .../5-archives/<t>-is-the-cache-worth-it: done with no PR, no batch
one CR:  folder stays in 1-inbox with 04-study-report.md; triage --ready, then open -> CR-101 kind change
several: file x2, each request "...: from the study which-store-fits, 04-study-report.md"; then triage --done
worktree add --detach at the facts' path -> "## HEAD (no branch)"; main checkout status: clean
```

C11 PASS in the tree, the PR sentence owed (see `open`): `test_brief_bytes.py` sets `"researcher": 5_300` and `"study-reviewer": 3_000` (CI `just check` passes it). `git ls-tree -r -l <sha> skills/chantier/references`, summed:

```text
98be76df  730899 bytes, 250 files
2fcf020a  730216 bytes, 249 files   (-683: it goes down)
```

`work/evidence/`'s size file is from before the rebase (base 64087745) and is not used here.

## Defect found, outside the claims

Regression of this CR. `playbook/context.py` `DRIVER_ROLES` lost `study-driver` (as section 3 of the specification asks), while `core/driver_roles.py` `KIND_ROLES` still maps `study` to it. `commands/context_size.py:64` indexes `role_agents(...)[role]` with no fallback.

State: host claude, a study an earlier version left `working` with its Driver's agent recorded. `note CR-104 'still here'` and `phase CR-104 study --note measuring` (`driver_notes.py:45`, `:120`):

```text
head 2fcf020a: File ".../commands/context_size.py", line 64, in _window ... KeyError: 'study-driver'   (exit 1)
base 98be76df, same record: ok / context: not measured ...                                            (exit 0)
```

Reach: only a batch upgraded while a study Driver runs; `take` and `next` already name the way out. copilot and t3code return before that line. No open batch of the planning surface records a study today. `agents set CR-104 - --epoch 1` then `note` works. A likely fix: `.get(role)` in `_window`, with a case in `test_study.py`.

## Observations, no verdict

- Researcher card, "End": `git worktree remove <path>` refuses a study worktree holding untracked files ("use --force to delete it"), which every experiment leaves; the card names no `--force`.
- `validate` reports `04-study-report.md` beside a live CR as "not in a CR folder's layout" (the layout list is unchanged by this CR), so the "one CR" end shows that gap.
- `playbook/context.py` docstring says "the six Driver roles"; five remain.
- PR description, for its own check: `tests/test_study.py` on the base gives 19 failed, 7 passed, so "they fail on the previous code" holds for most, not all; "CI green" can be checked; the Evidence line names `6408774`, before the rebase. No image to look at.
