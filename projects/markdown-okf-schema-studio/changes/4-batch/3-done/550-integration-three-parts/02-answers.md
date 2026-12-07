# Answers (Chief of Staff, 2026-12-06, routine gaps, owner's batch plan approved)

1. Stress step timeout 25 minutes; the stress job keeps its own 30.
2. Three heavy dispatches with `-f gallery=false` on the branch head prove the launch timeout is gone; after the merge, the next natural `main` heavy runs are checked and any red is a new CR.
3. All three integration parts keep the rule's 30/20 minutes; no rule change.
4. `select_e2e_run.py` refuses a run from before the split (two integration artifacts) once this is merged; Pages then rebuilds through its fallback.

## Second round (Chief of Staff, 2026-12-06)

Q1: keep the acceptance of the older single `e2e-integration` artifact as it is: out of scope, no change.
Q2: the first heavy run on `main` after the merge is enough to prove the gallery and the site from three parts; no extra run with the default `gallery`.
