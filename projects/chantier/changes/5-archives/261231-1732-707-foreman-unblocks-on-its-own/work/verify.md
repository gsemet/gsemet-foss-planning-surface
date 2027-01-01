# Verify CR-707: VERIFIED

Result: VERIFIED. C1 to C16, C-autonomy and M1 to M7 pass.
Head: 9266ed68cc5d19af58185f6aa9149bcca5f454b8
open: none

PR https://github.com/gsemet/chantier/pull/771, base `main` at 4b79d1d. Every claim judged at
9266ed6; none carried (the matrix of `verifier/matrix-r2.md` was run again, all seven).

## How the commands were run

`chantier <args>` below is the worktree's CLI (`uv run --no-sync --project <worktree>`), on scratch
projects with a local bare origin and PR URLs on `example.invalid` (no forge reachable), the clock
pinned where a wait matters. Probe: `scratch/verifier/probe.py`; transcripts:
`scratch/verifier/log/` (login name replaced). The scratch projects are deleted.

## Claims

C1: PASS at 9266ed6. Default `max_rounds`, no order (transcript `m1`).
```
chantier round CR-101 --note round 1..3  -> round 1 of 5 .. round 3 of 5 (no escalate line)
chantier round CR-101 --note round 4     -> round 4 of 5 / escalate: this round's Coder starts on the escalation: line of its brief
chantier round CR-101 --note round 5     -> round 5 of 5 / escalate: (same line)
chantier round CR-101 --note too many    -> exit 5: error: CR-101: round limit 5 reached; hand back `blocked rounds:`, only the user grants more (`order rounds`)
```

C2: PASS at 9266ed6 (`c2`).
```
chantier order rounds CR-101 --note 4    -> CR-101: up to 4 rounds ; status: CR-101 working r5/5
chantier round CR-101 --note r6          -> exit 5: round limit 5 reached (not lowered)
chantier order rounds CR-101 --note 6    -> CR-101: up to 6 rounds ; status: rounds 3 + 2 escalated (CR-101 6), r5/6
chantier round CR-101 --note round 6     -> round 6 of 6 / escalate: this round's Coder starts on the escalation: line of its brief
```

C3: PASS at 9266ed6 (`c3`). `open --budget 1`, three rounds, `spent_usd` set to 2 by hand in the
scratch record (no command spends money).
```
chantier round CR-101 --note r4          -> exit 5: error: budget spent: $2.00 of $1.0; only the user raises it (`order budget`)
record read by the probe after it: round still 3, record unchanged
```

C4: PASS at 9266ed6 (`c4`).
```
chantier handback CR-101 blocked rounds: the tests are still red   (at r3/5)
chantier next --epoch 1                  -> due: a free slot (0 of 4 held): take now, ... CR-101 (cleared: rounds left) (`take CR-101 --note "escalate: rounds" --epoch 1`)
chantier take CR-101 --epoch 1 --note "escalate: rounds"   -> exit 0; rounds 4 and 5 then run, each with the escalate line
chantier handback CR-101 blocked rounds: ...   (at r5/5)
chantier next --epoch 1                  -> nothing due: wait
```

C5: PASS at 9266ed6 (`c2`). After `note CR-101 "escalated: blocked twice; coder on opus"`,
`round` 4 and 5 give `round 4 of 5`, `round 5 of 5`, each with the escalate line.

C6: PASS at 9266ed6 (`rep`, stack batch; ask A-1 the repair ask at 10:00, A-2 an unrelated one).
```
10:05 order add --note <folder> --repair --epoch 1             -> exit 1: `order add --repair --epoch` needs --asked <A-k>: ask the Site Manager first (...); with no answer in 20 minutes, `order add ...`
10:05 ... --asked A-9                                           -> exit 2: unknown ask A-9: ask the Site Manager first (...)
10:05 ... --asked A-2                                           -> exit 2: not the repair ask of repair-the-lint-check: A-2: ...
10:05 ... --asked A-1                                           -> exit 2: A-1: the Site Manager has 15 more minute(s) to answer; keep filling slots: `next --epoch` names the command once the wait is over
10:19 ... --asked A-1                                           -> exit 2: ... 1 more minute(s) ...
probe: batch.json and events.jsonl identical after the refusals: True
10:21 ... --asked A-1                                           -> exit 0: added CR-104, queued, first in the order: it starts on the default branch
event: {'actor': 'foreman', 'kind': 'order', 'order_kind': 'add', 'asked': 'A-1'}
```

