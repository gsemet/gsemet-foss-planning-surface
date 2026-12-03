# End every batch with an eval that measures cost

Every batch ends with an eval that measures cost.

The user, 2026-12-03: there must now be a focus on cost, followed closely in the evals; each batch ends with an eval that concentrates on the start cost, the size of the cards and the overall efficiency. The user also asked for an eval comparing before and after the cost changes of 2026-12-03.

Scope: the eval kit prints a cost scorecard from a run's transcripts and the run's report holds it, compared with a named baseline run: tokens at each role's first call, effort per agent, characters of cards, briefs and help read, help requests, chantier commands, usage errors and refusals, model calls and dollars per role and per CR, workers started as threads. The project's rule says each chantier batch ends with that eval.

Baseline: `real-foreman` run 8 (2026-12-03, head 58942c0, T3 Code, $30.04); runs 4 and 7 as further points. One run each side: dollars vary a lot from run to run (runs 7 and 8 differ by 2.1 times), the counts vary less.

The study is in `intake/cost-study-2026-12-03.md`.
