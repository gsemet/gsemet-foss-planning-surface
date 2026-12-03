# Measure on a real task what a native background agent saves on T3 Code

The owner, 2026-12-03: « Note le de tester les background agent natif ou pas et comparer sur une
vrai tâche combien de $ ça permettrait d’économiser ».

Run the same real task twice on T3 Code, once with the Driver started as today (`delegate_task`) and
once started as a native background `Agent`, and report the dollar difference, with the quality
verdicts of both runs beside the figures.

Known today:

- CR-579 (`start-drivers-with-less-host-text-on-t3`, batch-33) already tries the native background
  start (its trial T2): first-call tokens and whether the Driver keeps its abilities (starts a
  worker, sends its messages, wakes the parent at its end, runs the long gate). It does not price a
  whole task, and it never applies the means (light-start-Q5: T3 Code's own instruction says
  « Background agent: `delegate_task`, never a background `Agent` »).
- Run 6 saw a background task of a completed turn wake no one on T3 Code (`docs/proofs/t3code.md`).
- The saving is not proved. The cost study of 2026-12-03 estimates 6 to 10 % ($1.3 to $1.6 of a
  5-CR run, plus part of the one-hour cache premium) for Drivers that start with a small prefix: about
  21 k tokens at the first call as a native subagent against 52 k as a thread.

To read first: CR-579's `work/light-start/trials.md` and `ask-t3code.md`. Whether the means may be
applied after the measure is the owner's decision.
