# Retro: batch-32

## 2026-12-01: CR-515, CR-516, CR-517, CR-518, CR-519, CR-520, CR-521, CR-522, CR-523, CR-524, CR-525, CR-526

- [chantier] 23 of 223 timed Driver calls came after the cache expired, and cache writes are 67% of the Drivers' $10.96: give Drivers the 1-hour cache lifetime, or keep a Driver's wait under 5 minutes.
  - home: CLI
  - count: 23 calls
  - why not code: a host setting
- [chantier] The Verifier's description pass came back NOT VERIFIED on 3 of the 5 delivered CRs, each on a sentence of the PR body that did not hold (CR-522: what the screenshot shows; CR-525: a statement about the earlier code; CR-526: "new tests fail on the previous code" while four pass): the Driver cites the evidence of each Summary, Impacts and Test plan sentence as it writes it.
  - home: card line
  - count: 3
  - why not code: a judgement on prose
- [chantier] Two sibling specifications left a protective rule without a home (CR-516 and CR-517, line N1 of docs/protective-rules.md), found mid-build (a `blocked` message and ask A-5): CRs split from one change are checked together by the Spec critic.
  - home: card line
  - count: 1
  - why not code: a judgement of the specification

(critic: kept 3, dropped 14)
