Short name: `study-pr`

## 2026-12-11, owner's answers (ask tool)

- study-pr-Q1: **decided at the grill**: the specification says what the study's PR delivers, and the study Driver opens it at the end.
- study-pr-Q2 (what the PR may hold): the owner answered (French): "a determiner pendant la spec" (to be settled in the specification).
- study-pr-Q3: **checks as a normal CR** (green CI, Inspector review, then the owner's merge).
- study-pr-Q4, grilled enough: specify, for the running batch.

Destination: running batch batch-35.
Spec critic: yes (a role's contract and the CLI's refusals).

## Answers after the first specification and its critic (2026-12-11)

- study-pr-Q5 (what the PR may hold): yes to the proposal. Only the report's copy and the study's own new tools (with their tests and recipe), at paths the specification lists; no existing behaviour changes. A behaviour change is a new CR.
- study-pr-Q6 (Verifier): yes, a study with a PR also gets a Verifier, as a normal CR.
- study-pr-Q7 (report review): yes, the study-reviewer ask also comes before the merge ask, as for any study.
- study-pr-Q8 (nothing to deliver): it ends without a PR, with a warning, as a plain study.

Settled by the Chief of Staff (implementation): the Inspector alone holds the PR to its listed paths (no new CLI refusal); the study Driver rebases its own branch itself.

## Spec critic findings to apply (all, they change no behaviour beyond the answers above)

1. The ready hand-back with a PR needs a VERIFIED verdict (`commands/driver_checks.py`): with Q6 yes, the study Driver starts a Verifier as `cr-path` does; say so and which readiness word `judge` and `status` show.
2. Say who rebases (the study Driver, its own branch; its role row's `Rewrites` follows).
3. Drop `write-guard` from the rows added to the study Driver.
4. Do not say "proved" for the host rows `start-generic-agent`; they are marked untested. Name the T3 Code row the start relies on.
5. Host and default matrix: name per cell the CLI flow that proves it, or cut the matrix to the cells that differ.
6. The cards' total size test (`tests/test_help_topics.py`) grows: say the CR raises the two figures by its measured growth or removes as many bytes, and list it in Evidence.
7. Add the cleaned archive's path to what the PR may hold and to the Inspector's line.
8. The study Driver writes `work/pr-body.md` from the template, opens the PR as a draft and turns it ready before the hand-back.
9. Order the steps as `cr-path` does (round, write, Inspector, commit, gate, push, PR, ship, CI) and say what phase a study's round records.
10. Also change `concepts.md:151` ("a CR with no rounds"), `roles.yaml`'s study-driver description and `core/driver_steps.py` `STUDY_WRITE`.
- study-pr-Q9 (a project's own review steps, `Team:` lines): yes, a study with a PR passes them too, as any CR. Apply this to the specification; nothing else changes.