C7: PASS at 9266ed6 (`rep`, `ans-no`, `ans-yes`).
```
rep     10:19 next --epoch 1  -> no repair line
rep     10:21 next --epoch 1  -> due: A-1 has had no answer for 20 minutes: `order add --note repair-the-lint-check --repair --asked A-1 --epoch 1`, take it in the first free slot, then tell the user (`help repair-cr`)
ans-no  10:05 order note CR-101 --note "repair: no, I am asking the user"  ; 10:30 next -> no repair line
ans-yes 10:05 order add --note <folder> --repair                           ; 10:30 next -> no repair line (offers CR-104)
```

C8: PASS at 9266ed6 (`rep`). CR-101, 102, 103 working in a stack; order before 101:1, 102:2,
103:3, after 104:1, 101:2, 102:3, 103:4.
```
chantier next --epoch 1          -> due: a free slot (3 of 4 held): take now, ... CR-104 (`take CR-104 --epoch 1`)
chantier take CR-104 --epoch 1   -> worktree: ... branch chantier/batch-01/cr-104-repair-the-lint-check base origin/main
```

C9: PASS at 9266ed6 (`rep`); record unchanged.
```
chantier order rounds CR-101 --note 9 --epoch 1        -> exit 1
chantier order drop CR-101 --note trash --epoch 1      -> exit 1
chantier order add --note <folder> --epoch 1           -> exit 1
each: error: only `order merged`, `order add --fix-for`, `order add --repair` and `order slots` (one more, then back) take --epoch: the rest is the user's
```

C10: PASS at 9266ed6 (`ch`, `chain.out`; `order after CR-102 --note CR-101`). The rule reads the
batch's events only (`rails_proven.proven(d, events)`); no forge was reachable.
```
verdict CR-101 VERIFIED + note "r1 inspector approved at d5dae65"
  status -> CR-102 queued ... | -            next -> due: ... take now ... CR-102
clean rebase onto a moved main, ship CR-101   -> carried: verdict from 271c3b7 (clean rebase onto main); head e7bffcb
  status -> CR-102 queued ... | -            next -> CR-102 offered
handback CR-101 blocked question: which one?  -> CR-102 still offered
take CR-102 --epoch 1                         -> exit 0: branch chantier/batch-01/cr-102-chained base chantier/batch-01/cr-101-base
```

C11: PASS at 9266ed6 (`ch`, `ap-park`, `ap-hold`, `ap-handover`, `ap-cancel`). In each state below
`status` shows the wait, `next` does not offer CR-102, and `take CR-102` exits 2 with
`error: CR-102 waits for CR-101 <word>: it starts once each is approved and verified at its pushed head, handed back ready, or merged`.

| State of CR-101 | `<word>` |
| --- | --- |
| shipped, no verdict, no approval | working |
| approval note, no verdict | working |
| later `NOT VERIFIED` | working |
| a new head pushed and shipped, not carried (`off: the verdict VERIFIED at d5dae65 does not carry`) | working |
| after `round` 2 | working |
| `VERIFIED` with round 1's approval only (approval missing) | working |
| parked (`park CR-101 --wait "answer=which one"`) | parked |
| held (`order hold CR-101`) | held |
| handed over (`order handover CR-101`) | blocked |
| cancelled (`order drop`, then `cancel CR-101 --epoch 1`) | cancelled |

