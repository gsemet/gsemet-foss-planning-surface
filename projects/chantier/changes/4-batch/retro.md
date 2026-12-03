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
