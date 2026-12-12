# Answers

Short name: `cost-shares`

1. cost-shares-Q1: **What "orchestration" is.** The user's words: "C'est le foreman, les CR drivers qui pilotent des sous agents. Attention le QA driver non ou l'expériment driver même s'ils peuvent appeler des sous agents d'exploration". So orchestration = the Foreman and the CR Drivers (which drive sub-agents). The QA driver and the study ("experiment") driver are NOT in it, even though they may start exploration sub-agents.
2. cost-shares-Q2: **The Chief of Staff's share.** A. Both outside-the-budget lines together (steering the batch + grill and specifications), as a percentage of the batch's spend.
3. cost-shares-Q3: **The trend.** A. Against the previous closed batch ("+2 points since batch-34").
4. cost-shares-Q4: **Where.** The cost receipt, the top of the Costs page, and the Home. Not the Batch page.

Settled by the Chief of Staff (not asked): colours (a rising share is overhead, red; falling, green); with no previous closed batch, or a share that cannot be told, no trend is shown and a share not measured says "not measured", never 0; the layout.
- Destination: running (paused) batch batch-35, after phone-views and costs-badge (cost-shares, grilled-enough: B).
Spec critic: yes (the Driver roles must be told apart from the record; a wrong share would mislead).

Settled by the Chief of Staff after the spec-writer's open questions (no question to the user; each reads the user's cost-shares-Q1: the Foreman and the CR Drivers that drive sub-agents, not the QA or study driver):
- cost-shares-S1: the release driver counts as orchestration (it is the Driver of a release CR, which drives its sub-agents).
- cost-shares-S2: the stack driver counts (it drives the conflict resolvers and the restack of the CRs).
- cost-shares-S3: agents not tied to a CR on T3 Code (their spend may hold a Driver's): when any spent money, the share reads "at least N %" (the project's floor wording, "au moins"), with the cause in its tooltip; with none, a plain "N %". Never "not measured" when a figure can be given.
- cost-shares-S4: in direct mode the Chief of Staff's steering inside the batch counts in orchestration, and the line then reads "steering + CR Drivers"; the Chief of Staff's own share is then only its lines outside the budget.
- cost-shares-S5: the Foreman's own sub-agents stay in orchestration, as in today's ratio; only workers are out.

Settled by the Chief of Staff after the spec-writer's second open questions (no question to the user):
- cost-shares-S6: when a share is a lower bound, the trend is still shown in points, marked as a lower bound in its tooltip (as the spec reads); the user wants the trend, and batch-35's own share will be a lower bound on T3 Code.
- cost-shares-S7: the Chief of Staff's share reads "at least N %" when one of its lines outside the budget has calls not priced and the batch total is fully priced (as the spec reads).

5. cost-shares-Q5: **No trend in batch-35?** A. Accepted. batch-34's total is a floor (one worker thread on another provider was not read), so both its shares are "not measured" and no trend shows before batch-36; the spec says so.
6. cost-shares-Q6: **With no receipt computed yet (a paused batch after a board restart).** B. A dash with "not computed yet", distinct from "not measured".

Settled by the Chief of Staff after the spec critic (no question to the user):
- cost-shares-S8: which Driver roles count as orchestration (CR, release and stack in; QA and study out) is role data in `roles.yaml` (the CLI reads roles as data), not a new exception in AGENTS.md.
- The critic's points 3, 4 and 5 are fixes for the writer: `outside.steering` being `None` counts as zero (a direct batch), a part of the Chief of Staff's thread not read on T3 Code makes its share a floor, and the spec lists the tests, the scenario line, the cards and docs that quote the old wording.