C12: PASS at 9266ed6 (`rel`, `release.out`): CR-101 verified and approved, a release CR-103 after it.
```
chantier status                  -> CR-103 queued ... release | waits for CR-101 working ; CR-102 takeable
chantier take CR-103 --epoch 1   -> exit 2: error: CR-103 waits for CR-101 working: it starts once each is handed back ready or merged
```

C13: PASS at 9266ed6.
```
foreman.md:18       - A check red on several PRs or a small fix: your repair CR (`help repair-cr`).
site-manager.md:14  5. A `question batch repair` ask: yes or no (`help repair-cr`).
topics/chain.md:5   `take` refuses a queued CR until each CR of its `after` is approved and verified at its pushed head (its CI not read), handed back ready or merged, ...
concepts.md:152     - a round above `max_rounds`, any failure: two such rounds are automatic (more only with the user's `order rounds`), and the CR's Driver, told by `round`'s `escalate:` line, starts each one's Coder on the escalation model, with no order.
topics/repair-cr.md:9  5. No answer within 20 minutes, read or not: the Foreman runs `$CHANTIER order add --note <folder> --repair --asked A-<k> --epoch <n>` (`next` prints the line then).
git grep -n -i -E 'rounds[- ]exception' -- skills/chantier/references skills/chantier/roles.yaml docs   -> no match (exit 1)
chantier help rounds-exception   -> exit 2: error: no topic or command: rounds-exception; ...
chantier help repair-cr          -> prints the topic; its `file` then `triage <folder> --ready` run as written
docs/protective-rules.md:205 D25: each of its two quotes, grep -c -F in concepts.md -> 1 and 1
```
Also seen: `host ask-questions` on claude, copilot and t3code limits the Site Manager of a running
batch to asking in text, no question form.

C14: PASS at 9266ed6.
```
git show <sha>:skills/chantier/references/<card> | wc -w
4b79d1d  foreman.md 1066  site-manager.md 1635  = 2701
9266ed6  foreman.md 1066  site-manager.md 1617  = 2683
```
`pr-body.md` gives both counts (1066 before and after; 2701 before, 2683 after).

C15: PASS at 9266ed6. The Driver's long gate (`gates/20261231-173902.log`), unit `stack`,
353/353 checks; its transcript `stack-github.md`, "12-night. Nobody answers":
```
- [x] round 4 starts with no order, its Coder on the escalation model
- [x] the chained CR waits while the one below is not proven
- [x] the repair add waits for the Site Manager's answer
- [x] `next` prints the Foreman's own add once nobody answered
- [x] the repair CR is added below the others and starts
- [x] the chained CR starts above the verified one, its CI red and itself not handed back
```

C16: PASS at 9266ed6. Not run by me.
```
gates/20261231-173902.log line 1: gate CR-707 branch chantier/batch-38/cr-707-... head 9266ed68cc5d19af58185f6aa9149bcca5f454b8
  $ just scenario ; last line: result: pass at 9266ed68cc5d19af58185f6aa9149bcca5f454b8 (5 units over budget in time, a warning)
chantier handoff CR-707 -> [x] long gate passed
gh pr checks 771 (run 53001181250, headSha 9266ed68...):
  just check (ubuntu-latest) pass ; (windows-latest, 1/2) pass ; (windows-latest, 2/2) pass
  just scenario (ubuntu-latest) pass ; just eval-dry-run (ubuntu-latest) pass ; (windows-latest) pass
```

C-autonomy: PASS at 9266ed6.
```
foreman.md:5       Never stop for a minor decision: a batch-delivering step that can be undone is decided, recorded, told in the next report, never asked. Merging, publishing, dropping, deleting and the floor stay the user's. An extra round runs unasked; a draft PR lacking a slot gets one more (`order slots --note <slots+1> --epoch <n>`, then back).
site-manager.md:17 (same rule) ... The Chantier Board down: restart it as it listened (`$CHANTIER board --restart --seat <id>`, last `--host`, `--port`) and say so.
```
No other text of the steering cards asks the user for slots or an extra round. The slot command
behaves as the card says (`slots`, one slot):
```
order slots --note 3 --epoch 1  -> exit 2: you may only raise by one
order slots --note 2 --epoch 1  -> slots 2
order slots --note 3 --epoch 1  -> exit 2: your raise stands: put it back first
order slots --note 1 --epoch 1  -> slots 1
order slots --note 0 --epoch 1  -> exit 2 ; user's `order slots --note 0` -> slots 0 ; then --note 1 --epoch 1 -> exit 2: 0 slots is a hold, which only the user lifts
```
The Board restart itself was not run (the rule is card text; the extra round is M7).

