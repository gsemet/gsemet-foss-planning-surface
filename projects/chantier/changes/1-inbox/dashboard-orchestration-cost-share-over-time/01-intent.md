# A dashboard chart of the orchestration cost share over time

The user's request (2026-12-27), verbatim: "Dans le dashboard, tu peux rajouter un graph sur l'évolution du % de cout d'orchestration"

Wanted: the Board's dashboard shows how the share of spend that goes to orchestration evolves over time.

Already there: `chantier cost --by role` prints "Orchestration (Foreman + CR Drivers): N% of the batch's spend" (28% for batch-37).

To settle at the grill: the point of each measure (a batch, a CR, a day); whether the Chief of Staff, outside the budget, counts. Related: [reporting-independent-of-orchestration](../../2-backlog/P1/reporting-independent-of-orchestration/01-intent.md) asks a board that knows no topology, so this share must not tie the web UI to role names. Not grilled.
