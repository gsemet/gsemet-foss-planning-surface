# batch-34

Opened 2026-12-08T17:17:25Z, closed 2026-12-10T09:20:30Z, stack, steered by Foreman, no budget, final cost at least $240.19. [batch-34.json](batch-34.json)

## Completion

| CR | Subject | Result | PR | Rounds | Cost |
| --- | --- | --- | --- | ---: | ---: |
| [CR-581](../261208-2024-581-foreman-model-without-asking/) | No other model without the user's yes; Sonnet medium for the Foreman | merged | https://github.com/gsemet/chantier/pull/584 | 2 | at least $10.75 |
| [CR-583](../261208-2311-583-diagrams-retro-loop/) | Docs diagrams: draw the retro loop with its critic, and fill the gaps | merged | https://github.com/gsemet/chantier/pull/588 | 3 | at least $14.77 |
| [CR-585](../261209-0644-585-ci-shards/) | Split the Windows and macOS CI checks into two shards each | merged | https://github.com/gsemet/chantier/pull/586 | 2 | at least $8.23 |
| [CR-588](../261209-0911-588-ci-is-the-gate/) | Let CI be the pre-push gate, with a Windows dry-run job | merged | https://github.com/gsemet/chantier/pull/595 | 2 | at least $4.49 |
| [CR-589](../261209-1002-589-models-command-and-editor/) | chantier models command and the board's model list editor | merged | https://github.com/gsemet/chantier/pull/599 | 3 | at least $12.35 |
| [CR-590](../261209-1224-590-close-no-pr-cr/) | Finish a CR that opens no PR, and archive it with its justification | merged | https://github.com/gsemet/chantier/pull/607 | 3 | at least $44.08 |
| [CR-582](../261208-2024-582-retro-a-very-critical-strong-model-revie/) | Retro: a very critical review keeps only what matters | merged | https://github.com/gsemet/chantier/pull/583 | 2 | at least $3.64 |
| [CR-584](../261209-0911-584-model-lists-per-role/) | Model lists per role: Claude first, Gemini and OpenAI alternatives | merged | https://github.com/gsemet/chantier/pull/593 | 3 | at least $26.90 |
| [CR-586](../261208-2311-586-targeted-tests/) | Workers test what they changed; the whole suite runs before the push | merged | https://github.com/gsemet/chantier/pull/587 | 1 | at least $4.23 |
| [CR-587](../261209-0644-587-worker-dry-run/) | Leave the eval dry run to the Driver's pre-push run and to CI | merged | https://github.com/gsemet/chantier/pull/589 | 2 | at least $4.25 |
| [CR-593](../261209-1052-593-batch-timeline-view/) | Add a timeline view of agents and steps to the Batch page | merged | https://github.com/gsemet/chantier/pull/600 | 3 | at least $8.27 |
| [CR-594](../261209-1346-594-stack-base-known-late/) | A stacked CR is told its chain base before it pays checks on another | merged | https://github.com/gsemet/chantier/pull/603 | 1 | at least $10.13 |
| [CR-591](../261209-0911-591-flaky-seat-take-watcher-ci-case/) | Stop two timing flakes in the surface-board scenario | merged | https://github.com/gsemet/chantier/pull/592 | 1 | at least $5.98 |
| [CR-596](../261209-1346-596-continuous-stack/) | Ask to merge a stack's first ready PR at once (continuous-stack) | merged | https://github.com/gsemet/chantier/pull/606 | 1 | at least $4.09 |
| [CR-592](../261209-0911-592-foreman-skips-project-rules-and-audit-c9/) | Have the Foreman read the project rules; fix the audit's --help alarm | merged | https://github.com/gsemet/chantier/pull/597 | 3 | at least $7.78 |
| [CR-597](../261209-1600-597-stack-delivery-final-one-merge-ask-at-th/) | Stack delivery 'final': one merge ask at the end, opt-in | merged | https://github.com/gsemet/chantier/pull/609 | 2 | at least $7.03 |
| [CR-595](../261209-1002-595-pr-body-outside-reader/) | The PR body is written for an outside reader from the first draft | merged | https://github.com/gsemet/chantier/pull/605 | 1 | at least $1.77 |
| [CR-580](../261209-1811-580-cr-dev-speed/) | Study: where a CR's time goes from the go to ready, then levers | done | - | 4 | at least $16.33 |
| [CR-598](../261209-1855-598-pull-requests-carry-screenshots-a-screen/) | PRs show before and after screenshots of what they change | merged | https://github.com/gsemet/chantier/pull/610 | 4 | at least $4.93 |
| [CR-599](../261210-0717-599-release-v0-17-0/) | Release v0.17.0: release commit ready, long gate passed | merged | https://github.com/gsemet/chantier/pull/612 | 0 | at least $3.22 |
| [CR-600](../261210-0918-600-release-gate-blocks-stacked-version-pr/) | Release branch push and PR, images included, need no go | merged | https://github.com/gsemet/chantier/pull/613 | 3 | at least $5.27 |

- CR-580 done with no PR, "A-11 ok". Findings: findings and ranked program in work/verify.md and the CR folder's work/; study opens no PR, nothing committed; verdict: VERIFIED

## Cost

- Total: at least $240.19, no budget; unknown: a worker's thread: provider antigravity: no transcript chantier reads
- Foreman $19.60 (not measured), Drivers $51.68 (not measured), workers at least $168.91 (not measured)
- Most: CR-590 at least $44.08, CR-584 at least $26.90, CR-580 at least $16.33
- Foreman: 258 wakes, context 171,714 tokens on average, 266,815 at its peak
- Driver T3 Code task with its workers: at least $220.59 (5865 calls; unknown: a worker's thread: provider antigravity: no transcript chantier reads)
- Chief of Staff, steering the batch (outside the budget): $10.07 since the batch opened (408 calls)
- Chief of Staff, grill and specifications with the user (outside the budget): $15.36 since the batch opened (426 calls, 0 spec-writers, 0 spec critics)
- Chief of Staff, whole session: $26.31, context 171,307 tokens; compactions: not measured on this host
- Not counted: compaction calls, which leave no record (about $0.12 each)

## Retro

## 2026-12-09: CR-580, CR-581, CR-582, CR-583, CR-584, CR-585, CR-586, CR-587, CR-588, CR-589, CR-590, CR-591, CR-592, CR-593, CR-594, CR-595, CR-596, CR-597, CR-598

- [project] A card edit selects neither byte-figure test in the fast gate (`scripts/changed_tests.py` reads Python imports only), so `test_brief_bytes.py`'s figures (qa-driver 3445 over 3_400, demo-explorer 2919 over 2_900) go red in CI after a card change: one round each for CR-584 and CR-598, CR-591 blocked, A-14 open 3 h, 1 of CR-598's 4 rounds: select the byte-figure tests when a card changes, or derive the figures from the cards.
  - home: test or rule
  - count: 3 CRs
  - why not code: the fast gate's test selection could read card paths, not only Python imports
  - evidence: CR-598 work/ci-job-148397866183.log; ask A-14 (event 1587); CR-584 and CR-591 notes
  (critic: kept 1, dropped 8)

## 2026-12-10: CR-598, CR-599

- nothing worth changing (critic: 3 points dropped)

## 2026-12-10: CR-600

- nothing worth changing (critic: 1 point dropped)

Release retro: ../261210-0717-599-release-v0-17-0/work/retro.md
