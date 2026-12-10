Short name: `diagrams`

The request (the user's words, 2026-12-08): « Rajoute une CR tout de suite qui est de mettre à jour les svg avec la boucle de rétro action avec les rétro critic et peut être d’autres mise à jour comme ça ».

1. diagrams-Q1: **Scope.** A: audit every diagram against what chantier does today and what batch-34 adds (the retro critic's very critical review of CR-582, the model lists per role, the Foreman's model), then fix what is missing.
2. diagrams-Q2: **Destination.** A: the running batch batch-34.

Dependencies: this CR waits for no other CR; what batch-34 adds is read from those CRs' specifications.

Spec critic: no, documentation only.

Destination: running batch batch-34.

3. diagrams-Q3: **A batch-34 change not merged when this PR is ready.** B: it is not drawn, and is listed in the PR's known gaps (2026-12-08). It supersedes "what batch-34 adds is read from those CRs' specifications": no diagram shows behaviour that does not exist on the PR's base. This CR waits for no other CR.

For the writer: apply point 3.
