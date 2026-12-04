# CR-517: questions for the Chief of Staff (2026-12-01)

Evidence, with file and line: `work/investigator/investigation.md` (base `5776b305`).
Answer "recommended" takes every recommendation below. "Q1 B" and the like change one.

## Q1. Brief byte ceilings

The specification's three host rows, two `start-foreman` lines and card lines push five briefs over
`test_brief_bytes.py`: chief-of-staff +1331 B, foreman +1091 B, demo-explorer +37, conflict-resolver
+23, inspector +18. The chief-of-staff and foreman briefs print every host row, so about 1.1 KB comes
from the rows alone and tightening card lines cannot absorb it. CR-516's specification says the
ceilings are never raised.

- **A (recommended)**: raise the ceilings in this CR to the measured figures (rounded up to the next
  100), and say in the PR that CR-520, higher in the same stack and release, stops printing the rows
  and lowers them again.
- B: keep the ceilings and drop the three host rows; the three facts go to `hosts/claude-code.md`,
  which no brief prints. `chantier host allow-rules|auto-mode|windows-powershell-args` do not exist.
- C: reorder so CR-520 lands under this CR (its dependencies change).

## Q2. Two T3 Code pages added after the specification

`topics.json` maps `host-configuration` and `host-allow-rules` for t3code to
`host-configuration-t3code.md` and `host-allow-rules-t3code.md`. Removing the two topics, as
section 2 says, orphans both pages and a test fails.

- **A (recommended)**: delete both too (31 pages). Their rules that have no other home go into the
  t3code `allow-rules` row (P10 does not run, no allow rule is written, approvals follow the thread's
  `runtimeMode`, inherited by delegated children) and `auto-mode` row (a refused force push is
  reported like any refusal; branches must stay force-pushable).
- B: keep the two topics and their claude and copilot readings (27 pages deleted).

## Q3. Rule N1 (`docs/protective-rules.md:204`)

The specification's table does not place it; CR-516 is to repoint it to `foreman-start-p2.md`.

- **A (recommended)**: it is CR-516's. This CR does not edit the line; before its ship it rebases
  onto CR-516's branch and checks N1 cites `foreman-start-p2.md` only. Also to confirm: the sentence
  "the Chief of Staff tells the user the impact (Write refused, no work or evidence) and gives the
  For you block" leaves with `foreman-start-more.md` (CR-516) and `host-foreman-worktree.md` (this
  CR): recommended **dropped** here unless CR-516 places it.

## Q4. Statements the table neither moves, finds nor drops

Recommended outcome for each (no new host or forge name in a topic card; none of these adds bytes to
a brief unless said):

| # | Page: statement | Recommended |
| --- | --- | --- |
| a | checkpoints: commit message rule (release-driver and stack-driver lose it) | add both roles to topic `cr-ship` |
| b | checkpoints: fold an unpushed checkpoint (`--amend`) | drop: how-to, the protective half (no rewrite of a pushed commit) is kept |
| c | worker-shell: repository and forge text in English, a ticket's text in its language | one line in `session-shell-p1.md` |
| d | worker-shell: a missing skill or tool is not a stop (home given is not in a worker brief) | one line in `session-shell-p1.md` |
| e | host-for-you: the user's step as one block (the Griller loses it) | the new line goes to `session-shell-p2.md` too, same words |
| f | host-for-you-sessions: block for a new session on the main checkout | drop: how-to; the `surface-session-writes` row keeps the writable-folder step |
| g | host-sessions-more: a fork with no id: the user says "you are a griller" | one line in `topics/seat-p2.md` |
| h | host-surfaces: offer every option that fits | stays dropped, as the table says |
| i | host-configuration-copilot: branches stay force-pushable; an unwatched session may stop on a prompt | one means in the copilot `auto-mode` row |
| j | direct-mode-p3: in direct mode only your Drivers count as running | one line in a kept direct-mode page |
| k | merge-stack-gitlab: next MR mergeable once shown so; only the bottom MR joins the train | extend the `forges/gitlab.md` line, marked unproved |
| l | release-thread: the thread's three posts and tone | drop: format, not protective; remove the "thread" promise in `release-template.md` and `release-notes.md` |
| m | stack-run: `release done:` note before any readiness ask | drop: the CLI holds it (`status/due.py`) |

## Adaptations I take without asking (named in the PR)

- Host maps keep their three keys (t3code was added), not two.
- The three new rows and proof headings go to `t3code.json` and `docs/proofs/t3code.md` too, marked
  untested (the test wants the same capability list on every host).
- Row means avoid the words the row test bans ("documented").
- The `pr-extras` and `release-evidence` triggers lose "GitLab forms" and "the announcement thread".

## State after round 1 (2026-12-01 19:35 UTC)

Round 1 is built (uncommitted in the worktree, base 5776b305; work/coder/r1.md). The early Inspector
pass is FIX-REQUIRED; round 2 does, with the answers above, in one round:

- Mine, no answer needed: `docs/incidents.md:34` points to `chantier host allow-rules` (the
  specification's `windows-powershell-args` is wrong for an incident about allow rules counted as
  strings); one sentence in `hosts/claude-code.md`, "Allow rules": P10 counts commands, not rule
  strings, `<n>` and `<k>` as the deleted page said, and on Windows a command is allowed only if its
  Bash and PowerShell forms both are; the matching facts of the deleted rule page (a compound command
  passes only if every part is allowed; no match past a leading assignment) go in the same file, not in
  a row (no brief bytes); the `host-allow-broad` trigger loses "a rule the base set leaves out";
  `session-shell-p1.md` title names the workers.
- Waiting for the Chief of Staff: Q1 to Q4.
