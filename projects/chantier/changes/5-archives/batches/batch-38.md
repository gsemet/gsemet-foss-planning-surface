# batch-38

Opened 2026-12-28T09:47:22Z, closed 2027-01-01T14:16:03Z, stack, steered by Foreman, no budget, final cost at least $184.99. [batch-38.json](batch-38.json)

## Completion

| CR | Subject | Result | PR | Rounds | Cost |
| --- | --- | --- | --- | ---: | ---: |
| [CR-699](../261228-1721-699-workers-wait-in-slices/) | Workers wait for a long command in slices, so their cache stays warm | merged | https://github.com/gsemet/chantier/pull/761 | 2 | at least $7.30 |
| [CR-701](../261228-1947-701-dashboard-orchestration-cost-share-over-/) | Dashboard chart of the orchestration share per batch | merged | https://github.com/gsemet/chantier/pull/763 | 2 | at least $6.27 |
| [CR-703](../261229-0859-703-a-batch-s-host-cannot-change-claude-desk/) | Resume a batch on another host | merged | https://github.com/gsemet/chantier/pull/766 | 3 | at least $13.63 |
| [CR-706](../261231-1455-706-surface-chief-of-staff/) | Rename the per-project Chief of Staff to Site Manager | merged | https://github.com/gsemet/chantier/pull/769 | 2 | at least $14.80 |
| [CR-709](../261231-1358-709-red-main-archive-glob/) | Fix the time-dependent test that turns main red | merged | https://github.com/gsemet/chantier/pull/770 | 1 | at least $4.23 |
| [CR-700](../261228-1456-700-board-takes-one-full-core/) | Bring an idle Board near zero CPU and keep it listening | merged | https://github.com/gsemet/chantier/pull/762 | 2 | at least $10.02 |
| [CR-702](../261228-2047-702-session-declares-batch-progress-link/) | On T3 Code, a session declares its batch's progress link | merged | https://github.com/gsemet/chantier/pull/764 | 2 | at least $10.61 |
| [CR-704](../261229-0859-704-batches-narrow-least-zoom/) | Readable narrow Batches page, opened at the least zoom | merged | https://github.com/gsemet/chantier/pull/765 | 2 | at least $11.48 |
| [CR-707](../261231-1732-707-foreman-unblocks-on-its-own/) | The Foreman keeps the batch moving while a question waits | merged | https://github.com/gsemet/chantier/pull/771 | 4 | at least $21.86 |
| [CR-705](../261231-1059-705-card-shows-environment/) | Show on a card the machine its change request runs on | merged | https://github.com/gsemet/chantier/pull/768 | 5 | at least $12.35 |
| [CR-708](../270101-0101-708-surface-chief-of-staff-role/) | A multi-project Chief of Staff with its surface watch | merged | https://github.com/gsemet/chantier/pull/773 | 4 | at least $29.51 |
| [CR-710](../261231-1956-710-batch-view-column-head-stays-in-sight/) | Batch view: the column head stays in sight while the page scrolls | merged | https://github.com/gsemet/chantier/pull/772 | 2 | at least $12.75 |
| [CR-711](../270101-1250-711-release-v0-21-0/) | Release v0.21.0 | merged | - | 0 | at least $2.85 |

## Cost

- Total: at least $184.99, no budget; mediacenter, figures of 11:49; unknown: an agent's thread: not in T3 Code's store
- Foreman $26.10 (not measured), Drivers at least $30.08 (not measured), workers $128.81 (not measured)
- Most: CR-708 at least $29.51, CR-707 at least $21.86, CR-706 at least $14.80
- Foreman: 387 wakes, context 165,685 tokens on average, 266,838 at its peak
- Driver T3 Code task with its workers: at least $158.89 (5017 calls; mediacenter, figures of 11:49; unknown: an agent's thread: not in T3 Code's store)
- Site Manager, steering the batch (outside the budget): $21.04 since the batch opened (669 calls)
- Site Manager, grill and specifications with the user (outside the budget): $39.53 since the batch opened (533 calls, 15 spec-writers, 5 spec critics)
- Site Manager, whole session: $149.39, context 88,431 tokens; compactions: not measured on this host
- Not counted: compaction calls, which leave no record (about $0.12 each)

## Retro

No retro was written.
