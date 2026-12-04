# Retro: batch-33

## 2026-12-03: CR-516, CR-517, CR-518, CR-519, CR-520, CR-521, CR-524, CR-527, CR-528, CR-529, CR-530, CR-531, CR-532, CR-533, CR-534, CR-535, CR-536, CR-537, CR-538, CR-539, CR-540, CR-541, CR-542, CR-543, CR-544, CR-545, CR-546, CR-547, CR-548, CR-549, CR-550, CR-551, CR-552, CR-553, CR-554, CR-555, CR-556, CR-557, CR-558, CR-559, CR-560, CR-561, CR-562

- [chantier] The Verifier's description pass came back NOT VERIFIED on 12 delivered CRs (CR-535, 539, 548, 553-560, 562; 15 passes) for PR-body sentences, role words or internal wording, each costing a body fix and another pass: the Driver writes each Summary, Impacts and Test plan sentence from its evidence and checks the body's wording rules before posting it.
  - home: card line
  - count: 15 passes on 12 CRs
  - why not code: a judgement on prose
- [chantier] In a stack batch a CR learns the base it must sit on only when `ship` refuses, after its check, CI and long gate ran on the old base, which then run again: the Driver is told the chain base before its first push, and `gate` says when the head is not on it.
  - home: next: or state line
  - count: 3 CRs (CR-516, CR-561, CR-562)
  - why not code: it is code
- [project] The local Windows long gate went red in `commands/gate.py:_finish` with FileNotFoundError when a cancel moves the CR folder before the gate's last log line: `_finish` tolerates the moved folder.
  - home: CLI
  - count: 1 red gate and its rerun (CR-554)
  - why not code: it is code
- [project] The surface-board check "another session's seat take ends A's watcher" failed twice on an extra "forge check not made ... connection refused" line, in code the CR did not change: the check, or the watcher, handles a board that has stopped.
  - home: CLI
  - count: 2 red gates (CR-561)
  - why not code: it is code
- [project] CR-561 changed what `order merged` does and the scenario's direct unit failed only at the long gate: 3 of 3 rounds used, an ask for a 4th, and CR-562 stacked on it red too: a CR that changes an end-of-batch command runs the scenario units that exercise it within its round.
  - home: card line
  - count: 1 extra round, 1 ask (A-13), 2 CRs red
  - why not code: which units a change touches is a judgement

(critic: kept 5, dropped 7)

## 2026-12-03: CR-563, CR-564, CR-565, CR-566, CR-567, CR-568, CR-569, CR-570, CR-571

- [chantier] A stack top whose local long gate was only carried from a head without the CR below was shown `passed`, and the stack-ready ask went out on it although the project's AGENTS.md asks a real run at the top's head: when a project rule asks the top a local run, `status` and `next` say it is still owed while the pass is carried across a new CR below.
  - evidence: events.jsonl 3490 (ask A-19), 3491 (take stack 19), 3494 (gate CR-571 pass b0ee214); 3-done/571-*/work/gates/20261203-162208.log
  - home: next: or state line
  - count: 1 ask held by the Chief of Staff, 1 extra stack driver and gate run
  - why not code: it is code
- [chantier] Drivers hand back with `--no-gate`, citing AGENTS.md's sentence on the pipeline job, for a CR that owes the local Windows run, or on CRs "to stack above" that never did: CR-571 was taken back for a second Driver, and CR-566 merged with no full local Windows long gate. `handback` and `judge` say the local run is owed unless a CR stands above it in a forge stack.
  - evidence: events.jsonl 3399 (CR-571 hand-back), 3405 (take CR-571); STATUS.md and `status`, CR-566 line (long gate exempt)
  - home: refusal
  - count: 2 CRs
  - why not code: it is code
- [chantier] A stack driver passes its stack lease to a CR's `ship` or `gate`, is told `claim lost … stop now`, and goes on after judging by itself that its own lease is live: the refusal says the lease number is the stack's and names the form to run.
  - evidence: events.jsonl 2952, 3487, 3499
  - home: refusal
  - count: 3 times (leases 13, 18, 19)
  - why not code: it is code
- [chantier] `help ci` tells a Driver to wait with `gh pr checks --watch`, which T3 Code forbids a delegated child: CR-566's Driver recorded a pipeline wait and ended, and the Foreman had to wake it. The T3 Code host row says how a Driver waits for CI.
  - evidence: events.jsonl 3245, 3285 (wait w1 on CR-566)
  - home: help topic
  - count: 1 CR
  - why not code: the host's wait rule is text the Driver reads

(critic: kept 4, dropped 5)

## 2026-12-04: CR-572, CR-573, CR-574, CR-575, CR-576, CR-577, CR-578, CR-579

- [chantier] The owner's goal was one stack ready to merge, and the stack was asked as partial stacks four times before it was complete (A-22 to A-25), then complete twice (A-26, A-27, after take-backs): when the owner's order names one whole stack, `next` holds the partial stack-ready ask.
  - evidence: events.jsonl 3833, 3904, 3991, 4093, 4221, 4370
  - home: next: or state line
  - count: 4 partial asks
  - why not code: it is code
- [chantier] That CR-576's effort setting did not reach the workers (they ran at medium) was found only by the closing eval after the stack had been asked ready, costing rounds 4 and 5: a CR whose goal is a start setting of a host proves it, before ready, from a real start's recorded effort.
  - evidence: events.jsonl 4221 (A-26), 4249; PR 578 (eval run 9 report); 3-done/576-*/work
  - home: card line
  - count: 1 CR, 2 extra rounds
  - why not code: what proves a setting depends on the CR

(critic: kept 2, dropped 5)

## 2026-12-04: CR-524 (release v0.16.0)

- [chantier] The release CR took seven Release driver starts (leases 2 to 8): each approval, CI wait, merge and tag ends the Driver and starts a new one that reads the CR again; on a host that can resume a subagent, a release step resumes the same Driver.
  - evidence: events.jsonl 4405, 4426, 4450, 4461; cost of CR-524, $2.54 before this run and $6.22 or more after
  - home: help topic
  - count: 6 starts in this run
  - why not code: how a host resumes a Driver is a host row and the card
- [chantier] `note`, `log`, `handoff` and `asks` refuse `--epoch`, which the other steering commands require, so the Foreman got usage errors and one note was not recorded until run again: accept `--epoch` on every command a steering session runs.
  - evidence: CLI usage error "unrecognized arguments: --epoch 3" in this session
  - home: CLI
  - count: 4 calls on 2026-12-04
  - why not code: it is code

(critic: kept 2, dropped 4)
