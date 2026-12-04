# Intent

After 28 merges recorded in batch-33 (2026-12-02), the main checkout of chantier (the dev-mode plugin, the checkout the eval campaigns and the release run from) was 35 commits behind origin/main, on branch main with a clean tree. The steering sessions' step "the main checkout after a merge" is a convenience: a skip costs nothing and says nothing, and no `main checkout: ...` note exists on any merged CR of the batch's record, so the lag was silent.

Why it matters: the eval campaigns need the plugin installed from this checkout at the merged code, and the release is cut from main; a checkout 35 commits behind runs old cards and old CLI code without anyone knowing.

The cause is not proved. One candidate: a session read the rule "during an eval the main checkout does not change" (AGENTS.md) as always forbidding the step.