## Matrix

M1: PASS. claude, shipped list. `brief coder` after rounds 4 and 5:
`agent: chantier:coder`, `escalation: opus (claude-opus-5-6, Claude Opus 5.6)`; round 6 exit 5.

M2: PASS. copilot, shipped list. `agent: chantier-coder`,
`escalation: claude-opus-5.6 (claude-opus-5.6, Claude Opus 5.6) (generic)` at rounds 4 and 5.

M3: PASS. t3code, shipped list, `--offered` p/claude-sonnet-5-6, p/claude-opus-5-6,
p/gemini-4-neon, p/gpt-6.2-astra: `escalation: p/claude-opus-5-6 next=p/gemini-4-neon, p/gpt-6.2-astra`.

M4: PASS. t3code, `chantier.yaml` `escalation: [gemini-4-neon, gpt-6.2-astra]`. gemini not offered:
`escalation: p/gpt-6.2-astra skipped=gemini-4-neon (not offered)`; offered:
`escalation: p/gemini-4-neon next=p/gpt-6.2-astra`.

M5: PASS. copilot, `chantier.yaml` `agent: mine` (no escalation list). `round` 4 and 5 run;
`brief coder` prints `agent: mine` and no `escalation:` line. The note is the Driver's, by
`concepts.md:159`: "No escalation at all (no `escalation:` line in the start block; ...): the
trigger takes its usual route, the note says `no escalation on this host`".

M6: PASS. t3code, only p/claude-sonnet-5-6 offered:
`escalation: none of its models is available: claude-opus-5-6, gemini-4-neon, gpt-6.2-astra`;
`handback CR-101 blocked question: coder escalation: no model can start: ...` ->
status `CR-101 blocked r4/5 ... step: waits for the user`; `next` -> `nothing due: wait`.

M7: PASS. `max_rounds` 2 (set in the scratch record; no command sets it). `round 1 of 4`, `2 of 4`
without the line; `3 of 4`, `4 of 4` with `escalate:` and `escalation: opus`; fifth exit 5,
`round limit 4 reached`.

## Seen on the Board and the diagrams

The change can be seen; pairs in `verifier/evidence/` (`before-after.md`). Board batch page: round
bars and labels `round 0/3, 2/3, 1/3` before, `0/5, 2/5, 1/5` after. `cr-lifecycle.svg`: `(<= 3)`
to `(<= 5)`; `cr-lifecycle-simple.svg`: `<= 3 rounds` to `<= 5 rounds`. All six images opened: the
change is visible; no user name, no home folder.

## Seen, not a failed claim (for the Driver and the Foreman)

- Between `order drop CR-101 --note trash` (a working, verified, approved CR) and its
  `cancel CR-101`, `status` shows no wait for CR-102, `next` offers it and `take CR-102` stacks it
  on the dropped CR's branch. The specification does not list this state among the unmet ones; the
  base code never met a working CR. The window closes at `cancel`.
- Code read, not run: the idle-slot replay (`core/idle_slots.py::_met`) does not look at
  `carries`, so for a verified CR carrying a departed CR's changes it could count its waiter as
  takeable while `take` refuses. It did not look at it for a `ready` CR before this change either.
- `order rounds CR-101 --note 4` answers `CR-101: up to 4 rounds` while the limit stays 5.
- With no escalation list, `round` still prints the `escalate:` line (M5); `pr-body.md` says so.
- `pr-body.md`'s test plan names `ee65cff` and `ef1440e`, not this head (the description is not
  judged in a full pass).
