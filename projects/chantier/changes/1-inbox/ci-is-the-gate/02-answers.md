Short name: `ci-is-the-gate`

The study: `C:/Users/gaeta/Projets/gsemet-foss-planning-surface/projects/chantier/changes/4-batch/2-actives/580-cr-dev-speed/experiments/04-program.md` (it may move to `3-done/` or the archives), entry 4, with its figures, rules touched and precision guard.

1. CR-580: **The program.** The user validates it and wants its changes in batch-34 (2026-12-08).
2. CR-580: **CI as the pre-push gate (entry 4).** A, yes (2026-12-08): a red may be found after the PR exists instead of before.

Spec critic: yes, it moves a safeguard from before the PR to the PR's CI.

Destination: running batch batch-34.

3. ci-gate-Q1: **Who gets the change.** A, the project chooses (2026-12-08, "Au choix du projet"): the shipped CR Driver card and the `cr-ship` topic keep the pre-push run by default; a project drops it by saying so in its `AGENTS.md`, as chantier does.
4. ci-gate-Q2 (settled by the Chief of Staff, told to the user): "check before you hand back" for work with no PR stays a local `just check`.

## Spec-critic fixes for the writer (apply each, or say why not)

1. targeted-tests' `AGENTS.md` sentence: replace its Driver clause only (keep the worker and outside-a-batch clauses); the evidence checks that no sentence still asks `just check` of the CR's Driver.
2. Add `verifier.md` (cite the pre-push note only where a pre-push run exists, else the forge's check list at the head) and rewrite worker-dry-run's `CONTRIBUTING.md` sentences.
3. `evals/README.md`: drop the "Verifier's evidence" rationale; the section keeps worker-dry-run's text.
4. Write "every `just check` job of the three systems, shards included", and add ci-shards (CR-585) to "keep what it changed".
5. `references/topics/init-checks.md` line 3 gets the same exception; say what the `pr-template.md` Test plan box "Local gates at <sha7>" holds then.
6. The "7 of 64 CRs, about 1.7 min" figure does not count targeted-tests' misses: say it is likely low.
7. Name both guards: the figure in `test_help_topics.py`, and `test_brief_bytes.py` `"cr-driver": 8_300`.
