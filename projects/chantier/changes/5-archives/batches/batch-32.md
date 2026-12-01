# batch-32

Opened 2026-11-27T09:54:58Z, closed 2026-12-01T18:37:20Z, stack, steered by Foreman, no budget, final cost $64.82. [batch-32.json](batch-32.json)

## Completion

| CR | Subject | Result | PR | Rounds | Cost |
| --- | --- | --- | --- | ---: | ---: |
| [CR-515](../261201-0625-515-cards-inventory-last-reading/) | Read the open inventory rows once more, then remove the inventory | merged | https://github.com/gsemet/chantier/pull/491 | 2 | $28.95 |
| CR-516 | Delete the Chief of Staff side's dead help pages, rules moved first | dropped | - | 1 | $1.01 |
| CR-517 | Delete the dead help pages of the Foreman, Driver and host side | dropped | - | 1 | $1.02 |
| CR-518 | Delete the help topics that only print other topics' pages again | dropped | - | 0 | - |
| CR-519 | Join every -pN page set into one page per theme | dropped | - | 0 | - |
| CR-520 | Brief names host rows instead of printing them, so sessions boot lighter | dropped | - | 0 | - |
| CR-521 | Group chantier --help and list each role's commands in help | dropped | - | 0 | - |
| [CR-522](../261127-1404-522-tui-resize-columns/) | TUI: wider default columns in live, narrowed on a small terminal | merged | https://github.com/gsemet/chantier/pull/490 | 1 | $7.23 |
| [CR-523](../261201-0625-523-tui-mouse-resize/) | TUI: resize live's main columns with the mouse and keep the widths | merged | https://github.com/gsemet/chantier/pull/492 | 2 | $14.39 |
| CR-524 | Release chantier v0.16.0: the card cleanup and the live view | dropped | - | 0 | - |
| [CR-525](../261201-1622-525-any-cr-leaves-a-batch/) | Any CR can leave a batch, and a batch can hold several releases | merged | https://github.com/gsemet/chantier/pull/494 | 2 | - |
| [CR-526](../261201-1743-526-t3-watcher-through-monitor/) | On T3 Code, the watcher streams through Monitor and a task keeps it | merged | https://github.com/gsemet/chantier/pull/495 | 3 | - |

## Cost

- Total: $64.82, no budget
- Foreman $12.22 (19%), Drivers $10.96 (17%), workers $41.64 (64%)
- Most: CR-515 $28.95, CR-523 $14.39, CR-522 $7.23
- Foreman: 47 wakes, context 182,121 tokens on average, 267,254 at its peak
- Driver chantier:cr-driver with its workers: $52.60 (1229 calls)
- Chief of Staff, steering the batch (outside the budget): unknown (Chief of staff transcript not found: C:\Users\gaeta\.claude\projects\C--Users-gaeta-Projets-gsemet-foss-planning-surface\cb74b05b-7c7d-4397-b59b-4a0745847cf1.jsonl)
- Chief of Staff, grill and specifications with the user (outside the budget): unknown (Chief of staff transcript not found: C:\Users\gaeta\.claude\projects\C--Users-gaeta-Projets-gsemet-foss-planning-surface\cb74b05b-7c7d-4397-b59b-4a0745847cf1.jsonl)
- Chief of Staff, whole session: unknown (Chief of staff transcript not found: C:\Users\gaeta\.claude\projects\C--Users-gaeta-Projets-gsemet-foss-planning-surface\cb74b05b-7c7d-4397-b59b-4a0745847cf1.jsonl)
- Not counted: compaction calls, which leave no record (about $0.12 each)

## Retro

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
