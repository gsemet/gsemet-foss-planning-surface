# The main checkout falls behind after merges and nothing says so

The owner, 2026-12-02: after the flow blocked tonight, « Il faut peut-être le corriger avant la release ».

After 28 merges recorded in batch-33, the main checkout of chantier (the dev-mode plugin, the checkout the eval campaigns and the release run from) was 35 commits behind origin/main, on branch main with a clean tree. The steering sessions' "main checkout after a merge" step is a convenience and a skip costs nothing and says nothing: no `main checkout: …` note exists on any merged CR of the batch's record, so the lag was silent. The cause is not proved; a candidate is that a session read the rule "during an eval the main checkout does not change" as always forbidding the step.
