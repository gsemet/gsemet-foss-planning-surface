Short name: `worker-dry-run`

The study: `C:/Users/gaeta/Projets/gsemet-foss-planning-surface/projects/chantier/changes/4-batch/2-actives/580-cr-dev-speed/experiments/04-program.md` (it may move to `3-done/` or the archives), entry 1, with its figures, rules touched and precision guard.

1. CR-580: **The program.** The user validates it and wants its changes in batch-34 (2026-12-08).
2. CR-580: **CI as the pre-push gate (entry 4).** A, yes (2026-12-08): a red may be found after the PR exists instead of before.

Spec critic: no, wording only.

Destination: running batch batch-34.

3. Settled by the Chief of Staff on the writer's recommendations, told to the user (they may change them), 2026-12-08: (a) on a CR that changes the eval kit or adds a case, the Coder and Verifier may still run single cases (`dry_run.py --case <name>`), only the whole run is left to the Driver and CI; (b) the PR body's proof for an eval-kit change is CI's `eval-dry-run` job at the pushed head; (c) the empty-cache run a change of that job's steps owes is run by the Driver.

For the writer: apply point 3.
